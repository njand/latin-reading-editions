# Collation test: Florence 1588 against Cologne 1589

The test of `HUMAN.md` M1 and decided 1, run 2026-12-20. It asks whether Cologne 1589's "Omnia ab Auctore recognita"
means wording that Maffei changed. If it does, Cologne 1589 is recommended as base. If only spelling, punctuation and
misprints differ, Florence stays the base.

**Result: no difference in wording on any of the five passages (about 2,000 words). Florence stays the base.**

## Method

- **Florence 1588** (archive.org bub_gb_zOibVyJgfdoC): each page read whole on its page image (`/page/nN_w1200.jpg`;
  N is the 0-based image number of the hOCR page index). Its own OCR was used only to find the pages.
- **Cologne 1589** (MDZ bsb10143392): the same passage found through MDZ's search-within API, then read in its hOCR
  (`api.digitale-sammlungen.de/ocr/bsb10143392/<canvas>`). Wherever the hOCR disagreed with Florence in a word, that
  word was read on the Cologne page image (IIIF region crop).
- Compared word by word, leaving aside spelling (u/v, æ/e, -q./-q;/-que, accents such as *cùm*, *verò*, *quò*),
  punctuation and line breaks.

| Passage | Florence 1588 | Cologne 1589 | Words (about) |
|---|---|---|---|
| Dedication *Philippo Regi Catholico*, whole | image 10 (unnumbered leaf) | canvases 5–6 | 330 |
| Book 1: Columbus, the line of Alexander VI, Dias | image 26, p. 15 | canvases 22–23, pp. 14–15 | 600 |
| Book 6: China, fishing with cormorants, the examinations | image 125, p. 115 | canvases 121–122, pp. 113–114 | 560 |
| Book 11: Suleiman Pasha at Aden, Silveira at Diu | image 226, p. 217 | canvas 223, p. 215 | 560 |
| Book 16: Barreto at Goa; Brazil, Anchieta, Piratininga | image 330, p. 321 | canvases 324–325, pp. 318–319 | 560 |

## Differences

**In wording: none.** Every word of the five Florence pages is in Cologne, in the same order, with nothing added or
left out. Two passages that a reviser might have touched stand unchanged: the dedication's account of the commission
from Philip II, and in book 16 *qui prouinciam hodie regit, Iosephus Anchieta Cantaber*. Anchieta's term as provincial
of Brazil is believed to have ended in 1587 (unverified, from memory), yet Cologne still says *hodie regit*.

**Words where the Cologne hOCR seemed to differ, checked on the Cologne image** (all the same word as Florence):

| Passage | Florence (page image) | Cologne hOCR | Cologne page image |
|---|---|---|---|
| Book 6, p. 115 / 113 | *non valeant* | *valeat* | *valeãt* (= *valeant*) |
| Book 11, p. 217 / 215 | *Mustafæ Mammaluco* | *Mustafa* | *Mustafæ* |
| Book 11, p. 217 / 215 | *perquã serena fronte* | *per serena* | *per q̃ serena* (= *perquam*) |
| Book 16, p. 321 / 319 | *Piratiningæ incolas* | *Piratininga* | *Pira-* at a line's end, then *…ngæ incolas* (the crop cut the line's first letters); the ending is *-æ*, so *Piratiningæ* |
| Book 1, p. 15 | *præsertim quam oblatam* | *qua* | not cropped: *quã* with the tilde lost is the likely reading; the wording is the same either way |

**In spelling and setting** (not wording, noted for the voters):

- Cologne writes out Florence's *-q.* as *-que* or *-q;* (*studioq.* → *studioque*; *totumq.* → *totumque*;
  *cumque* → *cumq;*), and adds grave accents to adverbs and conjunctions (*cùm*, *verò*, *quò*, *postremò*,
  *primùm*, *diutissimè*).
- Word division: Florence *necopinata*, Cologne *nec opinata* (book 16).
- Cologne is a new setting in a smaller page: its page numbers run with Florence's in book 1 (p. 15 on both) and
  fall behind later (book 6: 2 pages; book 11: 2; book 16: 2–3).

## What it means

The "recognita" of Cologne 1589's title page shows no revision on five pages across the work. The likeliest
reading is a publisher's claim that the reprint follows the author's own text (unverified: nothing seen says what
Birckmann meant). This is a sample: a change on another page is not ruled out, and the vote of every line against Cologne,
Venice and Antwerp in phase 1 will show any that exist.

