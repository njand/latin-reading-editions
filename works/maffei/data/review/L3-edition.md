# Book 3: the reading text and its notes, for approval (gate 2)

*Prepared 2026-12-23. Approved and applied the same day: the master copy is `works/maffei/text/L3.xml`.*

## What is ready

- **The reading text**, `text/draft/L3.xml`: the heading, 56 sections in 69 paragraphs, about 10,100 words, 12 footnotes. It passes `check`; every homograph is decided.
- **A trial PDF and EPUB of books 1–3** with the proofread's corrections already in: `build/preview/maffei-books-1-3-draft.pdf` and `.epub`, built from a copy.
- **The places file**, with book 3's 29 places.

| Step | Review file | Decided |
|---|---|---|
| The printed text (gate 1) | `L3-transcription.md` | 2026-12-22 |
| Words, names, layout | `L3-words.md`, `L3-names-quantities.md`, `L3-layout.md` | decided 36 |
| Notes and places | `L3-notes.md` | decided 37 |
| Proofread | `L3-proofread.md`, 7 items | "Accept as recommended" |

## For your decision

### Approve book 3's reading text and notes (*approved for now*)

The draft with the accepted items of `L3-proofread.md`. Every call can be reopened later by an Apply line.

**Decision:** 2026-12-23, Nathan: "Accept as recommended". Approved for now; written to `text/L3.xml`.

## Left for later (not blocking the gate)

- **238 words that no source marks**: mostly native and Portuguese names (`L3-propose.md`).
- **A map for book 3**: none drawn. Book 2's map is in draft (`build/preview/maffei-L2-map-draft.pdf`), not yet approved.
- **epubcheck** has not been run (needs Java).

## On approval

The accepted items applied, each match checked once; the draft written to `text/L3.xml` and removed from `text/draft/`; `data/status.tsv`, `CLAUDE.md` and `HUMAN.md`
updated; then commit, push and publish `maffei-v0.3` (books 1–3).
