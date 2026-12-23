# Book 1: the reading text and its notes, for approval (gate 2)

*Prepared 2026-12-22. Approved and applied 2026-12-22 (see the end). On approval the draft becomes the master copy
`works/maffei/text/L1.xml` (see "On approval" at the end).*

## What is ready

- **The reading text**, `text/draft/L1.xml`, built by `python -m pipeline propose maffei L1` from the approved
  printed text (`text/orig/L1.xml`) and the decisions files, and passing `python -m pipeline check maffei L1`. The
  unit tests pass. It holds the heading, the 76 sections in 90 paragraphs, about 14,760 words, and 47 footnotes.
  Every word is in Gaffiot spelling with full macrons. The paragraphs, punctuation and capitals are modern, and the
  quotation marks are the characters themselves (book 1 has one direct speech, L1.44).
- **What each section became**, word by word, in the per-section review files `L1-01.md` … `L1-21.md`. Each
  sentence as printed sits beside it as drafted, with the reason for every change. `L1-propose.md` gives the counts.
- **The preview**, `build/preview/L1.html`: the reading text with its footnotes, set in Gentium Book with the
  two-storey italic æ. This is the copy to read.
- **The places file**, `data/places.tsv`: 64 places of book 1, each with its Latin label, its printed forms, the
  modern name and the coordinates. It feeds the maps and an English index of places; places get no footnotes
  (decided 11).

## How it was made (all decided; listed so that the gate covers them)

| Step | Review file | Decided |
|---|---|---|
| Spelling: the shared rules and their fixes (*-cumque*, *tamquam*, *intelleg-*, *hiem-*, word division, and others) | `series-fixes-2026-12-21.md`, 11 items | root `HUMAN.md` decided 10, 12–17 |
| Macrons, section by section, with every homograph decided in context (3,246 rows of `data/decisions/maffei.forms.tsv`) | `L1-01.md` … `L1-21.md`, `L1-phase2-notes.md` | as drafted |
| The *Lūsītān-* stem, book-wide | `macron-stems.md` | Maffei decided 8 |
| Names: one form each; the *Mahomēt-* stem; six endings; *Prasiæ* | `names.md` | decided 9 |
| Layout and punctuation: paragraphs, quotation marks, commas, capitals (`data/decisions/maffei.layout.tsv`) | series-fixes item 11, the section files | as drafted |
| The printer's slips: corrected silently where one letter is set wrong; with an *Ed. 1588:* note where more is wrong (*quod* L1.31, *luoctuosa* L1.51) | `L1-misprints.md` | decided 10, 12 |
| The identifying notes: people, rulers and peoples in Latin, with dates from a source that was opened (45 notes); places in `places.tsv` | `L1-notes.md`, 17 items | decided 11 |
| Misreadings of the printed text found in phase 2: *præfidere* (L1.52), *euehi* (L1.2), *concentu* (L1.62), *ſit* (L1.61) | `L1-orig-fixes.md`, 4 items | each applied by its Apply lines |
| *prōmunturium* for *prōmontōrium* (a shared stem rule) | `rules/orthography.tsv` | Nathan, 2026-12-22 |
| The proofread: four independent readers and a spelling scan | `L1-proofread.md` | decided 13 |

So the 47 footnotes are the 45 identifying notes and the 2 *Ed. 1588:* notes.

## For your decision

### 1. Approve book 1's reading text and notes as drafted (*approved for now*)

The text is `text/draft/L1.xml` as it stands (read it in the preview), after item 2 below. You read the whole work
in depth later (root `HUMAN.md`, Castellio decision 30). Every call made in it is in the files above, and each can
be reopened against the master by an Apply line.

**Decision:** 2026-12-22, Nathan: "Approve items 1–3". Approved for now; written to `works/maffei/text/L1.xml`.

### 2. Four homographs that today's changes left to the default

Before today's changes, `propose` reported 0 homographs: every word that could be read two ways had a row in
`maffei.forms.tsv`. Three changes since then made four words that no row covers. The fixes and the new rules gave
L1.61 a *sit* and L1.65 a *hiemis* that had no row, and they changed the key of the rows for L1.4 *Bætica* and L1.65
*id est*. `propose` gave each its first reading, and all four are right in context:
- L1.4 *Lūsītāniæ fīnitima Bætica sibi … vindicat*: nominative, the subject;
- L1.61 *cōnsultum sit*: present subjunctive in reported speech;
- L1.65 *hiemis erat initium*: genitive singular;
- L1.65 *id est Imperātōrem*: "that is".