Florence 1588 stays the base (decided 1). Cologne 1589 is the first voter, as M1 proposed.

## Books 1–7 compared by script (2026-12-22)

Florence's read lines for books 1–7 (71,670 words) were compared with Cologne's OCR, keeping the places where Antwerp 1605's OCR
has the same difference; the differences that were not plain OCR errors or Florence misprints were then read on Cologne's page images. These
differ in wording, and all were seen on the Cologne page:

| Florence | Reading | Cologne 1589 | Canvas |
|---|---|---|---|
| p. 59.25 | *satisfactionem accepere* | *accipere* | 65 |
| p. 61.10 | *quòd et ex præscripto* | *quòd ex præscripto* | 68 |
| p. 72.31 | *intermistas* | *intermissas* | 80 |
| p. 75.53 | *sese hostes offundunt* | *effundunt* | 83 |
| p. 77.39 | *masculum nuper ac durum in armis genus* | *asperumque* | 85 |
| p. 78.3 | *mysteria visebantur* | *videbantur* | 85 |
| p. 81.22 | *decresse* | *decreuisse* | 89 |
| p. 91.25 | *societatem instituat* | *instituit* | 99 |
| p. 106.5 | *Ex ijs* | *Et ijs* | 114 |
| p. 116.27 | *regius est colos* | *color* | 123 |
| p. 138.53 | *multa indigna et acerba* | *indigna et acerba* | 145 |
| p. 141.8 | *in deditionem accepit* | *in ditionem* | 148 |

None in books 1–2. Venice 1589's OCR shows none of them. Only *asperumque* cannot be a compositor's or corrector's slip or a small
normalization; nothing is added or rewritten. So Cologne was lightly corrected by someone, but this is no author's revision of any size, and
**Florence stays the base** (decided 1). Limits: a difference that Antwerp does not share, or that OCR hid, is not in this list.
Books 8–16 can be compared the same way once they are read.

**Added the same day, from book 5's gate 1.** The script missed two differences:

- p. 104.5 *magistratum exercenti* (both copies of Florence): *Præturam exercenti* in Cologne 1589 (canvas 112, seen) and in Venice 1589 (canvas 234, seen), where
  the word is **on a printed slip pasted over the line**; *præturam* in Antwerp 1605 (canvas 221, OCR). The script missed it because it counted a
  difference only where Cologne and Antwerp vary over exactly the same words, and Cologne's *exercēti* upset that. A slip pasted in after printing means the change was
  thought to matter. Its source is unknown; an author's correction is possible, not shown. A search of the four printings' OCR found no errata list.
- p. 92.4 *gloriabantur*: *gloriabatur* in Cologne and Antwerp (OCR).

**Checked at once, more loosely, for books 1–9** (93,830 words): every place where Venice's OCR agrees with Cologne's or Antwerp's against Florence. Of 401, all but
*Præturam* are OCR errors, Florence misprints corrected, or known (*quoad* for *quod*, p. 11.6, ordinary type in Venice 1589, canvas 77, seen; an *a* is added in ink in the Rome
copy of Florence). So *Præturam* is the one change of wording found that Venice shares, and decided 1 stands. Not done: looking for other slips in Venice on its
images, and whether its other two scans at MDZ (bsb12155750, bsb11345958) have this one.

## Two changes of wording in book 16 (2026-12-23)

Found on checking book 16's printed text; Cologne's page images seen (canvases 319 and 331, pp. 313 and 325).

| Florence 1588 | Cologne 1589 (image) | Venice 1589, Antwerp 1605 (OCR only) |
|---|---|---|
| p. 316.8 *tum duo in primis horrenda fuere naufragia* | *tũ duo præsertim horrenda fuêre naufragia* | *præsertim* |
| p. 327.47 *quorum plerique in iis terris nupserant* | *quorum plerique in ijs terris matrimonio sese illigauerant* | *matrimonio sese illigauerant* |

Neither is a compositor's slip: the first avoids a second *in primis* three lines on, the second corrects *nubere*, properly said of a woman. With *Præturam* in book 5 they are three deliberate changes that all the later printings compared share, and they fit Cologne's title-page
claim *Omnia ab Auctore recognita*. That Maffei made them is likely, not proved. So the finding above, that no wording differs, holds for the pages collated there, not for the whole work.
