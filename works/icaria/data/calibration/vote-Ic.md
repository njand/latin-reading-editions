# *Icaria*'s vote, scored (prompt D, 2026-12-25)

`python -m pipeline lines icaria Ded` (`Lect`, `Ic`): the OCR of Ingolstadt 1637 (MDZ hOCR), each word checked against 1667 (MDZ hOCR). A first run, compared below, also had archive.org's copy
of 1637 voting (`djvu.xml`, ABBYY 9.0). Pages in `data/witnesses/leaves.tsv`, output in `data/witnesses/voted/`. `python -m pipeline score icaria Ic` scores it on the gold pages.

## The result

**The voted lines beat the raw OCR, 421 words right of 440 against 387, but the voters are not the reason.** 1667 now votes alone (`HUMAN.md` decided 8). The gain comes from the last step, which makes f into s where latin-ref knows only the s form. With no voters at all that step
alone scores best; the two voters first decided on took 9 words away again.

Five gold pages, 440 words (1, 28, 88, 160, 300):

| Lines | Words right | Same letters, accents, case and stops | Accented words right (of 50) | With a circumflex (of 25) |
|---|---|---|---|---|
| Raw OCR of 1637 | 387 (88.0%) | 365 | 23 | 7 |
| Voted, both voters (the first run) | 412 (93.6%) | 387 | 23 | 7 |
| Both voters, a single reading kept as a doubt only | 420 (95.5%) | 394 | 25 | 8 |
| **1667 as the only voter, its readings only doubts (decided 8; the files in `voted/`)** | **421 (95.7%)** | 395 | 25 | 8 |
| No voters, f to s only | 421 (95.7%) | 395 | 25 | 8 |

By page, words right, raw → both voters → no voters (1667 alone scores the same): p. 1, 62 → 67 → 69 of 71; p. 28, 76 → 86 → 85 of 91; p. 88, 86 → 92 → 92 of 95; p. 160, 86 → 92 → 94 of 98;
p. 300, 77 → **75** → 81 of 85. On p. 300 the vote with both voters is worse than the raw OCR.

*Right* is `score`'s measure (case, accents and ſ set aside). The third column closes the spaces MDZ's OCR puts before stops, which `score` does not do, so `score` prints lower "exact" figures (264 raw,
291 voted). An accented word is right if its letters and accents are all right; tildes are not counted. The variants were run to a scratch folder. 440 words are a small sample: one or two words' difference means nothing, the 9 words
and p. 300 are worth acting on.

## Why the two voters did harm

- **Single readings.** Where archive.org's copy has nothing usable, 1667 alone replaced the base's word (2,634 places): *Pedester* became *dester*, *digitô* became *digi*, *aut* became *auc*, *Mecum erant* became *Mecumerant*. The one-voter
  rule (I8 c) did not reach this, because the work then had two voters.
- **archive.org's OCR is too poor to vote.** Alone, it has a word aligned at only half the places (20,722 of 41,120 have none) and disagrees at half of the rest. Of 40,827 places, two voters outvoted the base at 195.
- **1667 is useful as a flag.** Alone, it lists 6,001 doubtful words in `Ic`. On the gold pages that is 50 words, among them about 12 of the 17 places still wrong (matched by script); the other five are mostly f for s
  (*fuam*, *finè*), which a reader sees at once.

**The accents have to come from the page.** The OCR has half of the accented words right and under a third of those with a circumflex. No voter can restore them: the vote strips a voter's accents, and 1667 drops many.

## Decided (`HUMAN.md` 8, 2026-12-25)

1. **1667 votes alone.** By I8 (c) its readings are doubts and never replace a word.
2. **archive.org's copy is the reader's second image.** Its page images are far sharper than MDZ's (2,500 pixels wide against 695), and on all five gold pages they settled the accents. `leaves.tsv` says which image shows which page.

## The runs (1667 alone)

| Division | Pages | Text lines | Words | ok | lone | unvoted | f to s |
|---|---|---|---|---|---|---|---|
| Ded | 11 | 228 | 1,136 | 906 | 175 | 55 | 72 |
| Lect | 9 | 196 | 872 | 691 | 132 | 49 | 41 |
| Ic | 343 | 8,357 | 40,899 | 34,334 | 4,922 | 1,643 | 2,391 |

*lone*: 1667 reads otherwise, and the base's word stands as a doubt; *unvoted*: 1667 has no word there. The doubts files list both; the 6,001 above leaves out rows that are only stops.
*Words* here includes stops, which MDZ's OCR sets as words of their own; `Ic` has about 31,500 words of two letters or more (`scans.md`).
Page numbers that stand on a line of their own after the running head are still read as text lines: the reader drops them.

## What changed in the shared code (I8)

- **a.** `pipeline/djvu.py` reads archive.org's `djvu.xml`, which does give each word's place; `fetch --hocr` downloads it where an item has no hOCR.
- **b.** A `facing` line in `work.tsv` names a voter whose scan shows the facing page; its words beyond the gutter do not vote (2,201 of 46,540 words of 1667, nearly all scraps by the pages looked at; a few real words go with them).
  **It has to be named scan by scan:** a first version applied to every voter changed Maffei's vote.
- **c.** With only one voter the base's word stays, and the other reading is a doubt (status `lone`).
- `leaves.tsv` may give a witness several rows for one division, which archive.org's repeated pages need.

Checked: 101 tests pass (7 new; the two that expected a lone voter to win now expect a doubt). The vote rerun on all 17 of Maffei's divisions gave files byte for byte the same as before, and `check maffei` passes.

## The gold pages

Read on MDZ's image, every accent then checked on archive.org's copy (`gold/`). The two copies agreed throughout. On p. 1 the comma after *Statim* is clear only in archive.org's copy.