Rows make the calls explicit and keep the count at 0. Tried on a copy: `propose` then reports 0 homographs, the
draft is byte for byte the same, and `check` passes.

**Apply:** append to `works/maffei/data/decisions/maffei.forms.tsv`:
```
L1.4#1	Bætica	Bætica	nom., subject of vindicat (L1-edition.md 2)
L1.61#1	sit	sit	pres. subj. of sum, reported speech (L1-edition.md 2)
L1.65#1	hiemis	hiemis	gen. sg., hiemis erat initium (L1-edition.md 2)
L1.65#1	idest	id est	id est, "that is" (L1-edition.md 2)
```

**Decision:** 2026-12-22, Nathan: "Approve items 1–3". Applied: the four rows appended (none was there before); `propose --force` left the draft byte for byte the same and reported 0 homographs; `check` ok; tests OK (75).

### 3. Still open from gate 1: *&* in the printed text

Gate 1 left open whether the printed text keeps *&* as printed or writes it *et*, as the read lines do and
`brief.md` (The printed text) says: "abbreviations written out (*&* → *et*, …)". It touches only `text/orig/`; the
reading text writes *et* either way. **Recommendation: close it as `brief.md` says**, writing *et*. This changes
nothing. Keeping *&* would mean rewriting the read lines mechanically, as a proposal against `text/orig/`.

**Decision:** 2026-12-22, Nathan: "Approve items 1–3". Closed as `brief.md` says: the printed text writes *et*. Nothing changed.

## Left for later (not blocking the gate)

- **L1.71 *quō minus* → *quōminus*** (`L1-proofread.md` 15): the pipeline cannot join one copy of a phrase. A
  general rule would also join L1.42 *quō minus erat in spē*, where the two words are meant separately. It is left
  as printed for now, to be fixed when phase 3's code needs one-copy joins.
- **The places file's labels** still abbreviate (*Nōn prōm.*, *Zanaga fl.*, *Bonæ Speī prōm.*) and keep *Zaire*.
  You asked for these to be written out on the map (*Prōmunturium*, *Flūmen*, *Zaires*). The labels will be made to
  match the map's forms when the map is settled; they are not part of the master copy.
- **190 words that no source marks** (115 forms, listed in `L1-propose.md` with their first section): mostly
  native names and Neo-Latin words. Their stems are left unmarked, with endings marked as usual. Each is listed in
  the review file of the section where it first appears; phase 3's check of unknown words will list them again.
- **The Cologne *euchi*:** `L1-misprints.md` item 1 records Cologne 1589 as "image seen: the same slip, plainly
  *c*". You read the Florence page as *euehi* (`L1-orig-fixes.md` 2). The two may differ, or the Cologne image may
  deserve the same second look. Nothing in the master depends on it.
- **The maps** (an overview and one per book) are not part of this gate. Map A7 is being drawn.

## On approval

1. Item 2's rows appended (each checked to match once), `propose maffei L1 --force`, `check`, the tests.
2. The draft written to `works/maffei/text/L1.xml`, with its TEI title *(reading text, draft)* → *(reading
   text)*. From then on the master copy is changed only by accepted Apply lines.
3. The ledger `works/maffei/data/status.tsv` started (it does not exist yet), with book 1 `settled`.
4. The draft `text/draft/L1.xml` removed (PLAN.md, Gate 2). The section files `L1-01.md` … `L1-21.md` stay as the
   record.
5. The root `CLAUDE.md` table and `works/maffei/HUMAN.md` ("Now", and a new decided row) updated.

**Done 2026-12-22:** steps 1–4 as above; `check` passes on `text/L1.xml` and `text/orig/L1.xml`, tests OK.
`data/status.tsv` columns: `division phase status date evidence`. One gap found: `propose maffei L1` run after
settling writes a new draft (it does not look at `text/L1.xml`). The draft it wrote differed from the master only in
the title and was removed. Fixed the same day: `propose` now refuses a division with `text/<div>.xml` or a `settled` row (`pipeline/status.py`; 79 tests OK; `check` ok; the L1 files unchanged).
