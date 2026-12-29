# Rossi, *Exempla*: the printed text (gate 1)

*2026-12-27. **Approved for now** (Nathan, 2026-12-27: "Approve for now"). The readings proposed for phase 2 below are still proposals.*

## How it was read

- **All 235 pages** of Cologne 1644 (MDZ `bsb11271464`, canvases 15–249), the dedication (9–14) and the printer's address (7–8) were typed from
  the page images by twelve readers, about 20 pages each, before they looked at any OCR; then each page was checked against
  the OCR voted with the 1645 printing.
- **All 177 headings**, I to CLXXVII, are there in order with none skipped, repeated or misnumbered. The 1645 index
  (`data/index-1645.tsv`), read separately, has the same 177 titles; it differs in a few spellings and one word (LXX, below).
- About 62,000 words without the headings.
- **Second look:** twelve other readers compared every page with the image again, front matter included. In 235 pages they found **no misread word**: two
  corrections of word division (p. 40 *quî cum*, p. 116 *Nosti ne*) and the form of 26 drop capitals (*VEnetiis* → *Venetiis*). Claude compared pp. 57 and 190 with the image: no difference.
- **A test from the sense:** the two readers who judged the stories listed every place where the Latin seemed wrong. Claude looked at 25 of these lines on the
  1644 page: each is typed as 1644 prints it. They are misprints or the author's own, for phase 2 (`selection-judge-A.md` and `-B.md`, section 5).
- **1645 compared on the page throughout** (pp. 1–235, by eye): `data/variants-1645.tsv`. The dedication too, but for two pages missing from the 1645 scan.
- `python works/rossi/data/witnesses/vote_parts.py` made the voted lines (16 pages at a time, since the whole book in one alignment is slow).

## Misprints of 1644, and what 1645 prints

The printed text keeps 1644's misprints (`brief.md`). 1645 was looked at on the page for each. "Reading text" is a proposal for phase 2.

| Page (canvas) | 1644 | 1645 | Reading text |
|---|---|---|---|
| 11 (25) | adolescens quidam notus, interfectus, sceleris illius reus | the same | keep, or *interfector*: to weigh in phase 2 |
| 32 (46) | quieti se, tradidit | quieti se tradidit | no comma |
| 44 (58) | horrribili | horribili | horribili |
| 51 (65) | tecum adducis | the same | *abducis*? |
| 51 (65) | ab adolescentium peste repellere | the same | to weigh |
| 64 (78) | pœnas … quæ … adversetur | the same | *adversentur*? |
| 66 (80) | ejusdam ædem | ejusdem | ejusdem |
| 68 (82) | Soc. Sesu | Iesu | Iesu |
| 78 (92) | Dœmonis | Dæmonis | Dæmonis |
| 80 (94) | qnidam | quidam | quidam |
| 83 (97) | Turcarum (r blotted) | Turcarum | Turcarum |
| 88 (102) | LXX. **Ciborum** inutilium | index: **Librorum** | *Librorum*: the story is about a book |
| 94, 98, 112 (108, 112, 126) | sócietatem, magnópere, quóquo, ípsi, matrimónio | no accents | stray type, no accents |
| 97 (111) | scelerari | the same | *scelerati* |
| 102 (116) | reli-/ligioso | reli-/gioso | religioso |
| 108 (122) | iudigens | indigens | indigens |
| 125 (139) | demon | dæmon | dæmon |
| 130 (144) | periculossissimis | periculosissimis | periculosissimis |
| 139 (153) | abtorta gula | obtorta | obtorta |
| 147 (161) | porestate | potesta- | potestate |
| 147 (161) | iis turpes, qui se in aliquam sacrarum Deo Vir-/ginum | *qui* kept; *sacratum Dei vir-* | to weigh in phase 2 |
| 148 (162) | rélictum | relictum | relictum |
| 148 (162) | passum eum essent | the same | *passi* |
| 173 (187) | tuiistuc | tuis istuc | tuis istuc |
| 175 (189) | sepingenta | septingenta | septingenta |
| 176 (190) | quemadmonum | quemadmodum | quemadmodum |
| 191 (205) | sepe | sæpe | sæpe |
| 201 (215) | ne; re patefacta | ne, re patefacta | comma |
| 202 (216) | jndicum | judicum | judicum |
| 205 (219) | gravirer | graviter | graviter |
| 205 (219) | autrix | the same | *auctrix* (spelling rule) |
| 207 (221) | eumque cogeretur | cogerent | cogerent |
| 208 (222) | illa (last letter damaged) | illa | illa |
| 213 (227) | quarum filias | the same | *quorum* |
| 213 (227) | quœstus | quæstus | quæstus |
| 214 (228) | ovationem | orationem | orationem |
| 219 (233) | sorori defunctæ | the same | *sorores*? |
| 229 (243) | nullum … insignem … notam | the same | *nullam* |
| 234 (248) | emerint (after a singular) | the same | to weigh |

Also: p. 27 *à à carceris*, 1645 *à carceris*; p. 88 *totum* (of the woman), 1645 *totam*; p. 186 *Cæsat*, 1645 *Cæsar*; p. 26 *famam*, the same in 1645; p. 231 *ostentantem*, under a
blot in 1644, clear in 1645.
The dedication's date is printed *MDCLXIII* in both; 1643 must be meant.

## 1645: wording

It mends the plain misprints but leaves most of the harder places, and makes many slips of its own. About twenty differences touch the wording, all small. The chief ones:

| Page | 1644 | 1645 |
|---|---|---|
| 16 | ipsi suum | ipsum suum |
| 18 | piis illis operibus | piis operibus |
| 25 | scopo; quia | sclopo; quin (*scopo* looks like a misprint: *sclopus* is his word for a gun) |
| 26 | ab eo diligi | ab eo te diligi |
| 36 | sita est | est |
| 51 | Anno salutis MDCXX, circumforaneus | Circumforaneus (the date left out) |
| 58 | occuparetur | corriperetur (repeated from the line before) |
| 72 | animi se alieni | animi à sese alieni |
| 75 | tetigisse | accepisse |
| 182 | cuiquam | cuidam |
| 207 | cogeretur | cogerent |
| 215 | tum sancte | tam sancte |
| 234 | ab eo | ab eis |

Rossi's letters say he had still not seen the first printing on 23 October 1644, and the printer's note in 1645 is dated 1 December (`data/calibration/editions-check.md`). So 1645 is very probably
a printer's or editor's correction, not the author's. **Proposed:** 1644 stays the base; 1645 is used where 1644 is plainly misprinted.

## For Nathan

1. ~~Approve the printed text?~~ Approved for now and built into `text/orig/`, 2026-12-27 (`HUMAN.md` E4, E5).
2. ~~Which stories to print?~~ All 177 (Nathan, 2026-12-27: "Print all 177"; `HUMAN.md` E6).
