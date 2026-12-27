# Plan: from scans to a finished edition, work by work

*Written 2026-12-19 (prompt A) from the Castellio Bible's PLAN.md §4 (its decision 85: three phases, each page read
once) and `docs/busbecq-proposal.md`. Since 2026-12-20 the first work is Maffei's *Historiae Indicae*, Busbecq
paused (`HUMAN.md` decided 4). Nothing is built yet: the commands below are the ones the port (prompt C) is
to provide, named as the Castellio pipeline names them.*

## 1. Terms

| Series | Castellio | Maffei (first) | Busbecq (paused) |
|---|---|---|---|
| **work** | the Bible | `maffei` | `busbecq` |
| **division**: the unit a phase takes | a book (or a run of chapters) | a book: `L1`–`L16`, and the front matter (`works/maffei/HUMAN.md` M2) | a letter: `Ep1`–`Ep4` |
| **section**: the unit cited and numbered | a verse | a numbered paragraph: `L1.23` (`HUMAN.md` S2) | `Ep1.23` |
| **base edition** | 1573 (NT), 1738 (OT) | open (M1) | open (`works/busbecq/HUMAN.md` B1) |
| **voters**: the other printings read by the vote | 1750, Wikisource, 1726 | open (M1) | open (B1) |

A division too long for one sitting is taken in runs of leaves, as Castellio took a long book in runs of chapters;
its gate summary still covers the whole division.

## 2. The phases

| Phase | What it makes | Gate |
|---|---|---|
| **1. Transcribe** | The base edition's text as printed, every line read on the page, with its paragraphs, section starts, marginalia, footnotes, non-Latin words and leaves | **The printed text approved** → `works/<work>/text/orig/` |
| **2. Edit and annotate** | The reading text from the approved printed text (spelling, macrons, layout, punctuation, names) and the notes, together | **The division settled**, its notes applied in the same step → `works/<work>/text/` |
| **3. Build and check** | Every published format, and the checks | none (automatic) |

Each phase ends in one summary for Nathan. Where a phase needs judgment, Claude's readers make the calls with their
evidence and the summary lists them; under "approved for now" (`CLAUDE.md`) Claude checks every flag before asking.

### Phase 1: Transcribe (the page read once)

**Fetch** (automatic): the base edition's and the voters' scans, hOCR or OCR text and page images, from the volume
ids in `works/<work>/work.tsv`; cached under `sources/` (`python -m pipeline fetch <work>`).

**Find the leaves.** `python -m pipeline lines <work> --heads` lists each leaf's running head and headings, to find a
division's leaves.

**The voted lines.** `python -m pipeline lines <work> <div> --leaves A-B` turns the base edition's hOCR into one row
per printed line (`leaf column line text`) in `works/<work>/data/witnesses/read/<div>.voted.tsv`: running heads,
catchwords and signatures taken off; marginalia kept as rows of their own; each word repaired (long s read as f, rn
for m …), and where no repair is a known word, the voters' word at the same place (aligned word by word, in the
order `work.tsv` lists them).
- **The base edition is never outvoted.** The voters supply a word only where the base's OCR has none that reads.
- **Doubts** (`<div>.doubts.tsv`): where two or more voters agree on a word and the vote has another, for the readers
  to look at first.
- `lines --sheets` draws the reading sheets (each line's crop under its voted text, doubtful words enlarged).

**The reading.** Every line is read on the page image, by several readers taking leaf ranges one after another. The
read file, `<div>.tsv`, holds the words exactly as the base edition prints them (`brief.md`, The printed text), and
`.corrections.tsv` every row the reading changed. In the same pass the readers record:
- **paragraphs**: the indented lines (the hOCR's indents checked; a missed or false indent as a row in
  `data/decisions/<work>.orig.tsv`);
- **section starts**: where the work's sections begin (`HUMAN.md` S2; the base edition's paragraphs, unless the work
  decides otherwise);
- **marginalia and footnotes**, with the word or line they stand beside;
- **non-Latin words** (Greek letters, Turkish, Gothic, any other) exactly as printed, accents and breathings
  included, marked as such;
- **wording doubts**: where the base and a voter differ in more than spelling, or the base looks misprinted against
  the sense, both readings listed (the printed text keeps the base; the reading text's choice is phase 2's).
