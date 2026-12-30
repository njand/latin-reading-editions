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
| Giovanni Pietro Maffei SJ, *Historiarum Indicarum libri XVI* (Florence 1588) | `works/maffei/` | Florence 1588 (`works/maffei/HUMAN.md` decided 1; the collation against Cologne 1589 found no wording changes, `data/calibration/collation-1588-1589.md`) | **The first work** (root `HUMAN.md` decided 4). Survey done 2026-12-20 (prompt B: about 166,000 words; `editions.md`, `data/calibration/scans.md`). **The whole work settled**, approved for now, 2026-12-22/25 (gate 2, decision 65; `text/Ded.xml`, `text/L1.xml` to `text/L16.xml`; ledger `data/status.tsv`). The whole printed text (16 books and the dedication) approved 2026-12-22/23 (gate 1, `text/orig/`). Trial releases `maffei-v0.1` (book 1), `maffei-v0.2` (books 1–2) and `maffei-v0.3` (books 1–3; corrected as `v0.3.1`) published 2026-12-23, `maffei-v0.4` (books 1–4) and `maffei-v0.11` (books 1–11) 2026-12-24. The third read applied to all sixteen books after `maffei-v0.11` (decisions 57, 58; `data/review/L1-L16-third-read.md`). All eight maps (books 1–3, and five regional ones, A–E) accepted for now and in the PDF and EPUB (decision 64; Nathan will send notes on them later). `maffei-v0.11.1` (2026-12-25) has the maps and the corrections to books 1–11. `maffei-v0.16` (2026-12-25) is the whole work, `maffei-v0.16.1` (same day) his first comments on it (decision 66), `maffei-v0.16.2` (2026-12-26) the roomier PDF page (decision 67), `maffei-v0.16.3` (2026-12-27) ten corrected vowel marks and two map fixes (decision 68), `maffei-v0.16.4` (same day) the shared vowel rules and the colon before speech (decision 69), `maffei-v0.16.5` (2026-12-29) prefix spellings (decision 70), `maffei-v0.16.6` the familiar prefixes (decision 71). Next: Nathan's notes on the maps and his reading in depth (`v1.0` after it). |
| Johannes Bissel SJ, *Icaria* (Ingolstadt 1637) | `works/icaria/` | Ingolstadt 1637 (`works/icaria/HUMAN.md` decided 1) | **Next after Maffei.** Survey done 2026-12-24 (`editions.md`, `data/calibration/scans.md`, the key to the names `data/velum-icariae.md`: about 32,000 words, 184 numbered sections). I1–I9 decided. The vote is fixed, run on all three divisions with 1667 as the only voter, and scored 2026-12-25 (`data/calibration/vote-Ic.md`). All 363 pages read 2026-12-25 (`python -m pipeline pages`, `data/witnesses/read/reading.md`); the printed text approved the same day (gate 1, `text/orig/`; `data/review/Ic-transcription.md`). Section headings allowed (I7) and the index's 184 titles read (`data/index-icariae.tsv`). Phase 2: the dedication and *Lectori* settled 2026-12-25 (decided 11; ledger `data/status.tsv`); the main text (184 sections) settled 2026-12-26 (decided 12, `data/review/Ic-edition.md`). **The whole work settled**, approved for now. Phase 3: the PDF and EPUB built 2026-12-26 with a preface, the map, the author's index and his key; accepted provisionally the same day (decided 13). Trial release `icaria-v0.1`, the whole work, 2026-12-26 (decided 16); `icaria-v0.1.1`, the same with a roomier PDF page (decided 17); `icaria-v0.1.2`, *Clāvis:* in the notes and the notes on their right pages (decided 18); `icaria-v0.1.3` *narr-* with a short *a* (decided 19); `icaria-v0.1.4` the shared vowel rules, and lengths settled by the metre (decided 20); `icaria-v0.1.5` prefix spellings (decided 21); `icaria-v0.1.6` the familiar prefixes (decided 22). Next: Nathan's reading in depth. |
| François de Rougemont SJ, *Historia Tartaro-Sinica nova* (Louvain 1673) | `works/rougemont/` | Louvain 1673, the only Latin printing found (`works/rougemont/HUMAN.md` R1) | **Under way** since 2026-12-26 (root `HUMAN.md` decided 21), on Nathan's order to go ahead without stopping; Claude's calls are R1 onward in its `HUMAN.md`, for his review. Printed text read and checked 2026-12-27 (331 pages, 209 sections, about 50,500 words) and approved for now the same day (gate 1, `data/review/Hist-transcription.md`). Phase 2: the reading text proofread twice, annotated (246 notes) and settled, approved for now, the same day (gate 2, `data/review/Hist-edition.md`). Phase 3: the PDF and EPUB built, with the map, the three part headings, an index of the section titles and the list of priests as an appendix. Trial release `rougemont-v0.1`, the whole work, 2026-12-27 (R23); `rougemont-v0.1.1`, the shared vowel rules and the colon before speech (R24); `rougemont-v0.1.2`, one vowel mark (R25); `rougemont-v0.1.3`, prefix spellings (R26); `rougemont-v0.1.4`, the familiar prefixes (R27). Next: Nathan's reading in depth. |
| Jakob Bidermann SJ, *Acroamata*, chosen tales (Lucerne 1642) | `works/bidermann/` | Lucerne 1642 (`works/bidermann/HUMAN.md` decided 2) | **Under way** (root `HUMAN.md` decided 24, 2026-12-27). Five tales and the author's preface (decided 3, 5), cited by printed section number (decided 4). II.2, I.3 and I.7 read, checked and approved for now the same day (gate 1, `data/review/tales-transcription.md`); I.6, III.7 and the preface too (`data/review/extra-tales-transcription.md`). Phase 2: all six reading texts edited and proofread 2026-12-28 (`text/draft/`; its open readings decided the same day, decided 7). The notes drafted the same day (`data/decisions/annotating.md`). They were checked by a second reader. **All six texts settled**, approved for now, the same day (gate 2, decided 8; `data/review/tales-edition.md`). Phase 3: the PDF and EPUB built the same day with a preface, accepted (decided 9). Trial release `bidermann-v0.1`, 2026-12-28 (decided 10); `bidermann-v0.1.1`, three vowel marks and one reference (decided 11, 12); `bidermann-v0.1.2`, prefix spellings (decided 13); `bidermann-v0.1.3`, the familiar prefixes (decided 14). Next: Nathan's reading in depth. |
| Gian Vittorio Rossi (Ianus Nicius Erythraeus), *Exempla virtutum et vitiorum* (Cologne 1644) | `works/rossi/` | Cologne 1644 (`works/rossi/HUMAN.md` E1); 1645 the voter | **After Bidermann** (root `HUMAN.md` 25). The whole book (235 pages, 177 numbered pieces, about 62,000 words) read on the page and proofread 2026-12-27, and compared with 1645. The printed text approved for now and built the same day (gate 1, `text/orig/`; `data/review/Ex-transcription.md`). All 177 pieces are printed (E6). Phase 2 begun 2026-12-28 (E7): the reading text of the dedication and all 177 pieces edited and merged into `text/draft/` the same day (`data/decisions/editing.md`). Proofread the same day in ten packets (`data/decisions/proofreading.md`). 430 notes written and checked by second readers 2026-12-29 (`data/review/notes-check.md`). **The whole work settled**, approved for now, the same day (gate 2, E8; `data/review/Ex-edition.md`). Phase 3: the PDF and EPUB built the same day with a preface and an index of the titles (E9). Trial release `rossi-v0.1`, the whole work, the same day (E12); `rossi-v0.1.1`, prefix spellings (E13); `rossi-v0.1.2`, the familiar prefixes (E14). Next: Nathan's reading in depth. |
| Ogier Ghislain de Busbecq, *Legationis Turcicae epistolae quattuor* (letter I 1581, I–II 1582, complete 1589) | `works/busbecq/` | proposed: Paris 1589, read from MDZ's Paris 1595 if it proves the same sheets (`works/busbecq/HUMAN.md` B1) | **Paused** 2026-12-20 (decided 4: it has an English translation). Survey done (`editions.md`, `data/calibration/scans.md`); nothing fetched for the pipeline. |

The ranking of further works is `docs/candidates.md` (Bissel's *Icaria* second). Add a row here when a work gets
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
| `rules/macrons.tsv` | Series-wide vowel lengths of common stems (`stem form status note`; `docs/vowel-evidence.md`); a work's own `data/rules/macrons.tsv` goes first |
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
