"""The vote for Rossi's `Ex` in page ranges, several processes at once (`lines rossi Ex` takes the 235 pages as one
alignment, which is slow). The shared code is used as it stands; each range is aligned with the same pages of 1645.
usage (repo root): python works/rossi/data/witnesses/vote_parts.py -> voted/Ex.voted.tsv, Ex.doubts.tsv"""
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
sys.path.insert(0, ".")
STEP, FIRST, LAST = 16, 15, 249
OUT = Path("sources/rossi/vote")


def part(a):
    import types
    from pipeline import lines, paths, works
    b = min(a + STEP - 1, LAST)
    image = lambda c: c if c <= 34 else c + 10          # canvas of 1644 -> image of 1645 (leaves.tsv)
    lines.leaves = lambda work, division: {"colonia-1644": list(range(a, b + 1)),
                                           "colonia-1645": [image(c) for c in range(a, b + 1)]}
    where = OUT / f"{a:04d}"
    (where / "voted").mkdir(parents=True, exist_ok=True)
    lines.paths = types.SimpleNamespace(**{**vars(paths), "witnesses": lambda name: where})
    return a, lines.make(works.load("rossi"), "Ex")


if __name__ == "__main__":
    starts = list(range(FIRST, LAST + 1, STEP))
    with ProcessPoolExecutor(8) as pool:
        for a, report in pool.map(part, starts):
            print(a, report, flush=True)
    for kind in ("voted", "doubts"):
        text = [(OUT / f"{a:04d}/voted/Ex.{kind}.tsv").read_text(encoding="utf-8").splitlines() for a in starts]
        rows = [text[0][0]] + [r for t in text for r in t[1:]]
        Path(f"works/rossi/data/witnesses/voted/Ex.{kind}.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8", newline="\n")
