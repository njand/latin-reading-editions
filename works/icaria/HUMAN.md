# Bissel, *Icaria*: for Nathan

Johannes Bissel SJ, *Icaria* (Ingolstadt 1637): decisions for this work. The series-wide ones are in the root `HUMAN.md`. The next work after Maffei
(root `HUMAN.md` decided 20).

## Now

- **The survey is done** (2026-12-24, prompt B): `editions.md`, `data/calibration/scans.md`, and the author's key to the names, `data/velum-icariae.md`. In short:
  - **Size:** about 32,000 words in 184 numbered sections (the survey counted 182; corrected from the pages 2026-12-25), a fifth of Maffei.
  - **Scans:** both known printings, 1637 and 1667, are at MDZ with usable OCR.
  - **Modern edition:** none found.
- **I1–I6, I8 and I9 are decided** (decided 1–8). The vote is fixed, run on all three divisions and scored on five pages read as gold (2026-12-25, prompt D: `data/calibration/vote-Ic.md`). `leaves.tsv` is written: `Ic` is canvases 33–375 in 1637
  (page + 32), 31–373 in 1667 (page + 30), and eight stretches of archive.org's copy, which repeats some pages. 1667 votes alone, its readings doubts only (decided 8). **Phase 1's page reading is done** (2026-12-25): all 363 pages. **Gate 1 passed the same day** (decided 9): the printed text is approved, `text/orig/`. The index is read and section headings are allowed (decided 10). **Phase 2:** the dedication and *Lectori* are settled (decided 11); the main text is settled (decided 12). **Phase 3:** the PDF and EPUB are built, provisionally accepted (decided 13).
