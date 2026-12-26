"""Phase 1's vote: the base edition's OCR lines, each word checked against the voters' OCR of the same passage.

The voters are other settings of the text (other line breaks, pages, spellings), so each voter's words over the
division are aligned to the base's words: exact matches of a normalized form anchor the alignment, and the gaps
between anchors are aligned by edit cost, allowing a base word broken over two lines without a hyphen (Florence
often prints none) to match one voter word.

Each base word then gets a status:
  ok        a voter agrees with the base's OCR
  voted     no voter agrees, and two or more agree with each other: their form replaces the OCR's
  single    no voter agrees, one voter read the place: its form replaces the OCR's
  lone      as `single`, but the work has only that one voter: the OCR is kept
  split     the voters disagree with the base and with each other: the OCR is kept
  unvoted   no voter has a word here: the OCR is kept
  long-s    a voter agrees but for a long s the OCR read as f: f becomes s there (not a doubt)
Every status but `ok` and `long-s` is a doubt, listed for the reader. The vote is a draft for reading: every line is read on
the page image in phase 1 anyway, and the page decides."""

import dataclasses
import difflib
import re
import unicodedata
from dataclasses import dataclass, field

LETTERS = re.compile(r"[^a-z0-9]")


def norm(word):
    """A comparison key: lower case, s for ſ, no accents, ae/oe for the ligatures, u for v, i for j, -que for a
    final q. or q;, letters only. A tilde is dropped (*contextũ* → contextu)."""
    w = word.lower().replace("&", "et").replace("ſ", "s").replace("æ", "ae").replace("ę", "ae").replace("œ", "oe")
    if re.search(r"q[.;:]?$", w) and not w.endswith("que"):
        w = re.sub(r"q[.;:]?$", "que", w)
    w = "".join(c for c in unicodedata.normalize("NFD", w) if not unicodedata.combining(c))
    return LETTERS.sub("", w.replace("v", "u").replace("j", "i"))


def same(a, b):
    """The same word, for voting: equal keys, or equal but for a final m or n (a tilde dropped: *contextũ*)."""
    return a == b or (len(a) > 3 and a.rstrip("mn") == b.rstrip("mn"))


def similar(a, b):
    """Close enough to count as the same word read by two OCRs: equal, or equal but for a final m/n (a tilde
    dropped), or one ratio of 0.85 and up for longer words."""
    if a == b:
        return True
    if a.rstrip("mn") == b.rstrip("mn") and a:
        return True
    return len(a) > 5 and difflib.SequenceMatcher(None, a, b, autojunk=False).ratio() >= 0.85


@dataclass
class Token:
    text: str           # as the OCR has it (a line-final hyphen kept)
    key: str            # norm(text)
    line: object = None  # where it is (a base Word, or a voter Word)
    joins_next: bool = False   # the base word continues on the next line (hyphen printed)


@dataclass
class Vote:
    base: list          # [Token] (pieces of one word if it runs over a line)
    voters: dict = field(default_factory=dict)   # voter key → text or None
    status: str = "ok"
    form: str = ""      # the voted form
    insert: str = ""    # words two voters agree on that the base's OCR lacks before this word (status "inserted")


def where(word):
    """(page, line) of a base or voter Word."""
    return getattr(word, "leaf", getattr(word, "canvas", 0)), word.line


FUSED = re.compile(r"(?<=[^\W\d_]\.)(?=[A-ZÆŒ])|(?<=[^\W\d_][,;:])(?=[^\W\d_])")


def unfuse(words):
    """Split an OCR word that runs two printed words together at a comma, colon or semicolon (*fuasit;suamq.*), or at a full stop before a capital (*petijt.Inde*), the
    pieces sharing the box in proportion to their length."""
    out = []
    for w in words:
        parts = [p for p in FUSED.split(w.text) if p]
        if len(parts) == 1:
            out.append(w)
            continue
        x0, y0, x1, y1 = w.box
        total, left = sum(map(len, parts)), x0
        for part in parts:
            right = left + round((x1 - x0) * len(part) / total)
            out.append(dataclasses.replace(w, text=part, box=(left, y0, right, y1)))
            left = right
    return out


HYPHENS = ("-", "¬", "»", "*")   # Florence's OCR often reads a line-final printed hyphen as » or *


def base_tokens(words):
    """Group the base's words into Tokens: a word ending in a hyphen at a line's end is joined to the next."""
    groups, i = [], 0
    while i < len(words):
        group = [words[i]]
        while (group[-1].text.endswith(HYPHENS) and i + 1 < len(words) and where(words[i + 1]) != where(group[-1])):
            i += 1
            group.append(words[i])
        groups.append(group)
        i += 1
    return groups


