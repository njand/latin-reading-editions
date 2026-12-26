"""`lines`: a division's voted lines and doubts, and `--heads` for finding a division's pages.

Which pages a division takes in each printing is in works/<work>/data/witnesses/leaves.tsv (division, witness,
first, last, note): for an archive.org witness 0-based image numbers (/page/nN), for an MDZ witness canvases. A
division may start or end mid-page; the vote takes whole pages, and the reader marks where it starts and ends.

Writes works/<work>/data/witnesses/voted/<division>.voted.tsv (one row per printed line: leaf, line, kind, ocr,
voted) and <division>.doubts.tsv (one row per doubtful word: leaf, line, ocr, status, form, each voter's reading).
A line's kind is `text`, `margin` (letters and notes beside the text), `head` (running head and page number) or
`foot` (catchword, signature); only text lines are voted."""

import collections
import difflib
import re

from pipeline import archive, djvu, hocr, longs, mdz, paths, tsv, vote, works

HEAD_WORDS = re.compile(r"HISTORI|INDICAR|LIBER|^LIB\.?$")
NUMBER = re.compile(r"^[\dIlO.,]+$")
HEAD_LINES = 3                                     # a running head is looked for among a page's first lines
HEADS = ("HISTORIARVMINDICARVM", "HISTORIARVM", "INDICARVM")


def letters_of(text):
    return re.sub(r"[^A-Z]", "", text.upper().replace("U", "V"))


def is_head(ws, heads=()):
    """A short line that looks like the running head however the OCR garbled it: one of the work's own `heads`, or
    without them HISTORIARVM INDICARVM, LIBER …"""
    if len(ws) > 8:
        return False
    letters = letters_of(" ".join(w.text for w in ws))
    if len(letters) < 5:
        return False
    if heads:
        return any(difflib.SequenceMatcher(None, letters, letters_of(h)).ratio() >= 0.7 for h in heads)
    if any(difflib.SequenceMatcher(None, letters, h).ratio() >= 0.7 for h in HEADS):
        return True
    return difflib.SequenceMatcher(None, letters[:5], "LIBER").ratio() >= 0.6 and len(letters) <= 20


def leaves(work, division):
    """{witness key: [page]} for the division, from leaves.tsv. A witness may have several rows, in order, where its
    scan skips or repeats pages."""
    path = paths.witnesses(work.name) / "leaves.tsv"
    if not path.exists():
        return {}
    out = {}
    for row in tsv.read(path):
        if row["division"] == division:
            out.setdefault(row["witness"], []).extend(range(int(row["first"]), int(row["last"]) + 1))
    return out


def page_lines(words):
    """{line number: [Word]} in order."""
    lines = collections.OrderedDict()
    for w in words:
        lines.setdefault(w.line, []).append(w)
    return lines


