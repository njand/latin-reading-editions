# Busbecq: the scans compared

*Surveyed 2026-12-20 (prompt B). The printings themselves are described in `works/busbecq/editions.md`.*

## Where the scans are

**MDZ (Munich Digitization Center, BSB and the Bavarian state libraries)** has every printing that matters except
1589, and **every copy has hOCR** (`api.digitale-sammlungen.de/ocr/<id>/<page>` answered for page 20 of each). Images
by IIIF (`api.digitale-sammlungen.de/iiif/image/v2/<id>_<00020>/full/1000,/0/default.jpg`); text search by
`api.digitale-sammlungen.de/iiif/services/search/v1/<id>?q=<word>`. All reached with PowerShell `Invoke-WebRequest`
(as Castellio's notes advise for MDZ). The search page is client-side; its own API
(`www.digitale-sammlungen.de/api/search?query=…&pageSize=100`) gave the list below.

| MDZ id | Printing | Holding, shelfmark | Canvases |
|---|---|---|---|
| bsb10206508 | 1581 Antwerp | BSB Res/Germ.g. 358#Beibd.5 | 168 |
| bsb11098843 | 1581 Antwerp | SB Regensburg 999/Hist.pol.4619 | 170 |
| bsb10206778 | 1582 Antwerp | BSB Res/It.sing. 189 b | 136 |
| bsb11285963 | 1582 Antwerp | SuStB Augsburg Th H 485#(Beibd. 2 | 126 |
| bsb10206785 | 1595 Paris (Beys; probably the 1589 sheets) | BSB Res/It.sing. 1501 q | 376 |
| bsb00078821 | 1595 Frankfurt (Wechel heirs) | BSB ESlg/It.sing. 182 | 392 |
| bsb10916448 | 1605 Hanau | BSB Res/Eur. 138 | 378 |
| bsb11098742 | 1605 Hanau | SB Regensburg 999/Hist.pol.4163 | 418 |
| bsb10921519 | 1620 Munich | BSB Res/It.sing. 1506 a | 608 |
| bsb10921172 | 1633 Leiden (Elzevir) | BSB Res/It.sing. 189 da | 610 |
| bsb11096780 | 1633 Leiden | SB Regensburg 999/Hist.pol.1816b | 612 |
| bsb10715399 | 1740 Basel | BSB Bibl.Mont. 1253 | 604 |

Also at MDZ, not tested: 1605 bsb11098688, bsb10170250, bsb10466500, bsb10180936; 1620 bsb11247417; 1633 bsb10918490,
bsb10921171, bsb10715398, bsb11245309; 1660 Amsterdam bsb10921173, bsb11343385; 1689 Leipzig bsb11098746; German
1596 bsb00028112.

**Elsewhere** (not tested): archive.org has Google's scans of 1581 (`bub_gb_nv0QS19NhJEC`), 1620
(`bub_gb_CMzG5uTi7tYC`), 1633 (`bub_gb_EKzs2F1JIA4C`), 1740 (`bub_gb_Uvo51PGCq0gC`), and the 1660 London printings
(EEBO). Wellcome has Paris 1595 (`b12948640`); ULB Sachsen-Anhalt has Paris 1595 and Frankfurt 1595; the ÖNB has
Frankfurt 1595 (USTC's digitization links).

**1589: no scan found.** USTC lists none for its 21 copies. Both leads failed (2026-12-20): Gallica
`ark:/12148/bpt6k6386679f` is a printing of 1636 (its title page *M. DC. XXXVI.*, read by Nathan; Claude was stopped
by Gallica's bot check), and SLUB Dresden `digital.slub-dresden.de/id363432906` refused access to Claude and to
Nathan.

## OCR accuracy: one page each

The same passage of letter I (Buda to Belgrade by the Danube, *Animadverti … remiges*), read on the page image and
counted against MDZ's hOCR. Words about 200 a page. "Long s" = ſ read as f, which the vote repairs (PLAN.md, phase 1).

| Printing | Page | Errors other than long s | Long s read as f | Notes |
|---|---|---|---|---|
| 1595 Paris | bsb10206785 canvas 20 | 3 (*FÉLICITER* for small-caps *FELICITER*; a comma for *impositis.*'s full stop; *ſecuritaté* for the tilde of *ſecuritatē*) | about 15 | Roman type, ſ, æ, accents (*cùm*, *verò*, *quòd*), tildes (*Romanū*, *manū*, *securitatē*); small caps for *Feliciter* and the numerals; OCR keeps ſ where it sees it |
| 1581 Antwerp | bsb10206508 canvas 24 | 4 (*cos* for *eos*; *honeſtet,* for *;*; *xi.* for *x̄ii.*; a word run together) | about 10 | Larger type; *q.* for *-que* (*curribúsq.*, *latrociniaq.*, *neq.*), tildes, ct ligatures |
| 1633 Leiden | bsb10921172 canvas 36 | 2 (*x11.* for *xii.*; the line-end hyphen, printed as a dot, read as a full stop throughout) | 1 | Smaller roman, cleaner impression; the spelling already modernized (*v* and *u* distinguished: *navis*, *brevitatem*; *j*: *jamiam*; *cum* for *cùm*; *cœlo* for Paris *cælo*); *Heydones* in italic |

Seen but not counted: 1582 (bsb10206778 canvas 20), a smaller setting of the same passage; its OCR has *I. dierum* for
the numeral and reads the rest about as well as 1581. Frankfurt 1595 and Hanau 1605: only their title pages' OCR read
(clean).

**Verdict.** The OCR is good on every printing tested: a couple of errors per page beyond long s, which the vote already handles. The reading will still find the small things the OCR
gets wrong (numerals, small caps, punctuation), so every line is still read (PLAN.md, phase 1).

## Size

From the OCR of the Paris 1595 copy (bsb10206785), each page assigned to a letter by its running head (*Epistola
prima* …), headings left out; a letter that starts mid-page is counted with the page's running head, so the edges are
approximate:

| Letter | Canvases | Pages | Words (OCR) |
|---|---|---|---|
| I | 6–97 | 92 | about 19,300 |
| II | 98–111 | 14 | about 2,900 |
| III | 112–233 | 122 | about 25,600 |
| IV | 234–329 | 96 | about 20,200 |
| **The four letters** | | **324** | **about 68,000** |
| *De re militari consilium* | 330–376 | 47 | about 9,900 |

The 1881 translation runs to about 101,000 English words for the four letters (its text between the letter headings,
footnote markers left out), consistent with this.
