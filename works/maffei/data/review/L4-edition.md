# Book 4: the reading text and its notes, for approval (gate 2)

*Prepared 2026-12-24. Approved and applied the same day: the master copy is `works/maffei/text/L4.xml`.* The whole draft, `text/draft/L4.xml`, was read through once more with its notes in place. Tried on a copy: only the words below change, `check` and the tests pass.

## What is ready

- **The reading text**: the heading, 63 sections, about 10,150 words, 15 footnotes. Every homograph is decided.
- **A trial PDF and EPUB of books 1–4** with the corrections below: `build/preview/maffei-books-1-4-draft.pdf` and `.epub`. All of book 4's pages were looked at for layout.

| Step | Review file | Decided |
|---|---|---|
| The printed text (gate 1) | `L4-transcription.md` | 2026-12-22 |
| Words and layout | `L4-L11-questions.md` | decided 42–47 |
| Proofread | `L4-L11-proofread.md` | decided 49 |
| Names, notes and places | `L4-L11-names-notes.md` | decided 50 |

## For your decision

### 1. Two words in one note (4.63)

No change was needed in the text itself. The note on *Cæruleōs* has *Canōnicī … Evangelistæ*. Gaffiot has a short *o* in *canonicus*, and our spelling is *Euangel-*.

**Apply:** in `data/decisions/maffei.notes.tsv`: `Canōnicī sæculārēs Sānctī Jōannis Evangelistæ` → `Canonicī sæculārēs Sānctī Jōannis Euangelistæ`.

**Decision:** 2026-12-24, Nathan: "Settle and publish". Applied.

### 2. The month of May: *Majās, Majī*, like *Majō* (books 1, 12, 13, 15)

Book 4 has *Majō* (4.53), as settled book 2 does, but the rule for *j* missed two forms, so other books have *Maiās* and *Maiī*. By decision 17 (*Maffejus, Maffejī*: an *i* between vowels is a *j*) all should have *j*. (Gaffiot prints the month *Maius*, but *Majō* already departs from that; the other way would be *Maiō* in books 2, 4, 12 and 14.)
**Two words of settled book 1 change.**

**Apply:** in `text/L1.xml`: `V. nōnās Maiās` → `V. nōnās Majās` (1.27); `circā Maiī exitum` → `circā Majī exitum` (1.64). In `pipeline/macrons.py`, `maias` → `majas` and `maii` → `maji`, with a test. That changes the drafts at 12.28, 13.13 and 15.62.

**Decision:** 2026-12-24, Nathan: "Settle and publish". Applied.

### 3. Approve book 4's reading text and notes (*approved for now*)

The draft with item 1. Every call can be reopened later by an Apply line.

**Decision:** 2026-12-24, Nathan: "Settle and publish". Applied.

## Looked at, no change

- ***Sē sē* beside *sēsē*** (12 and 18 times): both kept as printed, as in `L2-proofread.md`.
- **4.1 *Gujarat rēx 1459–1511***: checked again; the English Wikipedia article gives the reign as June 1459 to November 1511.
- **4.39 *peristrōmatīs*, *tapētibus*** and the like: the forms `macron-check` questions were each looked at; they follow Gaffiot or an earlier decision.

## Left for later (not blocking the gate)

- **Map A, western India**, which stands at book 4 (decided 53), is not drawn. Book 4 can be released without it.
- **About 100 forms that no source marks**, mostly names (`L4-propose.md`).
- **epubcheck** has not been run (needs Java).

## On approval

The items applied, each match checked once; the draft written to `text/L4.xml` and removed from `text/draft/`; `data/status.tsv`, `CLAUDE.md` and `HUMAN.md` updated; then commit, push and publish `maffei-v0.4` (books 1–4), with the corrections to books 1–3 decided since `v0.3.1` (42, 45, 46, 49–51).
