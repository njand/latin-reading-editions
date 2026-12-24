# The dedication to Philip II: the printed text, for approval (gate 1)

*Prepared 2026-12-23. All items accepted and applied the same day: `text/orig/Ded.xml` is the approved text. As prepared: The draft, `data/review/Ded-orig.xml`, is built from the read lines with the section cuts of item 1,
and passes the TEI check. There are no corrections, so it is also the trial build.*

**Two decisions**: the sections and the text. "Accept as recommended" covers both.

**What was read.** Florence 1588, one unnumbered page between the title page and book 1 (archive.org image 10, the "Rome copy"): the heading *PHILIPPO REGI / CATHOLICO.* and 30 printed lines, 226 words,
one printed paragraph; no margin letters, notes, „ marks or foreign words. I compared every line by eye with the **Granada copy** (PDF page 3, right half) and with the Rome image, and the words with the OCR of Cologne 1589 (canvases 5–6),
Venice 1589 (7–8) and Antwerp 1605 (3–4). **The two copies agree with each other and with the read lines everywhere: no corrections.**

Places are given by the row of `works/maffei/data/witnesses/read/Ded/n0010.tsv`.

## For your decision

### 1. Three sections

The page is one paragraph. **Recommended: three sections**, each cut at a capital after a full stop.

| Section | Starts | First words | Words | What |
|---|---|---|---|---|
| Ded.0 | row 2 | *PHILIPPO REGI* | – | The heading |
| Ded.1 | row 4 | *SVPERIORIBVS annis* | 77 | (printed paragraph) Philip told him in Lisbon to go on with the history; why it stops at the death of John III |
| Ded.2 | row 15 | *Neque vero* | 92 | Why the book is dedicated to Philip |
| Ded.3 | row 26 | *Quæ me* | 57 | He asks the king to receive it kindly, and prays for him |

The alternative is one section, *Ded.1*, of 226 words, about the length of the longest sections in the books.

**Apply:** `Ded-sections.tsv` holds the list (its page column is empty, as the page has no number); the draft has the cuts.

**Decision:** 2026-12-23, Nathan: "Accept all three" (books 15, 16, the dedication). Applied the same day.

### 2. The printed text

**Recommended: approve it, with item 1 as decided** (*approved for now*). Then the page file and the cuts go into `read/Ded.read.tsv`, and `python -m pipeline orig maffei Ded` writes `text/orig/Ded.xml`.

**Decision:** 2026-12-23, Nathan: "Accept all three" (books 15, 16, the dedication). Applied the same day.

## Settled without you

- ***exigebant.* row 20:** the "small mark" after the *t* that the reader left out is the flourish of a swash *t*, the same in both copies. The reading is right; the note in the doubts file can say so.
- **Kept as printed, clear in both copies:** *splendidave* row 25, with *v* inside the word (so also in the other three printings); *syncera* row 26 (*sincera* in Venice and Antwerp); *Idipsum* row 18, one word; *fœtus* row 28 with œ (*fætus* in Cologne and Venice, by the OCR).
- **Words broken at the line's end without a hyphen,** in both copies: *ve / nisses*, *no / mine*, *perseque / rer*, *no / minatim*, *po / tissimum*, *fir / mamentum*.
- **The other printings** show no difference of wording, as `data/calibration/collation-1588-1589.md` found for Cologne. Antwerp leaves out some commas.
- **Abbreviations written out:** *&*, *-q.* (twice with an accent over the *q*: *studioq́.*, *meaq́.*), the tilde in *contextũ* and *Clemẽtiam*.

## Unverified

- The other printings are cited from OCR, not from their page images. Accents and stops in them were compared only in passing.
- The draft's TEI title calls the division "the dedication to Philip II", in English, because `work.tsv` does; the books have Latin labels there (*Liber Prīmus*). A Latin label can be chosen in phase 2.