def classify(words, width=None, heads=()):
    """{line number: kind} for one page's words. `heads`: the work's running heads (is_head)."""
    lines = page_lines(words)
    kinds = {}
    numbers = list(lines)
    starts = sorted(ws[0].box[0] for ws in lines.values() if not ws[0].margin)
    left = starts[len(starts) // 2] if starts else 0
    width = width or max((w.box[2] for w in words), default=1)
    for n in numbers:
        ws = [w for w in lines[n] if not w.margin]
        if not ws:
            kinds[n] = "margin"
        elif n == numbers[0] and ((not heads and any(HEAD_WORDS.search(w.text) for w in ws))
                                  or all(NUMBER.match(w.text) for w in ws)):
            kinds[n] = "head"
        elif n in [m for m in numbers if any(not w.margin for w in lines[m])][:HEAD_LINES] and is_head(ws, heads):
            for m in numbers[:numbers.index(n) + 1]:      # a garbled head, and the scraps above it
                kinds[m] = "head" if kinds.get(m) != "margin" else "margin"
        elif n == numbers[-1] and len(ws) <= 3 and ws[0].box[0] > left + 0.3 * (width - left):
            kinds[n] = "foot"
        else:
            kinds[n] = "text"
    return kinds


def read_pages(work, witness, span):
    """{page: [hocr.Word]} from the witness's library; an MDZ page's hOCR is fetched if it is not there yet."""
    if witness.library == "mdz":
        mdz.fetch(work.name, witness, span)
        return {canvas: [hocr.Word(canvas, w.text, w.box, w.line, 0, 100, w.margin)      # MDZ gives no paragraph or
                         for w in mdz.read_page(work.name, witness, canvas)] for canvas in span}     # confidence
    path = archive.folder(work.name, witness) / "hocr.html"
    older = path.with_name("djvu.xml")
    if not path.exists() and older.exists():         # an item without hOCR
        return {leaf: djvu.leaf_words(older, leaf) for leaf in span}
    if not path.exists():
        raise SystemExit(f"lines: no hOCR or djvu.xml for {witness.key}; run `python -m pipeline fetch {work.name} "
                         f"--witness {witness.key} --hocr`")
    return {leaf: hocr.leaf_words(path, leaf) for leaf in span}


def base_pages(work, witness, span):
    return {page: vote.unfuse(words) for page, words in read_pages(work, witness, span).items()}


GUTTER = (0.015, 0.15)                             # how far in from the image's edge the text can start, as shares


def gutter(spans, width):
    """How far a facing page's scraps can reach in from the image's edge: the innermost of the places within GUTTER
    that the fewest words cross. On a page with no scraps that is where the text starts, or short of it.
    spans: each word's (near end, far end), measured from that edge."""
    first, last = (round(share * width) for share in GUTTER)
    return min(range(first, last + 1), key=lambda x: (sum(a < x < b for a, b in spans), -x))


def inside(words, width):
    """The words of the page's text block, on an image `width` pixels wide: those that lie mostly in the scraps of a
    facing page, at either side, left out."""
    left = gutter([(w.box[0], w.box[2]) for w in words], width)
    right = width - gutter([(width - w.box[2], width - w.box[0]) for w in words], width)
    return [w for w in words if left < (w.box[0] + w.box[2]) / 2 < right]


def voter_words(work, witness, span):
    """The voter's text words over its pages: heads and feet left out, and, for a scan that shows the facing
    page (work.tsv's `facing`), the words outside the text block."""
    out = []
    for page, words in read_pages(work, witness, span).items():
        kinds = classify(words, heads=work.heads)
        text = [w for w in words if kinds.get(w.line) == "text" and not w.margin]
        out.extend(inside(text, mdz.page_width(work.name, witness, page)) if witness.key in work.facing else text)
    return out


def split_form(form, pieces):
    """Spread a voted form over the line pieces of a run-over word, the first pieces ending in a hyphen."""
    if len(pieces) == 1:
        return [form]
    out, at = [], 0
    for piece in pieces[:-1]:
        size = len(piece.rstrip("".join(vote.HYPHENS)))
        out.append(form[at:at + size] + ("-" if piece.endswith(vote.HYPHENS) else ""))
        at += size
    out.append(form[at:])
    return out


def make(work, division, base_span=None):
    spans = leaves(work, division)
    span = base_span or spans.get(work.base.key)
    if not span:
        raise SystemExit(f"lines: no pages for {division} in {work.base.key}; give --leaves or add them to leaves.tsv")
    pages = base_pages(work, work.base, span)
    kinds = {leaf: classify(words, heads=work.heads) for leaf, words in pages.items()}
    text_words = [w for leaf, words in pages.items() for w in words
                  if kinds[leaf].get(w.line) == "text" and not w.margin]
    voters = {}
    for voter in work.voters:
        if voter.key not in spans:
            print(f"lines: {voter.key} has no pages for {division} in leaves.tsv; it does not vote")
            continue
        voters[voter.key] = voter_words(work, voter, spans[voter.key])
    votes = vote.run(text_words, voters)

    replaced = {}                                   # (leaf, line, index in line) → new text
    doubts = []
    for v in votes:
        if v.insert:
            first = v.base[0].line
            doubts.append((first.leaf, first.line, "", "inserted", v.insert,
                           *["" for k in work.voters]))
        if v.status not in ("ok", "long-s"):
            first = v.base[0].line
            doubts.append((first.leaf, first.line, " ".join(t.text for t in v.base), v.status, v.form,
                           *[v.voters.get(k.key) or "" for k in work.voters]))
        if v.status in ("voted", "single", "long-s"):
            for token, text in zip(v.base, split_form(v.form, [t.text for t in v.base])):
                replaced[id(token.line)] = text
        else:                                       # the OCR kept: a misread line-end hyphen (» or *) shown as -
            for token in v.base[:-1]:
                if token.text.endswith(vote.HYPHENS[2:]):
                    replaced[id(token.line)] = token.text[:-1] + "-"

    inserted = {id(v.base[0].line): v.insert for v in votes if v.insert}
    rows = []
    for leaf, words in pages.items():
        for n, ws in page_lines(words).items():
            kind = kinds[leaf][n]
            ocr = " ".join(w.text for w in ws)
            voted = " ".join((inserted[id(w)] + " " if id(w) in inserted else "") + replaced.get(id(w), w.text)
                             for w in ws if not w.margin) if kind == "text" else ""
            rows.append((leaf, n, kind, ocr, voted))
    mended = longs.mend([w for r in rows for w in r[4].split()])   # f for long s, from latin-ref's known forms
    n_mended = sum(w in mended for r in rows for w in r[4].split())
    rows = [r[:4] + (" ".join(mended.get(w, w) for w in r[4].split()),) for r in rows]
    out = paths.witnesses(work.name) / "voted"
    tsv.write(out / f"{division}.voted.tsv", rows, header=("leaf", "line", "kind", "ocr", "voted"))
    tsv.write(out / f"{division}.doubts.tsv", doubts,
              header=("leaf", "line", "ocr", "status", "form", *[k.key for k in work.voters]))
    counts = collections.Counter(v.status for v in votes)
    counts["inserted"] = sum(len(v.insert.split()) for v in votes)
    counts["f-to-s"] = n_mended
    return {"pages": len(pages), "lines": sum(1 for r in rows if r[2] == "text"), "words": len(votes),
            "voters": list(voters), **counts}


def heads(work, span):
    """For each base page: its running head and any line that looks like a book's title (LIBER …)."""
    pages = base_pages(work, work.base, span)
    out = []
    for leaf, words in pages.items():
        lines = page_lines(words)
        first = " ".join(w.text for w in next(iter(lines.values()), []))
        titles = [" ".join(w.text for w in ws) for n, ws in lines.items()
                  if n != next(iter(lines), None) and any(re.search(r"LIBER|LIB\.", w.text) for w in ws)]
        out.append((leaf, first, " | ".join(titles)))
    return out