def group_key(group):
    return norm("".join(w.text.rstrip("".join(HYPHENS)) for w in group))


def _gap_align(a, b, breaks=None):
    """Align base keys a[] to voter keys b[] by edit cost (Needleman–Wunsch), allowing two consecutive base
    groups to match one voter word where a line break falls between them (breaks[i]: one after a[i]). Returns
    {base index: voter index}."""
    INF = float("inf")
    n, m = len(a), len(b)
    if n == 0 or m == 0:
        return {}
    if n * m > 40000:                      # too long a gap: pair the ends proportionally rather than search
        return {i: round(i * (m - 1) / max(n - 1, 1)) for i in range(n)}

    def cost(x, y):
        return 0 if similar(x, y) else 1 - difflib.SequenceMatcher(None, x, y, autojunk=False).ratio()

    gap = 0.8
    d = [[INF] * (m + 1) for _ in range(n + 1)]
    back = [[None] * (m + 1) for _ in range(n + 1)]
    d[0][0] = 0
    for i in range(n + 1):
        for j in range(m + 1):
            here = d[i][j]
            if here == INF:
                continue
            steps = []
            if i < n and j < m:
                steps.append((i + 1, j + 1, cost(a[i], b[j]), "pair"))
            if i + 1 < n and j < m and (breaks is None or breaks[i]):
                steps.append((i + 2, j + 1, cost(a[i] + a[i + 1], b[j]) + 0.1, "join"))
            if i < n:
                steps.append((i + 1, j, gap, "skip-a"))
            if j < m:
                steps.append((i, j + 1, gap, "skip-b"))
            for ni, nj, c, kind in steps:
                if here + c < d[ni][nj]:
                    d[ni][nj] = here + c
                    back[ni][nj] = (i, j, kind)
    out, i, j = {}, n, m
    while (i, j) != (0, 0):
        pi, pj, kind = back[i][j]
        if kind == "pair":
            out[pi] = pj
        elif kind == "join":
            out[pi] = pj
            out[pi + 1] = pj
        i, j = pi, pj
    return out


def align(base_keys, voter_keys, breaks=None):
    """{base index: voter index} over the whole division; breaks[i] if a line break follows base word i."""
    matcher = difflib.SequenceMatcher(None, base_keys, voter_keys, autojunk=False)
    out, ai, bj = {}, 0, 0
    for block in matcher.get_matching_blocks():
        out.update({ai + k: bj + v for k, v in _gap_align(base_keys[ai:block.a], voter_keys[bj:block.b], breaks[ai:block.a] if breaks else None).items()})
        for k in range(block.size):
            out[block.a + k] = block.b + k
        ai, bj = block.a + block.size, block.b + block.size
    return out


def plain(text):
    """A voter's form as a reading suggestion: accents of the voter's setting stripped, punctuation kept."""
    text = text.replace("ſ", "s")
    return unicodedata.normalize("NFC", "".join(c for c in unicodedata.normalize("NFD", text)
                                                if not unicodedata.combining(c) or c == "\u0303"))


TRAIL = re.compile(r"[^\w&]+$")


def with_base_punctuation(form, vote):
    """The voter's letters with the base's own trailing punctuation: the punctuation is the base's to keep."""
    end = TRAIL.search(vote.base[-1].text.rstrip("".join(HYPHENS)) if len(vote.base) > 1 else vote.base[-1].text)
    return TRAIL.sub("", form) + (end.group(0) if end else "")


def long_s(text, readings):
    """Florence's OCR, like two of the voters', reads a long s as f. Where a voter's OCR prints ſ and the word is
    otherwise the same letter for letter, the f at that place becomes s (the printed text has s for ſ)."""
    letters = [i for i, c in enumerate(text) if c.isalpha()]
    out = list(text)
    for reading in readings:
        if "ſ" not in reading:
            continue
        theirs = [c for c in reading if c.isalpha()]
        if len(theirs) != len(letters):
            continue
        mine = [text[i] for i in letters]
        if any(a.lower() != b.lower() and not (a == "f" and b == "ſ") and not (a in "ſs" and b in "ſs")
               for a, b in zip(mine, theirs)):
            continue
        for i, a, b in zip(letters, mine, theirs):
            if a == "f" and b == "ſ":
                out[i] = "s"
    return "".join(out)


