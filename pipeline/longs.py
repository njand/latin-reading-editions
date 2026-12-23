"""f read for long s (ſ), mended from latin-ref's list of known forms (prompt D).

Old-face OCR often reads ſ as f, and the voters' OCR shares the error, so the vote cannot see it. A word is mended
when it has an f, latin-ref knows no such form, and it knows exactly one form with some of those f's made s
(*confilio* → *consilio*, *Lufitano* → *Lusitano*). Where both are known (*fine* / *sine*, *fit* / *sit*), or neither
(a name, a garbled word), the word is left for the reader."""

import itertools
import re
import tempfile
from pathlib import Path

from pipeline import latin

CORE = re.compile(r"^(\W*)(.*?)(\W*)$")
MAX_F = 3


def variants(word):
    """The word with each non-empty subset of its f's made s (lower-case f only: a capital F is rarely ſ)."""
    at = [i for i, c in enumerate(word) if c == "f"][:MAX_F]
    out = []
    for n in range(1, len(at) + 1):
        for pick in itertools.combinations(at, n):
            chars = list(word)
            for i in pick:
                chars[i] = "s"
            out.append("".join(chars))
    return out


def lookup_form(core):
    """The form latin-ref is asked about: the -q. abbreviation written out."""
    return core[:-2] + "que" if core.endswith("q.") else core


def unknown(forms):
    """The subset of forms latin-ref's macron-check does not know."""
    forms = sorted(set(forms))
    if not forms:
        return set()
    with tempfile.TemporaryDirectory() as d:
        path = Path(d) / "forms.txt"
        path.write_text("\n".join(forms) + "\n", encoding="utf-8")
        code, out = latin.run(["macron-check", "--text", str(path), "--more"], capture=True)
    if code not in (0, 1):
        raise SystemExit(f"longs: latin-ref macron-check failed ({code})")
    found = set()
    for line in out.splitlines():
        line = line.strip()
        if line.startswith("unknown:") and "--more" in line:
            raise SystemExit("longs: macron-check cut its list of unknown forms short")
        if line.startswith("unknown:"):
            found.update(w.strip() for w in line[len("unknown:"):].split(","))
    return found


def mend(words):
    """{word as written: mended word} for the words (tokens with their stops) whose f is a long s."""
    cores = {}
    for w in set(words):
        pre, core, post = CORE.match(w).groups()
        if "f" in core and core.isalpha() or (core.endswith("q.") and "f" in core and core[:-2].isalpha()):
            cores[w] = (pre, core, post)
    asked = {lookup_form(c) for _, c, _ in cores.values()}
    asked |= {lookup_form(v) for _, c, _ in cores.values() for v in variants(c)}
    missing = unknown(asked)
    out = {}
    for w, (pre, core, post) in cores.items():
        if lookup_form(core) not in missing:
            continue
        known = [v for v in variants(core) if lookup_form(v) not in missing]
        if len(known) == 1:
            out[w] = pre + known[0] + post
    return out
