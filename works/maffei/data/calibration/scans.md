# Maffei, *Historiarum Indicarum libri XVI*: the scans (survey in progress)

*2026-12-20. The tables of scans list what the searches returned (catalogue data as shown); what was opened and
scored is in the sections after them.*

## MDZ (searched through `www.digitale-sammlungen.de/api/search`, in the browser pane: scripted requests now get a bot check)

| Printing (as catalogued) | MDZ ids |
|---|---|
| Cologne 1589, Mylius/Birckmann (with *Selectarum epistolarum*) | bsb10173993 (Hbks/X 7 b), bsb10143392 (2 H.as. 320), bsb11197027 (Augsburg 2 Gs 530); map bsb00013289 |
| Venice 1589, Zenarius | bsb12155750 (Dillingen), bsb11211890 (Augsburg 4 Gs 1507), bsb11345958 (Passau) |
| Cologne 1590, Mylius/Birckmann | bsb10183383, bsb10183384, bsb11098673, bsb11286495 |
| Cologne 1593, Mylius/Birckmann | bsb11055531 |
| Antwerp 1605, Nutius | bsb11098704, bsb10568637 |
| Vienna 1752, Bernardi | bsb11197028 (*Selectarum epistolarum* bsb11197029) |
| *Selectarum epistolarum ex India libri quatuor*, "S.l. [ca. 1588]" | bsb10183376: possibly the second part of Florence 1588; to check |

No Florence 1588 found at MDZ.

## archive.org (advancedsearch API)

| Printing | Identifier |
|---|---|
| **Florence 1588, Philippus Iunta** (Rome BNC copy via Google Books) | bub_gb_zOibVyJgfdoC |
| Lyon 1589, Iunctae (JCB) | ioannispetrimaff00maff_0 |
| Venice 1589, Zenarius (JCB) | ioannispetrimaff00maff_2 |
| Cologne 1589, Birckmann (Naples) | bub_gb_LWmEoVuYaokC |
| Bergamo 1590, Comino Ventura (JCB) | ioannispetrimaff00maff_1 |
| Cologne 1590 | india.history.resource.112195 |
| Cologne 1593 (JCB; Rome) | ioannispetrimaff00maff_3, bub_gb_IhtBDgL9kkEC |
| Antwerp 1605 (Rome, two) | bub_gb_Iu5wl9SICG8C, bub_gb_bQYTJnA_qEgC |
| Caen 1614, Mangeant ("omnia ab auctore r[ecognita]"?) | bub_gb_hkc6bkVXN4gC |
| Italian: Serdonati, Venice 1589 (Zenaro); Bergamo 1702 and 1749; Milan 1806; 1830; Naples 1844 | bub_gb_MwvWBa138bEC, leistoriedellin00jesugoog, india.history.resource.100151, leistoriedellein01–03maff, bub_gb_5wkHTsMbAcEC, leistoriedellei00jesugoog |

## OCR on one passage (2026-12-20)

The opening of book 1 (*Aeternae mentis numen …*), Florence's page 1 (about 230 words) against its page image
(archive.org n12); the MDZ printings over the same words as far as their OCR was printed (about 100–200 words, so
their counts are rough). "Errors" leave aside long s read as f, which every OCR here does.

| Printing | OCR | Errors besides long s |
|---|---|---|
| Florence 1588 (archive.org's OCR, ABBYY FineReader 11.0 per the item's metadata; djvu.txt and hOCR) | poor | **about 45**: *primordii\**, *vmucrlaparitcr*, *8C*, *linguUgu*, *St* for &, *mre prx*, *clt* for est, *coelctii*, *eiulmodi*, *w* for vt, *1'eruitutccommutarctiucpaulatim* … roughly one word in four; the stained paper is the likely cause |
| Cologne 1589 (MDZ bsb10143392 canvas 7, hOCR) | good | about 4: *cuentis*, *dira*, *genushumanum*, *ſcelusat-* run together |
| Venice 1589 (MDZ bsb11211890 canvas 61) | good | about 3 in the part read: *mentisnumen*, *MAFFEIL*, *exiftimar re* |
| Antwerp 1605 (MDZ bsb11098704 canvas 73) | good | about 6: *ETERNA*, *viti*, *latenzia*, *eiufinodi*, words run together |

