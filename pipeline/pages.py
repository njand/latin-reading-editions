"""Pages typed as printed → the read lines (pipeline/orig.py), for a base edition read page by page.

One file a page, works/<work>/data/witnesses/read/<division>/nNNNN.txt (NNNN the page of the base's scan), one printed
line to a line, exactly as printed but s for ſ and no space before a stop:

  # page 2         first line; the printed page number, `# page -` where there is none
  ! ICARIA         a line of the division's heading
  > note           a marginal note, before the text line it stands beside
  ¶que …           ¶ before the first word: the printer starts a paragraph (an indented line)
  /Arma …          / before the first word: a line of verse (after the ¶, if both)
  //erunt          // before the end of a verse turned over onto a line of its own (mark `verse over`)
  §2. Quærentibus  § where a section starts, the printed number kept
  _spe_            the other typeface: italic in a roman page, roman in an italic one; opened and closed on each line
  & q; õ ꝑ         abbreviations as printed (ꝗ = qui, ꝓ = pro, m̃ = mm): written out here, each one listed
  [invit9=invitus] any other abbreviation, with its expansion
  {el:λόγος}       words in another language (orig.py)
  ? kind: words    a doubt about the text line above it

A line ends in `-` where the page prints a hyphen, in `=` where the word runs on without one."""

import difflib
import re
import unicodedata

from pipeline import paths, tsv, vote

TILDE = "\u0303"
VOWEL = re.compile("([aeiouyAEIOUY])" + TILDE)
SPELLED = re.compile(r"\[([^\[\]=]+)=([^\[\]=]+)\]")
WHOLE = {"no" + TILDE: "non", "i" + TILDE: "in"}
IN_N = re.compile(f"(?:tame|(?:no|car|flu|cri|lu|cul|agi|exa|ful|fora|se|ger|fla|sta|ste|nu|li|o)me){TILDE}$", re.I)   # tamen, nomen …
HEADER = ("leaf", "line", "kind", "text", "mark")


def folder(work, division):
    return paths.witnesses(work) / "read" / division


def expand(line, following=""):
    """A line with its abbreviations written out, and [(as printed, written out)]. `following` is the next line, for a
    tilde before a break: m before b, m, p and at a word's end (but nõ = non), n elsewhere."""
    done = []
    line = SPELLED.sub(lambda m: done.append((m[1], m[2])) or m[2], line)
    after = re.match(r"[^\W\d_]?", following.lstrip("¶/§_"))[0]
    runs_on = line.endswith(("-", "="))

    def word(match):
        raw = match[0]
        text = unicodedata.normalize("NFD", raw)
        if raw == "&":
            return "et"
        if text.lower() in WHOLE and not (runs_on and match.end() == len(line) - 1):
            full = WHOLE[text.lower()]
            text = text[0] + full[1:]
        text = text.replace("ꝑ", "per").replace("Ꝑ", "Per").replace("ꝗ", "qui").replace("ꝓ", "pro")
        text = re.sub("([mnMN])" + TILDE, lambda m: m[1] + m[1].lower(), text).replace("p" + TILDE, "præ")
        if IN_N.search(text) and not (runs_on and match.end() == len(line) - 1):
            text = text[:-1] + "n"

        def letter(m):
            rest = unicodedata.normalize("NFD", text[m.end():])
            nxt = rest[:1] if rest else (after if runs_on and match.end() == len(line) - 1 else "")
            return m[1] + ("m" if not nxt or not nxt.isalpha() or nxt in "bmpBMP" else "n")

        text = VOWEL.sub(letter, text)
        text = re.sub("q(\u0301?);$", r"q\1ue", text)
        text = unicodedata.normalize("NFC", text)
        if text != raw:
            done.append((raw, text))
        return text

    return re.sub(r"&|[^\W\d_]*q\u0301?;|(?:[^\W\d_]|[\u0301\u0303])+", word, unicodedata.normalize("NFC", line)), done


def parse(leaf, content, following=""):
    """One page file → (read rows, doubt rows). `following` is the next page's first text line. Raises ValueError on a file that does not follow the format."""
    lines = [unicodedata.normalize("NFC", x.rstrip()) for x in content.splitlines() if x.strip()]
    if not lines or not re.fullmatch(r"# page (-|\S+)", lines[0]):
        raise ValueError(f"leaf {leaf}: the first line must be `# page N` or `# page -`")
    number = lines[0][7:]
    rows, doubts = [(leaf, 1, "page", "" if number == "-" else number, "")], []
    texts = [x for x in lines[1:] if x[0] not in "!>?"]
    seen = 0
    for x in lines[1:]:
        n = len(rows) + 1
        if x[0] == "?":
            kind, sep, words = x[1:].strip().partition(":")
            if not sep:
                raise ValueError(f"leaf {leaf}: a doubt is `? kind: words`, not {x!r}")
            doubts.append((leaf, n - 1, kind.strip(), words.strip()))
            continue
        kind, mark, after = "text", [], ""
        if x[0] in "!>":
            kind, x = {"!": "title", ">": "note"}[x[0]], x[1:].strip()
        else:
            seen += 1
            after = texts[seen] if seen < len(texts) else following
            if x[0] == "¶":
                mark.append("par")
                x = x[1:].lstrip()
            if x[:1] == "/":
                mark += ["verse", "over"] if x[:2] == "//" else ["verse"]
                x = x.lstrip("/").lstrip()
        if "ſ" in x or "¶" in x or re.search(r"\s[,.;:?!)]", x):
            raise ValueError(f"leaf {leaf}: a long s, a stray ¶ or a space before a stop: {x!r}")
        if kind == "text" and TILDE in unicodedata.normalize("NFD", expand(x)[0]):
            raise ValueError(f"leaf {leaf}: a tilde nothing here writes out; spell it as [word=expansion]: {x!r}")
        if x.count("_") % 2:
            raise ValueError(f"leaf {leaf}: an unclosed _: {x!r}")
        for words in re.findall("_([^_]+)_", x):
            doubts.append((leaf, n, "typeface", words))
        x, done = expand(x.replace("_", ""), after)
        doubts += [(leaf, n, "abbrev", f"{raw} = {full}") for raw, full in done]
        rows.append((leaf, n, kind, x, " ".join(mark)))
    return rows, doubts