- **Omission check**: each section against the voters for a clause one of them has and the reading lost.
- **The translation check** (Nathan, 2026-12-20): where a work has an English translation (Busbecq: Forster and
  Daniell 1881, on Project Gutenberg; Maffei has none, `works/maffei/HUMAN.md` M6), each section's read Latin is set beside it, and every place where the Latin
  as read does not say what the translation says (a word, a number, a name, a negative, a missing clause) is listed
  for a closer look on the page. The translation is evidence of a possible misreading, never of the reading: what
  the page prints decides, and a translator's free rendering or different base text is noted and dropped. The
  translation's own base edition is recorded in `editions.md`, since a difference may be a difference between
  printings.
- **Long s and f**: every word read with an f that would also be a word with s (and the reverse) checked on the page
  before the gate. In Castellio this misreading was found again and again after approval (decisions 111, 115, 118,
  126, 154, 157, 158, 160); here it is part of the reading.

**The printed text.** `python -m pipeline orig <work> <div> --read-lines` builds `works/<work>/text/orig/draft/` from
the read lines, each section's leaf recorded for the link to its page image.

**The draft.** `python -m pipeline draft <work> <div> --from-ocr` builds the reading text's starting draft
(`works/<work>/text/draft/`) from the same read lines. There is no versification step: sections are the base
edition's own (S2).

**Gate 1.** One summary for Nathan, `works/<work>/data/review/<div>-transcription.md`: how the lines were read
(leaves, readers, corrections), the wording doubts, the marginalia, footnotes and non-Latin words found, the section
starts. On approval the printed text moves to `works/<work>/text/orig/`, never rewritten by code after that. If phase
2 finds a misreading, it is a proposal against `text/orig/`, the read lines corrected with it and the draft rebuilt:
the two texts never drift apart.

### Phase 2: Edit and annotate

The draft from the read lines is the reading text's starting point. `python -m pipeline propose <work> <div>` makes
one review item per section (or per run of sections) in `works/<work>/data/review/<div>-NN.md`, and a preview:

- **Spelling to Gaffiot 2016**: the approved rows of `rules/orthography.tsv`, then the work's own rows in
  `works/<work>/data/rules/`, then Gaffiot's headwords for the words no rule covers; each new respelling a proposal.
  A rule that should differ for this work is proposed in the work's rules, never by changing the shared one.
- **Macrons**: Gaffiot for stems and hidden quantities, Wiktionary and Macronizer for endings; homographs decided in
  context into `data/decisions/<work>.forms.tsv`, with the length-only homographs given their own pass; words no
  dictionary marks listed for review once.
- **Layout and punctuation** in the same pass (`brief.md`, Layout and punctuation): paragraphs, quotation marks,
  quoted verse and quotations, a letter's heading and closing, and the punctuation to modern critical practice; calls
  in `data/decisions/<work>.layout.tsv`. In Castellio the punctuation rules came after the text was settled, and
  every book was audited a second time for them (decisions 91, 99–159); here they are applied the first time.
- **Names**: each person and place brought to the work's one form, or decided once, into the work's names list
  (`<div>-names.md`).

**The notes, in parallel.** They depend only on the words, so they run beside the edit. What a work's notes are for
is decided in its `HUMAN.md` (Maffei M5, Busbecq B5); the candidates include the phase 1 marginalia and footnotes. Proposals go
into `<div>-notes.md` with Apply lines against the preview. Every identification cites the source actually read.

**Proofread**: independent readers who never saw the drafting reasoning read the preview against the printed text
(and a translation, where the work has one, for the sense) for omissions, sense errors, odd macrons and quotation
mismatches; their finds become items. Then, once the notes are in, a last read for sense, and **a second reader for endings
only** (ablative *-ā* or *-īs* against its short twin, *-ūs*, *-ēre*, the homograph pairs), before gate 2.

**Series-wide slips** found on the way (a settled division or work with a form the new one decides otherwise, a
shared rule that over-applies) go into a running `works/<work>/data/review/series-fixes-<date>.md` for that work and,
where a shared rule changes, a proposal for each settled work it touches.