So Florence's own OCR would give the vote little; the MDZ voters would carry it, and every line is read on the page
in phase 1 anyway.

## Size (Florence 1588's OCR)

The histories fill images 12–342 of the Florence scan (about 331 pages). Words per book, counted in the OCR between
each book's first running head (or the preceding *Libri … Finis*) and the next, running heads left out; OCR splits
and junk inflate these a little, so take them as about ±10%:

| Book | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Words (thousands) | 14.3 | 9.4 | 9.5 | 10.0 | 9.7 | 7.0 | 10.4 | 12.8 | 8.9 | 9.2 | 11.1 | 13.0 | 9.9 | 10.1 | 9.2 | 11.2 |

**Total about 166,000 words** for the sixteen books (Busbecq's four letters: about 68,000). The letters and the
*Life of Ignatius* that follow come to about 127,000 more in the same OCR.

## Still to do

Check whether the Bergamo 1747 *Opera omnia* includes the work; look at Gallica, e-rara, BDH and Internet Culturale
for another 1588 copy with a cleaner scan; the collation proposed in `HUMAN.md` M1.

## A second Florence 1588 copy (2026-12-22, for book 3's missing page)

The archive.org scan (`bub_gb_zOibVyJgfdoC`) lacks p. 60: image 70 is p. 59 and image 71, printed *67*, is p. 61
(book 3's setup, `leaves.tsv` L3). The University of Granada's repository holds a Florence 1588 copy as a PDF:
https://digibug.ugr.es/handle/10481/3979 (record read in the browser; the PDF, `A-006-165.pdf`, 58.5 MB, not yet
downloaded or seen). The record: *Florentiae: apud Philippum Iunctam*, 1588; [2] h., 570 p., [1] h. en bl., [28] p.,
folio; sign. [ ]2, A-Z6, Aa-Zz6, Aaa6, Bbb-Ddd4, Eee6; with the *Selectarum epistolarum libri IV* and Loyola's *Vita*;
"Errores de pag., 67 por 61, 594 por 394, 480 por 470, 464-465 por 474-475" (so p. 61 printed *67* is the edition's
own misnumbering, not a sign of a lost leaf beyond p. 60); vellum binding; CCPB000016468; licence CC BY-NC-ND 3.0 (the
scan's images; the 1588 text itself is out of copyright). Unverified until the PDF is opened: that it has p. 60, and
that it is the same setting as the Rome copy.
Download (Nathan's OK, 2026-12-22 09:27): the repository answers a script with a bot check (Anubis), which Claude
does not get past, and the browser pane would not open the PDF; Nathan to download it by hand into
`sources/maffei/granada-1588/`.
Downloaded by Nathan (09:25): `A-006-165.pdf`, 61,350,839 bytes, 304 PDF pages, each a two-page spread, 1-bit CCITT
images at 300 ppi (4638×3437); producer Pixel Translations PIXPDF, 2010-04-07. PDF page 36 shows pp. 64–65 (LIBER
TERTIVS running head; seen at thumbnail size), so pp. 60–61 should be PDF page 34. p. 60 being read from it, and the
setting compared with the Rome copy on pp. 59 and 61 (09:33).

**A second missing page (2026-12-22, book 10's setup):** the archive.org scan also lacks p. 192. Image 201 is p. 191 (printed *181*;
Granada prints *191*) and image 202 is p. 193, so from there page = image − 9. Granada has p. 192 on PDF page 100, left half,
legible but blotched at the lower left (reported by the setup agent). Not read yet: to be read as p. 60 was, when book 10 is read.
