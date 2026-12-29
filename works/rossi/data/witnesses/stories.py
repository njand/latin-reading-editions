"""The readers' notes on every story (read/plots/*.tsv) and the read text's own word counts -> data/stories.tsv
usage (repo root): python works/rossi/data/witnesses/stories.py"""
import csv, re
from pathlib import Path
W = Path("works/rossi/data/witnesses/read")
ROMAN = dict(I=1, V=5, X=10, L=50, C=100)
def number(s):
    return sum(-ROMAN[a] if ROMAN.get(b, 0) > ROMAN[a] else ROMAN[a] for a, b in zip(s, s[1:] + " "))
words, title, page, now, printed = {}, {}, {}, None, ""
with open(W / "Ex.read.tsv", encoding="utf-8") as f:
    for r in csv.DictReader(f, delimiter="\t", quoting=3):
        if r["kind"] == "page":
            printed = r["text"]
        elif r["kind"] == "title":
            m = re.match(r"([IVXLC]+)\.\s*(.*)", r["text"])
            if m:
                now = number(m[1]); title[now] = m[2]; page[now] = printed; words[now] = 0
            elif now:
                old = title[now]
                title[now] = old[:-1] + r["text"] if old[-1] in "-=" else old + " " + r["text"]
        elif r["kind"] == "text" and now:
            words[now] += len(r["text"].split()) - (r["text"][-1] in "-=")
rows = {}
for path in sorted((W / "plots").glob("*.tsv")):
    for line in path.read_text(encoding="utf-8").splitlines():
        c = [x.strip() for x in line.split("\t")] + [""] * 3
        if re.fullmatch("[IVXLC]+", c[0]):
            rows.setdefault(number(c[0]), []).append(c)
out = ["number\troman\tpage\twords\tmoral opening (est.)\tgrade\ttitle (1644)\tplot\ttroubling"]
for n in sorted(title):
    for c in rows.get(n, [[""] * 6]):
        out.append("\t".join(map(str, (n, c[0], page[n], words[n], c[2], c[3], title[n], c[4], c[5]))))
Path("works/rossi/data/stories.tsv").write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")
print(len(title), "titles;", sum(words.values()), "words; without a note:", [n for n in title if n not in rows])
