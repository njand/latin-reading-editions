# Book 1's vote, scored (prompt D, 2026-12-20)

`python -m pipeline lines maffei L1`: Florence 1588's OCR (archive.org hOCR, ABBYY FineReader 11.0) on images
12–40, each word checked against Cologne 1589, Venice 1589 and Antwerp 1605 (MDZ hOCR; pages in
`data/witnesses/leaves.tsv`). Output: `data/witnesses/voted/L1.voted.tsv` and `L1.doubts.tsv`.
`python -m pipeline score maffei L1` scores it on the gold pages.

## The run (second pass, with the four fixes below)

29 pages, 1,421 text lines, 15,151 words (about 14,300 expected from the survey's count; the rest is mostly stray
stops the OCR reads as words).

| Status | Words | What it means |
|---|---|---|
| ok | 9,069 | a voter agrees with Florence's OCR |
| long-s | 194 | a voter agrees but for a long s the OCR read as f; f made s (not a doubt) |
| voted | 4,709 | two or more voters agree against the OCR; their reading replaces it |
| single | 156 | one voter read the place; its reading replaces the OCR |
| split | 541 | the voters disagree with the OCR and each other; OCR kept |
| unvoted | 482 | no voter has a word aligned here; OCR kept |
| inserted | 916 words (779 places) | two voters agree on words Florence's OCR lacks; put in |
| f-to-s | 864 | f made s where latin-ref knows only the s form (fix 3; not a doubt) |

Doubts listed for the reader (`L1.doubts.tsv`): 6,667 rows: every voted, single, split and unvoted word and every
insertion. (The first pass's "1,248 doubts" was a miscount: voted words were listed then too, 5,942 rows.)

## Score on pages read on the image

Gold pages, each read on its page image: p. 15 (image 26, `gold/florence-1588-n0026.txt`, 553 words) and p. 24
(image 35, `gold/florence-1588-n0035.txt`, 545 words; read with 2x crops, the margin letters D and E left out).
Scored with `pipeline/score.py`: a word is right when its comparison key matches (case, accents, ſ and *-q.*
aside); exact also asks for the same letters, case and punctuation.

| Words right (key) | p. 15 | p. 24 |
|---|---|---|
| Florence's raw OCR | 284 (51.4%) | 266 (48.8%) |
| Voted lines, first pass | 439 (79.4%) | 434 (79.6%) |
| + fix 1: `»` and `*` as hyphens | 439 (79.4%) | 442 (81.1%) |
| + fix 2: insertions two voters agree on | 469 (84.8%) | 466 (85.5%) |
| + fix 3: f → s from latin-ref | 503 (91.0%) | 493 (90.5%) |
| + fix 4: garbled running heads | **504 (91.1%)** | **493 (90.5%)** |

Exact (letters, case and stops too) now: 424 (76.7%) and 416 (76.3%); first pass 370 (66.9%) and 375 (68.8%).

**Gold p. 15 corrected, 2026-12-21.** Reading the page again for the pilot of prompt E, at 2x, found four places
where the gold file was wrong: *vterẽtur* (the gold had *vteretur*; the tilde is clear), *quòd* (line 2), *contrà*,
and *cùm que* (the gold had *cumque*). The gold now follows the page. Rescored: p. 15 has 554 words, the vote gets
504 right (91.0%, unchanged) and 423 exact (76.4%).

**Gold p. 24 corrected, 2026-12-21.** Leaf 35's reader found the gold file wrong in six places, each checked on the
image: *quæsijssent* (gold *quæsiissent*), *parno* (gold *paruo*; the page prints *n*, though the sense wants
*paruo*), *exscen-* (gold *excen-*), *iisdem* (gold *ijsdem*), *agnoscunt,* (gold *agnoscunt.*), and the gold's last
line *tantur.*, which is the catchword, not a line. Rescored: p. 24 has 545 words, the vote gets 492 right
(90.3%) and 414 exact (76.0%); the OCR 267 right (49.0%). Both pages together: the vote is about 90.6% right per
word.

An earlier estimate of "about 96%" (in `HUMAN.md`, from the first 13 lines and with f for long s not counted) was
wrong; these page-wide counts replace it.

## The fixes (all kept: each raised the score or, for fix 4, cleaned the book without lowering it)

1. **A printed hyphen misread as `»` or `*`** (*al» ter*, *ora» re*, *imer\* ierant*): `vote.HYPHENS` treats a
   line-final `»` or `*` as a hyphen, so the word is joined and voted whole; where the OCR's word is kept, the
   draft line shows `-`.
2. **Words Florence's OCR dropped** (*comitatu*, *Dei*, *voluntatem ac*, *qui pretiosis mercibus*): where two
   voters agree on up to six words aligned to nothing in Florence, they are put in (`Vote.insert`, listed as
   `inserted` doubts). The voters' stops are left out: Florence's own are read on the page. On the two gold pages
   51 places get insertions; two are wrong, both where the voters print as two words what Florence prints as one
   (*quam* put before *quamprimum*, p. 15; *fi* before *quis* for *siquis*, p. 24). The voters' f for ſ in an
   insertion (*eft*, *funt*, *fupra*) is then mended by fix 3.
3. **f for long s** (*confilio*, *Lufitano*, *poffet*, *funt*), which the voters' OCR shares: `pipeline/longs.py`
   asks latin-ref (`macron-check --more`, the known forms of its macron database) about each word with an f
   and its s variants; a word is mended only when latin-ref knows no f form and exactly one s form. Where both
   exist (*fine*/*sine*, *fit*/*sit*, *fortes*/*sortes*) or neither (names: *Caimales*), the word is left. On the
   gold pages no true f was made s.
4. **Running heads garbled by the OCR** (*’ \ ' LTBER PRIMVS. T". TH*, *»6 HISTORIARVM TND3CARVM*, *LIBER
   -PRl‘MVSo*), in Florence and the voters: `lines.is_head` matches the head loosely among a page's first three
   lines. Every running head of book 1 is now marked head. One side effect: the book's title on its first page
   (*INDICARVM / LIBER PRIMVS.*, image 12) is marked head too; it stays in the `ocr` column and the reader takes
   it from the page.

## Where the voted lines are still wrong (about one word in eleven)

- **Garbled stretches of Florence's OCR** (*ardillime familianlfimeq. coirplcditur.iudcci.m* for *arctissime
  familiarissimeq. complectitur. inde cum*; *citroqAra* for *citroque frustra*): several wrong words in a row give
  the alignment no anchors, so the voters' words are not brought in. The largest class left.
- **f/s that latin-ref cannot settle**: *-q.* forms of names (*Perfarumq.*), and words with both forms
  (*fane*/*sane*): the reader settles them on the page.
- **Words split by stray marks** (*dignis fimi*, *Fernãdus* with a stray *i*).
- **Stray punctuation tokens** from the OCR: harmless for the words; the reader places the stops from the page.

## Next

- Prompt E reads book 1 on the page images from these voted lines (needs M4: how non-Latin words are recorded).
- If garbled stretches still cost the reader much, try anchoring the alignment on line starts there.
