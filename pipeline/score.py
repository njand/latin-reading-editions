"""Scoring the vote against a page read on its image (prompt D; works/<work>/data/calibration/gold/).

A gold file holds one printed line per line, as read on the page (s for ſ), `#` lines for comments, the running
head and catchword left out. Words broken over a line with a hyphen are joined, in the gold and in the lines
scored alike. A word counts as right when its comparison key (vote.norm: case, accents, ſ and the -q. abbreviation
aside) equals the gold's; `exact` also asks for the same letters, case and punctuation (s for ſ)."""

import csv
import difflib
import re

from pipeline import paths, vote


def words(lines):
    out, carry = [], ""
    for line in lines:
        tokens = line.split()
        if not tokens:
            continue
        tokens[0] = carry + tokens[0]
        carry = ""
        if tokens[-1].endswith("-") and len(tokens[-1]) > 1:
            carry = tokens.pop()[:-1]
        out.extend(tokens)
    if carry:
        out.append(carry)
    return out


def gold_lines(path):
    return [l for l in path.read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#")]


def score(gold, candidate):
    """{words, right, exact, wrong: [(gold, candidate)]} for candidate lines against gold lines."""
    g, c = words(gold), words(candidate)
    gk, ck = [vote.norm(w) for w in g], [vote.norm(w) for w in c]
    right = exact = 0
    wrong = []
    for op, a0, a1, b0, b1 in difflib.SequenceMatcher(None, gk, ck, autojunk=False).get_opcodes():
        if op == "equal":
            right += a1 - a0
            exact += sum(g[a0 + k] == c[b0 + k].replace("ſ", "s") for k in range(a1 - a0))
        else:
            wrong.append((" ".join(g[a0:a1]), " ".join(c[b0:b1])))
    return {"words": len(g), "right": right, "exact": exact, "wrong": wrong}


def division(work, division):
    """Score the voted lines (and the raw OCR) of a division on every gold page of its leaves:
    [(gold file, column, result)]."""
    voted = paths.witnesses(work.name) / "voted" / f"{division}.voted.tsv"
    if not voted.exists():
        raise SystemExit(f"score: no {voted.name}; run `python -m pipeline lines {work.name} {division}`")
    with voted.open(encoding="utf-8", newline="") as f:
        rows = [r for r in csv.DictReader(f, delimiter="\t") if r["kind"] == "text"]
    leaves = {int(r["leaf"]) for r in rows}
    out = []
    for gold in sorted((paths.data(work.name) / "calibration" / "gold").glob(f"{work.base.key}-n*.txt")):
        leaf = int(re.search(r"-n(\d+)\.txt$", gold.name).group(1))
        if leaf not in leaves:
            continue
        page = [r for r in rows if int(r["leaf"]) == leaf]
        for column in ("ocr", "voted"):
            out.append((gold, column, score(gold_lines(gold), [r[column] for r in page])))
    return out