def decide(vote):
    vote = _decide(vote)
    if vote.form:
        vote.form = with_base_punctuation(vote.form, vote)
    readings = [v for v in vote.voters.values() if v]
    if vote.status == "ok":
        text = "".join(t.text.rstrip("".join(HYPHENS)) for t in vote.base[:-1]) + vote.base[-1].text
        fixed = long_s(text, readings)
        if fixed != text:
            vote.status, vote.form = "long-s", fixed
    elif vote.form:
        vote.form = long_s(vote.form.replace("ſ", "s"), [])
    return vote


def _decide(vote):
    key = group_key(vote.base)
    read = {k: v for k, v in vote.voters.items() if v}
    if not read:
        vote.status, vote.form = "unvoted", ""
        return vote
    if any(same(key, norm(v)) for v in read.values()):
        vote.status = "ok"
        return vote
    keys = [norm(v) for v in read.values()]
    for k, v in read.items():
        if sum(same(norm(v), other) for other in keys) >= 2:
            vote.status, vote.form = "voted", plain(v)
            return vote
    if len(read) == 1:
        vote.status, vote.form = "single", plain(next(iter(read.values())))
    else:
        vote.status = "split"
    return vote


def run(base_words, voters):
    """base_words: [hocr.Word] of the division's base pages (margin words left out by the caller);
    voters: {key: [Word]} for each voter. Returns [Vote], one per base word. A word run over two lines is one
    Vote; so are two base words that a voter reads as one (a word broken without a hyphen, or *per amicos* read
    *peramicos*)."""
    groups = base_tokens(unfuse(base_words))
    keys = [group_key(g) for g in groups]
    readings, joined, inserts = {}, set(), {}
    breaks = [where(groups[i][-1]) != where(groups[i + 1][0]) for i in range(len(groups) - 1)] + [False]
    for name, words in voters.items():
        vgroups = base_tokens(unfuse(words))                  # a voter's own run-over words are joined the same way
        vtexts = ["".join(w.text.rstrip("".join(HYPHENS)) for w in g[:-1]) + g[-1].text for g in vgroups]
        mapping = align(keys, [norm(t) for t in vtexts], breaks)
        read = {i: vtexts[j] for i, j in mapping.items()}
        for i in range(len(keys) - 1):
            if mapping.get(i) is None or mapping.get(i) != mapping.get(i + 1):
                continue
            if where(groups[i][-1]) != where(groups[i + 1][0]) and similar(keys[i] + keys[i + 1], norm(read[i])):
                joined.add(i)                         # a word run over a line with no hyphen printed
            elif same(keys[i] + keys[i + 1], norm(read[i])):
                read[i], read[i + 1] = groups[i][-1].text, groups[i + 1][0].text   # the voter ran two words together
            else:
                read[i] = read[i + 1] = None
        readings[name] = read
        for i in range(1, len(keys)):                 # voter words aligned to nothing in the base: OCR dropped them?
            a, b = mapping.get(i - 1), mapping.get(i)
            if a is not None and b is not None and 1 < b - a <= MAX_INSERT + 1:
                inserts.setdefault(i, {})[name] = vtexts[a + 1:b]
    votes, i = [], 0
    while i < len(groups):
        span = [i, i + 1] if i in joined else [i]
        pieces = [w for k in span for w in groups[k]]
        vote = Vote([Token(w.text, norm(w.text), w) for w in pieces])
        for name, read in readings.items():
            got = [read.get(k) for k in span]
            if len(span) == 2 and got[0] is not None and got[0] == got[1] and i in joined:
                vote.voters[name] = got[0]
            elif all(g is not None for g in got):
                vote.voters[name] = "".join(got)
            else:
                vote.voters[name] = None
        vote = decide(vote)
        if vote.status == "single" and len(voters) == 1:      # one voter is no majority: its reading is only a doubt
            vote.status, vote.form = "lone", ""
        vote.insert = agreed_insert(inserts.get(i, {}))
        votes.append(vote)
        i += len(span)
    return votes


MAX_INSERT = 6


def agreed_insert(found):
    """The words at least two voters have, alike, where the base has none; else "". Stops standing alone are left
    out (the voters' punctuation is not Florence's), and so are a word's stops."""
    keyed = []
    for ws in found.values():
        ws = [w for w in ws if norm(w)]
        keyed.append((tuple(norm(w) for w in ws), ws))
    for key, ws in keyed:
        if key and sum(other == key for other, _ in keyed) >= 2:
            return " ".join(TRAIL.sub("", plain(w)) for w in ws)
    return ""