- **Still unchecked:** WorldCat (its site asks for its terms to be accepted first, which is Nathan's to do) and Wiegand's 1997 study.

## Decisions waiting

None. I1–I9 are settled (decided 1–8, 10), gates 1 and 2 passed (decided 9, 11, 12), the book provisionally accepted (decided 13), and I1–I5 are kept below with their reasons.

- **For phase 2 and 3, from the headings** (nothing to decide yet):
  - Done 2026-12-25: `propose` puts each title from `data/index-icariae.tsv` into its section as a `head` (`titles` in `work.tsv`; its id in the decision files is the section's with a t, `Ic.5t`), leaves out the printed section number, and sets verse from the layout row (`⟦ … / … // … ⟧`); the EPUB and PDF set verse. Maffei's EPUB pages and PDF source are unchanged.
  - The index's own slips: number 61 printed *1.*; page 123 for 223 (114) and 230 for 330 (175); four entries one page off (66, 115, 161, 162). They touch the page numbers, not the titles. *incomparabilîs* (34) has a circumflex on a genitive.
  - Done 2026-12-26: the section number stands alone (*82*), and the colophon names the 1637 edition and its libraries.

- **I1. Base edition and voters** (before the fetch). **Recommendation: Ingolstadt 1637 as base; voters 1667 and the archive.org copy of 1637.**
  *Why:* 1637 is the first edition, and 1667's own preface says it was reprinted in the author's absence, with errors to be corrected from 1637. 1667 also drops circumflexes that show vowel
  length. *To know:* the vote is thin, with one other printing and a second copy of the base; every line is read on the page anyway. 1667's list of corrections is used as evidence,
  each one weighed.
- **I2. Scope.** **Recommendation: the dedication, *Lectori*, the 184 sections, the map, and the *Velum*.** The index's titles become the sections' headings: they are witty
  and tell the story (*Lycaspis, rusticani Juvenis, miserabilis, & verus interitus, ad molam*: OCR, corrected). `brief.md` leaves out printers' indexes, so this counts it as the author's, which is likely but not proved.
- **I3. Citation.** **Recommendation: the printed numbers, *Icaria* 82**, with the page of 1637 beside them. The series cites *division.section* (root decided 6), and this work has no divisions:
  I would make it one division (`Ic`, ids `icaria:Ic.82`) and print only the section number. *Alternative:* cut it into five or six parts of our own, which nobody else would cite.
- **I4. The names** (before phase 2). **Recommendation: a Latin note at each name's first mention from the *Velum*, and the whole key printed at the end.** The key was issued separately, so a first reader met
  the names veiled; the notes could instead be left to the key, to keep the game.
- **I5. Hostile passages** (before the front matter). Bissel mocks and attacks Protestants throughout, writes of Jews with contempt (82–85, the synagogue; "Hebræorum odium", 81), and tells the
  Mehmed and Irene story as an anti-Turkish tale (94–118). **Recommendation: keep the text whole, as the series keeps every author's words, and say so plainly in the front matter.**

## Decided

| # | Date | Decision |
|---|---|---|
| 1 | 2026-12-24 | **I1: base Ingolstadt 1637; voters 1667 and the archive.org copy of 1637** (Nathan: "Yes, accept all", for 1–5). 1667's list of corrections is evidence, each one weighed. |
| 2 | 2026-12-24 | **I2: scope: the dedication, *Lectori*, the 184 sections (first counted as 182), the map and the *Velum***; the index's titles become the sections' headings. |
| 3 | 2026-12-24 | **I3: cited by the printed section numbers, *Icaria* 82**, with the page of 1637; one division, `Ic` (ids `icaria:Ic.82`). |
| 4 | 2026-12-24 | **I4: a Latin note at each name's first mention, from the *Velum*, and the whole key at the end.** |
| 5 | 2026-12-24 | **I5: the text kept whole**, its hostile passages named plainly in the front matter (this second half withdrawn: decided 15). |
| 6 | 2026-12-24 | **I6: either library serves as base or voter** (Nathan: "Yes, change it"). `pipeline/lines.py` (`read_pages`), and a repeating `head` field in `work.tsv` for a work's own running heads (`pipeline/works.py`), without which Maffei's are used. Four tests added, 94 pass; the vote rerun on all 17 of Maffei's divisions gave files identical to those before, and `check maffei` passes. |
| 7 | 2026-12-25 | **I8: the vote's three fixes** (Nathan: "I approve I8 as recommended"). (a) archive.org's `djvu.xml` serves where an item has no hOCR (`pipeline/djvu.py`); (b) a voter named `facing` in `work.tsv` votes only inside its text block: named scan by scan, because applied to all it changed Maffei; (c) a work's only voter raises doubts and never replaces a word. 101 tests pass; Maffei's 17 divisions vote identically and `check maffei` passes. |
| 8 | 2026-12-25 | **I9: 1667 votes alone, its readings doubts only; archive.org's copy of 1637 is the reader's second image** (Nathan: "Yes, 1667 alone"). Amends decided 1. On the five gold pages 421 words right of 440, against 412 with both voters and 387 raw (`data/calibration/vote-Ic.md`). The voter's line taken out of `work.tsv`, the three divisions rerun. |
| 9 | 2026-12-25 | **Gate 1: the printed text approved for now**, all three divisions (Nathan: "Accept all four"): *illico*, *Iámque*, *quàm* where the copies differ; *Mimo-Venetias* p. 256; one section for each printed paragraph in the dedication (10) and *Lectori* (13, the key to seven names as one). `data/review/Ic-transcription.md`. |
| 10 | 2026-12-25 | **I7: a section of the reading text may begin with one `head`**, the author's title from the printed index (Nathan: "Yes, allow headings"). `docs/tei.md` rule 7; the check, EPUB and PDF handle it (`pipeline/tei.py`, `edition.py`, `epub.py`, `pdf.py`); a website will need it too. Maffei's EPUB and the PDF's source are byte for byte as before. The index (canvases 376–392) read once on the page: `data/witnesses/read/Index/`, all 184 titles in `data/index-icariae.tsv`. |
| 11 | 2026-12-25 | **Gate 2 for the dedication and *Lectori*: both settled for now** (Nathan: "Accept all six"), `data/review/Ded-Lect-edition.md`. Of these, for the whole work: capitals for emphasis are lowered; *cui*, *huic*, *Hannibal*, *satyra*, *jūris prūdentia* and *jūre cōnsultus* as two words, *Kalend.*; a name from the key gets a note in the form *Vēlum: Servius.* |
| 12 | 2026-12-26 | **Gate 2 for the main text (`Ic`): settled for now** (Nathan: "Accept all six"), `data/review/Ic-edition.md`. The dash after *Deûm* (172) restored in the printed text; clear misprints corrected in the reading text; Versius's and Ilibessus's long stories (94–117, 138–175) without outer quotation marks; *druida*, *muphtī*, *synandrōn*, *essæarchus* small; 89 notes. **The whole of *Icaria* is now settled**, and phase 3 is next. |
| 13 | 2026-12-26 | **Phase 3: the book accepted provisionally** (Nathan: "Accept provisionally for now"): the editor's Latin preface (`preface.txt`); the 1637 map before section 1, the author's index and the key at the end (`data/velum.tsv`); three slips in the notes corrected (135, 154, 160; `data/review/key-2026-12-26.md`). He may still change any of them. |
| 14 | 2026-12-26 | **A note on 67, *quis condera vōbīs*** (Nathan: "Accept the note"): Romans 8:31 garbled on purpose, as 1667's list of corrections shows. 90 notes now, those after it renumbered. 1667 compared with 1637 throughout and its list weighed: no other change (`data/review/collation-1667.md`). |
| 15 | 2026-12-26 | **No paragraph on the hostile passages in the preface** (Nathan disliked its seeming to apologize for transcribing the text accurately). Its last paragraph is cut; the preface says only that the author's words are kept. Withdraws the second half of decided 5. |
| 16 | 2026-12-26 | **Trial release `icaria-v0.1`, the whole work** (Nathan: "Publish the first trial release"). In the preface, *eōdem annō*, which could be read as 1667, became *annō 1637* for the key. |
| 17 | 2026-12-26 | **A roomier PDF page, layout B** (Nathan: "Use B", then "Commit and publish"): lines 10% further apart, side margins 19/23 mm and bottom 16 mm, more space around the titles; `spacing roomy` in `work.tsv`, so other works are unchanged. Released as `icaria-v0.1.1`. |
| 18 | 2026-12-26 | **The notes from the key say *Clāvis:*, not *Vēlum:*** (Nathan: "It isn't self-explanatory, at least not to me"; "Accept all three"; `data/review/notes-2026-12-26.md`). All 64; the first, on *Lectori* 3, and the preface say what the key is; its title at the end stays the author's. *Barclaii* in two notes became *Barclajī*. Also corrected: in the PDF of v0.1.1, 15 of the 110 notes stood on the page after their number (10 in v0.1), carried over by LaTeX's margin notes; the section numbers are now set without them (`pipeline/pdf.py`, `\Sectio`). Released as `icaria-v0.1.2`. |
| 19 | 2026-12-27 | ***narr-* with a short *a*** in 47 places (Nathan: "Yes, always use narr-."; `data/review/narr-2026-12-27.md`). Released as `icaria-v0.1.3` (Nathan: "Commit this and publish the new releases"). |
| 20 | 2026-12-27 | **The shared vowel rules, the colon before speech and the metre** (Nathan: "Apply all"; `data/review/vowels-speech-2026-12-27.md`, `-b.md`; root `HUMAN.md` decided 22, 23): eight vowel marks, one colon, and eleven places where Bissel's verse, or a name it settles, decides the length (*Būnadius, Islebidēs, Lōthis, nōris*). Released as `icaria-v0.1.4` (Nathan: "Commit only your own changes and publish the new releases"). |
| 21 | 2026-12-29 | **Prefix spellings on corrected counts** (Nathan: "Accept all"; `data/review/prefixes-2026-12-29.md`; root `HUMAN.md` decided 26): 21 words, among them *colloquium* (the title of 56 too), *collīdō, illaqueō*. Released as `icaria-v0.1.5` (Nathan: "Commit and release"). |
| 22 | 2026-12-29 | **Familiar prefix spellings** (Nathan: "Accept all"; `data/review/familiar-prefixes-2026-12-29.md`; root `HUMAN.md` decided 27): 150 words, *collocō, afferō, illūstris* and the like. Released as `icaria-v0.1.6`. |
