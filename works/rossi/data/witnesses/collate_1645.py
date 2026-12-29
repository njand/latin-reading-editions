"""The read lines of `Ex` against the 1645 printing's OCR, page by page (same page breaks): where the words differ.
A place where the 1645 OCR has only known words is worth a look on both pages; the rest is OCR noise and is left out.
usage (repo root): python works/rossi/data/witnesses/collate_1645.py -> sources/rossi/collation.tsv"""
import re, sys, difflib, html, unicodedata
from pathlib import Path
sys.path.insert(0, ".")
from pipeline import pages, longs, tsv
image = lambda c: c if c <= 34 else c + 10
objects = Path("sources/rossi/archive/colonia-1645/djvu.xml").read_text(encoding="utf-8").split("<OBJECT")[1:]


def ocr(n):
    out = []
    for line in re.findall(r"<LINE>(.*?)</LINE>", objects[n], re.S):
        out.append(" ".join(html.unescape(w) for w in re.findall(r"<WORD[^>]*>([^<]*)</WORD>", line)))
    return out


rows = []
for path in pages.files("rossi", "Ex"):
    leaf = int(path.stem[1:])
    read, _ = pages.parse(leaf, path.read_text(encoding="utf-8"))
    a = pages.tokens([r[3] for r in read if r[2] in ("text", "title")])
    b = pages.tokens(ocr(image(leaf)))
    ka, kb = [pages.key(w) for w, _ in a], [pages.key(w) for w, _ in b]
    for op, i, j, k, l in difflib.SequenceMatcher(None, ka, kb, autojunk=False).get_opcodes():
        if op == "equal" or "".join(ka[i:j]) == "".join(kb[k:l]):
            continue
        words = lambda t, x, y: " ".join(w for w, _ in t[x:y])
        rows.append((leaf, words(a, max(0, i - 3), i), words(a, i, j), words(b, k, l), words(a, j, j + 2)))
def letters(s):
    """The words, as latin-ref is asked: no accents or ligatures."""
    s = unicodedata.normalize("NFD", s.replace("æ", "ae").replace("œ", "oe").replace("Æ", "Ae").replace("Œ", "Oe"))
    return re.findall(r"[^\W\d_]+", "".join(c for c in s if not unicodedata.combining(c)))


everything = {}                                         # every word read, with its pages
for path in pages.files("rossi", "Ex"):
    leaf = int(path.stem[1:])
    for w, _ in pages.tokens([r[3] for r in pages.parse(leaf, path.read_text(encoding="utf-8"))[0] if r[2] in ("text", "title")]):
        for x in letters(w):
            everything.setdefault(x, []).append(leaf)

forms = {w for r in rows for w in letters(r[2] + " " + r[3])} | set(everything)
import json
from concurrent.futures import ThreadPoolExecutor
store = Path("sources/rossi/known.json")                # {form: known?}, so a second run asks only for new forms
known = json.loads(store.read_text(encoding="utf-8")) if store.exists() else {}
new = sorted(forms - set(known))
with ThreadPoolExecutor(6) as pool:
    for some, missing in pool.map(lambda c: (c, longs.unknown(c)), [new[n::6] for n in range(6)] if new else []):
        known.update({w: w not in missing for w in some})
store.write_text(json.dumps(known, ensure_ascii=False), encoding="utf-8")
bad = {w for w in forms if not known[w]}
def is_bad(w):
    return w in bad
kept = []
for r in rows:
    odd = [w for w in letters(r[2]) if is_bad(w)]
    noise = not letters(r[3]) or any(is_bad(w) or len(w) == 1 and w not in "aàeèo" for w in letters(r[3]))
    if not noise and abs(len(r[2]) - len(r[3])) < 25:
        kept.append(r + (("unknown word read" if odd else "") ,))
tsv.write(Path("sources/rossi/collation.tsv"), kept, ("leaf", "before", "read_1644", "ocr_1645", "after", "note"))
print(len(pages.files("rossi", "Ex")), "pages,", len(rows), "differences,", len(kept), "kept")

rare = [(leaf, w) for w, where in everything.items() if w in bad and len(set(where)) <= 2 for leaf in sorted(set(where))]
tsv.write(Path("sources/rossi/unknown.tsv"), sorted(rare), ("leaf", "word"))
print(len(rare), "words latin-ref does not know (names among them) -> sources/rossi/unknown.tsv")
