# The dedication and books 12–16: the reading texts and their notes, for approval (gate 2)

*Prepared 2026-12-25. Approved and applied the same day: the master copies are `works/maffei/text/Ded.xml` and `L12.xml` to `L16.xml`.* The last of the work: with these six, all sixteen books and the dedication are settled.

| Division | Sections | Words, about | Notes |
|---|---|---|---|
| Dedication | 3 | 230 | 4 |
| Book 12 | 101 | 13,200 | 23 |
| Book 13 | 88 | 10,000 | 7 |
| Book 14 | 78 | 10,100 | 15 |
| Book 15 | 80 | 9,300 | 18 |
| Book 16 | 104 | 11,300 | 36 |

| Step | Review file | Decided |
|---|---|---|
| The printed text (gate 1) | `Ded-transcription.md`, `L12-transcription.md` … `L16-transcription.md` | 2026-12-23 |
| Words and layout | `L12-L16-words.md`, `Ded-edition.md` | decided 51, 52 |
| Last read, and a second reader for endings | `L1-L16-last-read.md` | decided 55 |
| Third read | `L1-L16-third-read.md` | decided 57, 58 |
| Names, notes and places | `L12-L16-names-notes.md` | decided 59 |

Every homograph is decided. The drafts were generated afresh from the decisions on 2026-12-25 and came out identical. `check` and the tests pass.

**A trial PDF and EPUB of the whole work**: `build/preview/maffei-complete-draft.pdf` (509 pages) and `.epub`. They are built as if every item below were accepted.

## For your decision

### 1. Approve books 12–16 and the dedication, texts and notes (*approved for now*)

Every call can be reopened later by an Apply line.

**Decision:** accepted and applied 2026-12-25 (Nathan: "Settle and publish").

### 2. The headings of books 12–16, and three ordinals in settled books

- **Book 12's heading has the wrong word**: *Līber* ("free") for *Liber* ("book"). The other fifteen are right.
- **Ordinals apart.** Florence joins the headings of books 13–16 (*TERTIVSDECIMVS*), and the drafts follow it. The text already has *tertiō decimō, quārtō decimō, quīntō decimō, sextō decimō* apart (2.3, 3.5, 9.14, 12.55, 15.76), and so does the contents list. I recommend the headings apart too, in capitals like the contents list.
- **Three were missed in settled books**: 1.20, 6.40, 11.71. In the corpus *quīntum decimum* is found 15 times (Livy 4, Tacitus) and joined once (William of Tyre); *quārtum decimum* 35 times (Livy 2) and joined twice (Vulgate, Aurelius Victor); *quīnta decima* 19 times (Tacitus 4, Caesar) and joined 12 (Vulgate 7, Columella).

**Apply:** in the drafts, `<title>` and `<head>` of each (two places a file):

| File | From | To |
|---|---|---|
| L12 | Līber Duodecimus | Liber Duodecimus |
| L13 | Tertiusdecimus | Tertius Decimus |
| L14 | Quārtusdecimus | Quārtus Decimus |
| L15 | Quīntusdecimus | Quīntus Decimus |
| L16 | Sextusdecimus | Sextus Decimus |

In the settled text (each matches once):

| Section | From | To |
|---|---|---|
| 1.20 | quīntādecimā lūnā | quīntā decimā lūnā |
| 6.40 | quīntumdecimum diem | quīntum decimum diem |
| 11.71 | quārtumdecimum annum | quārtum decimum annum |

In F, append `L12.0#1	LIBER	Liber	liber 'book', not līber 'free'`. In O, append `quintumdecimum	quintum decimum`, `quartumdecimum	quartum decimum`, `quintadecima	quinta decima` (word, approved).

**Decision:** accepted and applied 2026-12-25 (Nathan: "Settle and publish").

### 3. What the finished book says about itself

The wording was made for a part of the work, and is wrong once all of it is there.

| Where | Now | Proposed |
|---|---|---|
| Contents list, the dedication | an English working label from `work.tsv` | *Dēdicātiō* |
| Title page, the line *Liber Prīmus – Liber …* | the books so far | left out once the work is whole |
| Title page, foot | *Ēditiō nōndum perfecta* | *Ēditiō adhūc corrigitur* ("still being corrected") |
| Last page | *Hæc ēditiō nōndum perfecta est: librī cēterī, cum ēditī erunt, addentur.* | *Hæc ēditiō adhūc corrigitur.* |

A work with books still to come keeps the old wording.

**Apply:** `work.tsv`, division `Ded`: name *Dēdicātiō*. `pipeline/edition.py`, `pdf.py`, `epub.py`: the wording chosen by whether every division is settled.

**Decision:** accepted and applied 2026-12-25 (Nathan: "Settle and publish").

## Left for later (not blocking the gate)

- **Your notes on the maps** (decision 64).
- **Open names**: *Ciembem*, *Frātris flūmen*, the king of Colombo in 1518 (7.30).
- **Names no source marks**, listed in each `L<n>-propose.md`.
- **epubcheck** has not been run (needs Java).
- **Your own reading in depth** of the whole text.

## On approval

The six drafts written to `text/` and removed from `text/draft/`; `data/status.tsv`, `CLAUDE.md` and `HUMAN.md` (decision 65) updated; then commit, push and publish `maffei-v0.16`, the whole work. I would keep `v1.0` for after your reading in depth.