**Gate 2.** One summary for Nathan, `works/<work>/data/review/<div>-edition.md`: the points for him (names, words
that may be the author's or printer's slips, rules proposed, layout calls), the notes proposed and those left out,
the proofreaders' finds. On approval: the items and the accepted notes applied, the division moved into
`works/<work>/text/`, the ledger to `settled`, the drafts removed.

### Phase 3: Build and check (automatic)

- `python -m pipeline build <work>` generates every output from `works/<work>/text/` and `text/orig/` into `build/`:
  one site with a page per work (`HUMAN.md` S5), an EPUB and a PDF per work, plain text; each section linked to its
  page in the base edition.
- **Checks**: the master is valid against the agreed TEI subset (`HUMAN.md` decided 5) and every section is in order; macron check over the whole
  text; unknown words; balanced quotation marks per section; epubcheck; the PDF without overfull lines or missing
  glyphs (Greek letters included); no settled text changed except through an approved decision, in this work or any
  other; the tests (`python -m unittest discover -s pipeline/tests -t .`).
- A release is tagged per work (`maffei-v1.0`). Until every division is settled, a trial release goes out as each one
  is (Nathan, 2026-12-23): `maffei-v0.1` holds book 1, `v0.2` books 1–2, and so on, `v1.0` the whole work. Steps, after
  the settled text is committed and pushed: `python -m pipeline build maffei --version v0.N`, a look at the pages, then
  `gh release create maffei-v0.N build/maffei/maffei.epub build/maffei/maffei.pdf`. The files keep the same names, so
  `releases/latest/download/maffei.epub` always gives the newest.
- The design is a prose history's, not the Castellio Bible's (Nathan, 2026-12-23): one column, running paragraphs, and the
  section numbers in the margin (`pipeline/epub.py`, `pipeline/pdf.py`).

### The ledger

`works/<work>/data/status.tsv`, one row per division, with Castellio's stages: phase 1 takes a division from
`pending` to `corrected` (fetched, voted, read, sectioned), phase 2 from `normalized` through `in-review` to `settled`.

## 3. Order of work

The prompts of `docs/busbecq-proposal.md` §5, each ending where Nathan looks and decides:

| Prompt | Work | Waits on |
|---|---|---|
| A | These documents | done 2026-12-19 |
| B | Survey Busbecq's printings and scans (`works/busbecq/editions.md`, `data/calibration/scans.md`) | done 2026-12-20; Busbecq then paused (decided 4) |
| B′ | Survey Maffei's printings and scans (`works/maffei/editions.md`, `data/calibration/scans.md`) | done 2026-12-20 |
| C1 | **Done 2026-12-20.** Port the phase 1 pipeline: the work config (`work.tsv`), paths, downloads, `latin`, `fetch` (archive.org, MDZ), `lines` (voted lines, doubts, sheets), the printed text written as TEI (`docs/tei.md`), `review check/apply`, and their tests | `HUMAN.md` decided 5–7; Maffei decided 1–3 |
| C2 | Port phase 2 and the builders, rewritten to read and write TEI: spelling rules, macrons, layout, the site, EPUB, PDF, plain text, the audit (before F and G) | C1; what book 1's reading teaches |
| D | **Done 2026-12-20.** Fetch and vote Maffei book 1: the voted lines score 91% of words right on two pages read on the image (`works/maffei/data/calibration/vote-L1.md`; `score`) | M1, M2 |
| E | Read book 1 (phase 1) | M4 (how non-Latin words are recorded) |
| F | Edit and annotate book 1 (phase 2) | S3 (`brief.md` approved), M5, M7 |
| G | Build book 1 and take stock (retrospective here, in a new §4) | S4, S5, M3 |
| H | Books 2–16 | the retrospective |
| I | The second work (from `docs/candidates.md`: Bissel's *Icaria* next, then Rougemont's *Historia Tartaro-Sinica nova*, `HUMAN.md` decided 21; Busbecq when resumed) | Maffei's pilot sound |

## 4. Risks

From proposal §6, unchanged: scan quality (measured in prompt B before anything is built); later printers'
"corrections" (phase 1 records where the voters differ in more than spelling); Gaffiot's coverage of
sixteenth-century words (more words decided by Claude and listed for review); shared code altering a settled work
(the guard in `CLAUDE.md`); size (the survey counts pages and words before any schedule).
