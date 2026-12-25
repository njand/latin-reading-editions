# Latin reading editions

A series of reader's editions of Latin texts that exist today only as page scans, made the way
`../biblia-castellionis` made the Castellio Bible: each work's printed text read once on the page and kept exactly
as printed, and a reading text in Gaffiot 2016 spelling with full macrons, modern paragraphs and quotation marks,
light notes, and a website, EPUB and PDF built from one master copy.

- `PLAN.md`: the method, the three phases in terms of work / division / section.
- `brief.md`: the series-wide editorial rules (draft until Nathan approves it, `HUMAN.md` S3).
- `HUMAN.md`: the series-wide decisions, open and taken. Each work's own are in `works/<work>/HUMAN.md`.
- `docs/busbecq-proposal.md`: why the series is set up this way, and the prompts A–I, in order.
  `docs/candidates.md`: the works considered and how they rank.

## The works

| Work | Folder | Base edition | Where it stands |
|---|---|---|---|
| Giovanni Pietro Maffei SJ, *Historiarum Indicarum libri XVI* (Florence 1588) | `works/maffei/` | Florence 1588 (`works/maffei/HUMAN.md` decided 1; the collation against Cologne 1589 found no wording changes, `data/calibration/collation-1588-1589.md`) | **The first work** (root `HUMAN.md` decided 4). Survey done 2026-12-20 (prompt B: about 166,000 words; `editions.md`, `data/calibration/scans.md`). Books 1–11 settled 2026-12-22/24 (gate 2, `text/L1.xml` to `text/L11.xml`; ledger `data/status.tsv`). The whole printed text (16 books and the dedication) approved 2026-12-22/23 (gate 1, `text/orig/`). Trial releases `maffei-v0.1` (book 1), `maffei-v0.2` (books 1–2) and `maffei-v0.3` (books 1–3; corrected as `v0.3.1`) published 2026-12-23, `maffei-v0.4` (books 1–4) and `maffei-v0.11` (books 1–11) 2026-12-24. Books 12–16 and the dedication in draft (`text/draft/`): words and layout decided (2026-12-24, decisions 51, 52, 55); the dedication's notes too, and names, notes and places for books 12–16 (decision 59, `data/review/L12-L16-names-notes.md`). The third read applied to all sixteen books after `maffei-v0.11` (decisions 57, 58; `data/review/L1-L16-third-read.md`). All eight maps (books 1–3, and five regional ones, A–E) accepted for now and in the PDF and EPUB (decision 64; Nathan will send notes on them later). `maffei-v0.11.1` (2026-12-25) has the maps and the corrections to books 1–11. Next: gate 2 for books 12–16 and the dedication. |
| Ogier Ghislain de Busbecq, *Legationis Turcicae epistolae quattuor* (letter I 1581, I–II 1582, complete 1589) | `works/busbecq/` | proposed: Paris 1589, read from MDZ's Paris 1595 if it proves the same sheets (`works/busbecq/HUMAN.md` B1) | **Paused** 2026-12-20 (decided 4: it has an English translation). Survey done (`editions.md`, `data/calibration/scans.md`); nothing fetched for the pipeline. |

The ranking of further works is `docs/candidates.md` (Bidermann's *Utopia* second). Add a row here when a work gets
its folder, and keep the last column current as its divisions move through the phases.

**A division goes through three phases** (PLAN.md), each ending in one summary for Nathan:
1. **Transcribe**: the base edition's lines voted from its OCR and the work's other printings, then every line read
   on the page once, with paragraphs, marginalia, footnotes and any non-Latin words. Gate: the printed text approved
   (`<div>-transcription.md`) → `works/<work>/text/orig/`.
2. **Edit and annotate**: the reading text proposed (spelling, macrons, layout, punctuation, names) and the notes
   drafted side by side, then a proofread. Gate: the division settled with its notes (`<div>-edition.md`) →
   `works/<work>/text/`.
3. **Build and check**.

## Rules

- **One master copy per work** (`works/<work>/text/`; TEI, one file per division: `HUMAN.md` decided 5). Every published format (website,
  EPUB, PDF, plain text) is generated from it; nothing generated is edited by hand.
- **Settled text is never rewritten by code.** A settled division (in `works/<work>/text/`) or an approved printed
  text (in `works/<work>/text/orig/`) may be checked and changes proposed, never written to, except to apply
  proposals Nathan has accepted, exactly as their `Apply` lines say (each checked to match once). Otherwise Nathan
  edits the master by hand.
- **Shared code and shared rules guard every settled work.** A change to `pipeline/` or `rules/` is checked against
  every settled work (the tests, and the checks of phase 3 run on each) before it is accepted, and anything it would
  change in a settled text is proposed with Apply lines, as above.
- **Propose, don't silently change.** Every judgment (a reading, a spelling, a macron, a quotation boundary, a
  paragraph) goes into a reviewable file with its evidence. Only rules Nathan has approved are applied without
  review.
- **Apply lines.** Proposals live in `works/<work>/data/review/*.md`, each item with exact **Apply** lines and a
  **Decision** line; an accepted item is applied exactly as its Apply lines say, each checked to match once.
