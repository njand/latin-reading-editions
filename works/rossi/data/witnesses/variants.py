"""The collators' and proofreaders' logs -> data/variants-1645.tsv: every difference of 1645 seen on its page.
usage (repo root): python works/rossi/data/witnesses/variants.py"""
import csv, re
from pathlib import Path
R = Path("works/rossi/data/witnesses/read")
key = lambda s: re.sub(r"\W", "", s.lower())
rows = {}
for f in sorted((R / "collation").glob("*.tsv")):
    for r in csv.reader(open(f, encoding="utf-8"), delimiter="\t", quoting=3):
        if r and r[0].lstrip("n").isdigit():
            r += [""] * 6
            rows.setdefault(int(r[0].lstrip("n")), []).append([r[1], r[2], r[3], r[4], r[5]])
for f in sorted((R / "proof").glob("[0-9]*.tsv")):
    for r in csv.reader(open(f, encoding="utf-8"), delimiter="\t", quoting=3):
        if len(r) > 4 and r[0].lstrip("n").isdigit() and r[2] == "1645":
            leaf = int(r[0].lstrip("n"))
            if not any(key(r[3]) and (key(r[3]) in key(o[1]) or key(o[1]) and key(o[1]) in key(r[3])) for o in rows.get(leaf, [])):
                rows.setdefault(leaf, []).append([r[1], r[3], r[4], "proofread", " ".join(r[5:])])
out = ["page\tleaf\tline (about)\t1644\t1645\tkind\tnote"]
for leaf in sorted(rows):
    out += ["\t".join([str(leaf - 14), str(leaf)] + x) for x in sorted(rows[leaf], key=lambda x: int(re.sub(r"\D", "", x[0]) or 0))]
Path("works/rossi/data/variants-1645.tsv").write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")
print(len(out) - 1, "rows")
