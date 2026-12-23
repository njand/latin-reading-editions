# Book 2: the reading text and its notes, for approval (gate 2)

*Prepared 2026-12-23. Approved and applied the same day: the master copy is `works/maffei/text/L2.xml`.*

## What is ready

- **The reading text**, `text/draft/L2.xml`: the heading, 52 sections in 64 paragraphs, about 9,500 words, 17 footnotes. It
  passes `check`, and every homograph is decided in its own sentence.
- **A trial PDF and EPUB of books 1 and 2** with all the proofread's corrections already in, for reading:
  `build/preview/maffei-books-1-2-draft.pdf` (book 2 begins on PDF page 51) and `.epub`. They were built from a copy; nothing in the
  project was changed. The page-break fix made after v0.1 is in them.
- **The places file**, `data/places.tsv`, with book 2's places.

## How it was made

| Step | Review file | Decided |
|---|---|---|
| The printed text (gate 1) | `L2-transcription.md` | 2026-12-22 |
| Words: spelling, macrons, homographs, misprints | `L2-words.md` | "Accept both" |
| Layout and punctuation | `L2-layout.md` | "Accept both" |
| Names | `L2-names-quantities.md` | "Accept as recommended" |
| Notes and places | `L2-notes.md` | decided 34 |
| Proofread | `L2-proofread.md`, 13 items | "Accept as recommended" |

## For your decision

### 1. Approve book 2's reading text and notes (*approved for now*)

The draft with the accepted items of `L2-proofread.md`. Every call can be reopened later by an Apply line.

**Decision:** 2026-12-23, Nathan: "Accept as recommended". Approved for now; written to `text/L2.xml`.

### 2. The header of book 1's master copy

`text/L1.xml` still says *Not yet published*, which has been wrong since v0.1. Book 2 would get the new line too.

**Apply:** in `text/L1.xml`, replace `<p>Not yet published.</p>` with
`<p>Trial releases: https://github.com/njand/latin-reading-editions. CC BY-SA 4.0.</p>`; the same in `text/L2.xml` when it is written.

**Decision:** 2026-12-23, Nathan: "Accept as recommended". Applied to both files.

## Left for later (not blocking the gate)

- **211 words that no source marks** (85 forms, `L2-propose.md`): mostly native names and Neo-Latin words, stems unmarked.
- **A map for book 2**: none drawn. v0.2 can go out without one.
- **epubcheck** has not been run on any release (it needs Java, which is not installed here).

## On approval

1. The accepted proofread items applied, each match checked once; `propose --force`, `check`, the tests.
2. The draft written to `text/L2.xml` (title *reading text, draft* → *reading text*) and removed from `text/draft/`.
3. `data/status.tsv`, `CLAUDE.md` and `works/maffei/HUMAN.md` updated.
4. Commit, push and publish `maffei-v0.2` (books 1 and 2), as agreed for each settled book.