- **Cite only evidence actually seen** (a printing's reading, a tool's output, a page image, a source read). If a
  tool returns nothing, say so. What is believed but not seen is marked unverified.
- **Read each page once, and take everything from it.** The read lines are the printed text: the words exactly as
  the base edition prints them (spelling, u/v, i/j, ligatures, accents, capitals, the punctuation beside them, word
  division, misprints), the paragraph indents, the marginalia and footnotes, and any Greek or other non-Latin words,
  all in the same pass. Whenever a later step reads a page image, quote the word as printed, and correct the read
  lines (or, once approved, propose against `text/orig/`) in the same pass. Never leave a word, a paragraph or a
  margin to be recovered later.
- **The printed text follows the page exactly**: never normalize it, not even the author's inconsistencies or the
  printer's misprints; s for ſ; abbreviations written out (`brief.md`, The printed text).
- **"Approved for now"** (Castellio decision 30): Nathan settles divisions on Claude's own careful review and reads
  the whole text in depth later. Check every flag and section yourself, with evidence (page images for wording),
  record every call in the review files, `data/decisions/` or the work's `HUMAN.md`, and settle when he approves.
  Keep everything reviewable for his later pass.
- **Record edition history**: whenever a printing of a work is examined (date, place, printer, editor, stated
  purpose, contents, readings, whether the author was alive), add it to `works/<work>/editions.md` in the same turn,
  with its evidence, marking what is unverified. The front matter and README are written from it.
- **Credit what is used.** Every scan library whose images are read and every openly licensed text used is listed
  in the work's `editions.md` (and, for a text used under a licence, a manifest of pages and revisions); the
  edition's colophon credits them (`HUMAN.md` S4).
- **Gaffiot 2016 is CC BY-NC-ND.** Use its answers (via `python -m pipeline latin macron`, once ported) to decide;
  never copy its text into this repo.
- **The latin-ref databases are read-only**, reached only through `python -m pipeline latin …` (found at
  `../latin-ref` by default, `LATIN_REF_HOME` to move them).
- **Readers run one at a time.** When the reading or a proofread is split among subagents, launch them one after
  another, not in a burst.
- **Run the humanizer skill only on outward-facing English prose**: what gets published or read outside the
  project (README, release notes, front matter in English, the site's English pages, commit messages). Never on
  internal documents (`PLAN.md`, `HUMAN.md`, `brief.md`, `docs/`, `editions.md`, `data/review/`, code comments), the
  Latin text, the master copy, or quoted sources.
- Commit only when Nathan asks.

## Layout

The layout of proposal §4. Only the documents exist so far; the rest arrives with prompts B–D.

| Path | What |
|---|---|
| `CLAUDE.md`, `brief.md`, `PLAN.md`, `HUMAN.md` | This file; the series-wide rules; the method; the series-wide decisions |
| `docs/` | The proposal, the candidate list and the TEI subset (`tei.md`); later the style rules, audit plan and site and PDF design |
| `pipeline/` | Shared code, ported from Castellio (prompt C); tests in `pipeline/tests/` |
| `rules/orthography.tsv` | Series-wide spelling rules (`old new scope status note`); approved rows apply to every work |
| `works/<work>/work.tsv` | The work's config: title, divisions, base edition, voters, volume ids, citation form |
| `works/<work>/HUMAN.md` | The work's decisions and open questions |
| `works/<work>/editions.md` | The record of the work's printings |
| `works/<work>/text/`, `text/orig/`, `text/draft/` | The reading edition (master copy); the printed text, approved; drafts in review |
| `works/<work>/data/witnesses/` | OCR witnesses, voted lines and read lines |
| `works/<work>/data/decisions/` | Calls made on reading a section: forms (homographs, macrons in context), layout, the printed text's words read on the page |
| `works/<work>/data/rules/` | The work's own spelling exceptions, if any (never a change to the shared rules) |
| `works/<work>/data/review/` | Gate summaries and proposals with Apply lines |
| `works/<work>/maps/` | The maps for the published formats (`<map>-map.pdf`, `.png`, `.tsv`, `<map>-insets.png`), `maps.tsv` (before which division each stands), and the scripts and places they are made from (`render.py`) |
| `works/<work>/data/calibration/` | The scans compared, OCR accuracy, the vote's score |
| `sources/`, `build/` | Raw downloads, cached; generated outputs. Both git-ignored |

## Conventions

- A **work** has **divisions** (Maffei's sixteen books, Busbecq's letters) and **sections** (numbered paragraphs
  within a division; how they are numbered is `HUMAN.md` S2). Section ids will look like `maffei:L1.23` or
  `busbecq:Ep1.23`, section 0 a division's heading.
- Every pipeline command takes the work as its first argument and reads `works/<work>/work.tsv`
  (`python -m pipeline lines maffei L1 --leaves …`). Build what the current work needs; generalize when a second
  work needs something different, not before.
- Python 3.12, standard library only. Tests: `python -m unittest discover -s pipeline/tests -t .`
- UTF-8 throughout, with precomposed macron vowels (ā, not a + ◌̄). Quotation marks are the characters themselves
  (“…”, ‘…’).
- Config and data files are TSV.