def files(work, division):
    return sorted(folder(work, division).glob("n[0-9]*.txt"))


def merge(work, division):
    """Every page file of the division → <division>.read.tsv and .doubts.tsv. Returns the pages merged."""
    rows, doubts, found = [], [], files(work, division)
    contents = [path.read_text(encoding="utf-8") for path in found]
    first = [next((x for x in c.splitlines() if x.strip() and x[0] not in "#!>?"), "") for c in contents]
    for path, content, following in zip(found, contents, first[1:] + [""]):
        r, d = parse(int(path.stem[1:]), content, following)
        rows += r
        doubts += d
    where = paths.witnesses(work) / "read"
    tsv.write(where / f"{division}.read.tsv", rows, HEADER)
    tsv.write(where / f"{division}.doubts.tsv", doubts, ("leaf", "line", "kind", "note"))
    return [int(p.stem[1:]) for p in found]


SPLIT = re.compile(r"^([^\w&]*)(.*?)([^\w&]*)$")


def tokens(lines):
    """The words of printed lines, run-over words joined, each as (word, stops after it)."""
    out, join = [], False
    for line in lines:
        line = re.sub(r"\{[A-Za-z0-9-]+:([^{}]*)\}", r"\1", line.replace("§", ""))
        line = re.sub(r"\s+([,.;:!?)]+)(?=\s|$)", r"\1", re.sub(r"([(])\s+", r"\1", line)).strip()
        line = re.sub(r"q[;,](?=$|[\s,.:;?!)])", "que", line)      # the OCR's -q;
        words = line.split()
        for n, w in enumerate(words):
            last = n == len(words) - 1
            runs = last and len(w) > 1 and w[-1] in "-=¬"
            _, core, stop = SPLIT.match(w[:-1] if runs else w).groups()
            if join and n == 0 and out:
                out[-1] = (out[-1][0] + core, stop)
            elif core:
                out.append((core, stop))
            if last:
                join = runs
    return out


def key(word):
    return vote.norm(word).replace("f", "s")


def compare(read, voted):
    """The places where the page as read and the voted OCR differ: [(kind, read, OCR)], kind letters, accents or
    stops. Long s against f is no difference."""
    a, b, out = tokens(read), tokens(voted), []
    show = lambda words: " ".join(w + s for w, s in words)
    matcher = difflib.SequenceMatcher(None, [key(w) for w, _ in a], [key(w) for w, _ in b], autojunk=False)
    for op, i, j, k, l in matcher.get_opcodes():
        if op != "equal":
            if "".join(key(w) for w, _ in a[i:j]) != "".join(key(w) for w, _ in b[k:l]):
                out.append(("letters", show(a[i:j]), show(b[k:l])))
            continue
        for (w, s), (v, t) in zip(a[i:j], b[k:l]):
            marks = [[c for c in unicodedata.normalize("NFD", x) if unicodedata.combining(c)] for x in (w, v)]
            if marks[0] != marks[1] and "&" not in (w, v):
                out.append(("accents", w, v))
            if s != t:
                out.append(("stops", w + s, v + t))
    return out


def check(work, division, leaves=None):
    """Print, page by page, what the reader should look at again."""
    voted = {}
    source = paths.witnesses(work) / "voted" / f"{division}.voted.tsv"
    for row in tsv.read(source):
        if row["kind"] == "text":
            voted.setdefault(int(row["leaf"]), []).append(row["voted"])
    for path in files(work, division):
        leaf = int(path.stem[1:])
        if leaves and leaf not in leaves:
            continue
        rows, _ = parse(leaf, path.read_text(encoding="utf-8"))
        text = [r[3] for r in rows if r[2] in ("text", "title")]
        found = compare(text, voted.get(leaf, []))
        print(f"{path.stem} p. {rows[0][3] or '-'}: {len(text)} lines (OCR {len(voted.get(leaf, []))})")
        for kind in ("letters", "accents", "stops"):
            some = [f"{a or '∅'} | {b or '∅'}" for k, a, b in found if k == kind]
            if some:
                print(f"  {kind}: " + "  //  ".join(some))
