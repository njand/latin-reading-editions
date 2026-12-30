# Rossi (Erythraeus), *Exempla virtutum et vitiorum*: for Nathan

Gian Vittorio Rossi, "Ianus Nicius Erythraeus", *Exempla virtutum et vitiorum* (Cologne 1644): decisions for this work. The
series-wide ones are in the root `HUMAN.md`.

**Why this work (Nathan, 2026-12-27):** "Start the next transcription after Bidermann. We need to use up as much of the quota
as possible in the next 50 minutes, so use multiple subagents wherever it is productive." Nathan did not name the work: Claude
took the next in `docs/candidates.md` after Bidermann's *Acroamata* (place 5). The readers ran in parallel under the same order.
Every call below marked *Claude* is open to change.

## Calls made by Claude, for Nathan to review

| # | Date | Call | Why |
|---|---|---|---|
| E1 | 2026-12-27 | Base: Cologne, Kinckius, 1644 (MDZ `bsb11271464`), the first edition; the 1645 second edition as the only voter | The author was alive for both (he died in 1647). 1645 is a resetting line for line on the pages compared; collated in full (`data/variants-1645.tsv`); his letters make it very unlikely that he revised it (`data/calibration/editions-check.md`) |
| E2 | 2026-12-27 | **The whole book is read, not only the 36 pieces proposed** (`docs/survey-2026-12-27/L.md`) | That selection was made from openings and endings, about 85 of 177 pieces, and says each must be read whole. The readers grade every story as they read it (`data/witnesses/read/plots/`) |
| E3 | 2026-12-27 | One division, `Ex`, cited by the printed number (I–CLXXVII); the dedication `Ded`; the printer's address `Lect` read for the record | The numbers are the book's own. By `brief.md` a printer's address is left out of the reading text |
| E4 | 2026-12-27 | **Gate 1: the printed text approved for now** (Nathan: "Approve for now"; `data/review/Ex-transcription.md`) | Read, proofread and compared with 1645 on every page |
| E5 | 2026-12-27 | **The printed text built** (`text/orig/Ded.xml`, `Ex.xml`) (Nathan: "Build it"). Shared code: a `headed` division (`work.tsv`), where each printed number and title opens its section and is its heading | All 177 headings in the text, and every character of the read lines. Tests pass; the printed texts of Maffei, *Icaria*, Rougemont and Bidermann rebuilt before and after: identical. The closing *FINIS.* left out, as in Maffei; `Lect`, the printer's address, not built (E3) |
| E6 | 2026-12-27 | **The whole book is printed, all 177 pieces in the book's own order** (Nathan: "Print all 177", asked whether to accept the 31 pieces and CLXX of `data/review/selection.md`) | The two readers' lists stay on file, for a preface or a "where to begin" |
| E7 | 2026-12-28 | **Phase 2 begun** (Nathan: "Start editing"). One reader at a time, eleven runs (`data/decisions/editing.md`), each checked in full by Claude. *Remp., Reip., Respub.* are written out; every other abbreviation stays as printed until gate 2, where Nathan can have them written out too. Name lengths by the series' names rule (`data/names-quantities.tsv`), no source looked up | The first form of every open choice is settled from the syntax by a reader, then read again with all macrons shown |
| E8 | 2026-12-29 | **Gate 2: the dedication and all 177 stories settled, approved for now** (Nathan: "Accept all five"; `data/review/Ex-edition.md`): the notes; *vidētur esse* for the people Rossi leaves unnamed; the abbreviations as printed; the text; and four vowel marks in Bidermann and Rougemont | Every flag and section checked by Claude first |
| E9 | 2026-12-29 | **Phase 3 begun**: the PDF (242 pages) and EPUB built (`build/rossi/`), with a preface (`preface.txt`), an index of the 177 titles and credits. The title *Exempla virtūtum et vitiōrum* as on the title page | The preface says the 1644 "Cologne" imprint is really Joan Blaeu of Amsterdam (Rossi's letter to him, 23 Oct. 1644, read on the page); suggests where to begin (74, 84, 85, 129, 152; then 143, 145, 151, 174, 62, from `data/review/selection.md`); and says that some passages on women, Jews and heretics would not be approved today. Rossi's dates (1577–1647) rest on a search summary |
| E10 | 2026-12-29 | The printer's address `Lect` is no longer a division in `work.tsv` (its read lines stay on file) | By E3 it is not printed, and with it listed the build would call the edition unfinished |
| E11 | 2026-12-29 | Shared code (`pipeline/edition.py`, `pdf.py`): a long title breaks before its *et*; a heading whose first two lines are both over 48 characters is set smaller and higher | The PDF source of Maffei, *Icaria*, Rougemont and Bidermann came out identical; a test added |
| E12 | 2026-12-29 | **Trial release `rossi-v0.1`**, the whole work, with the preface as drafted (Nathan: "Commit and release") | |
| E13 | 2026-12-29 | **Prefix spellings on corrected counts** (Nathan: "Accept all"; `data/review/prefixes-2026-12-29.md`; root `HUMAN.md` decided 26): 48 words, among them *colloquium, adrogāns, alligō, adnexus*. Released as `rossi-v0.1.1` (Nathan: "Commit and release"). | |
| E14 | 2026-12-29 | **Familiar prefix spellings** (Nathan: "Accept all"; `data/review/familiar-prefixes-2026-12-29.md`; root `HUMAN.md` decided 27): 310 words and one in the preface. Released as `rossi-v0.1.2`. | |

## Open, for Nathan

- **The choice of work itself** (above).
- **WorldCat** (its site asks for its terms to be accepted, which is Nathan's to do).
