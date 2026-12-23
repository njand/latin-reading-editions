# Book 1's printed text: corrections found in phase 2

`text/orig/L1.xml` is approved (decided 5); it is changed only by an item here that Nathan accepts, applied exactly as
its Apply line says (checked to match once).

## 1. L1.52 *præsidere* is *præfidere* on the page (an ſ/f misreading in phase 1)

Found by the phase 2 macron pass (L1-14): *nimium præsidere videretur* makes poor sense; *præfidere* ('to trust too
much', with *sibi*) fits. Florence 1588, leaf n30 (p. 19), text line 13, read again 2026-12-21 at 5x: the letter after
*præ* is the *fi* ligature, its crossbar running on into the *i*; the long ſ in *præſertim*, earlier in the same line,
has only the left-hand stub. Phase 1's read line (`L1.read.tsv`, leaf 30 line 13) has *præsidere* and no doubt; the
doubts file notes the same ſ/f confusion on leaf 38 (*considere*, *confidere*).

**Apply:** `works/maffei/text/orig/L1.xml`: `nimium præsidere videretur` → `nimium præfidere videretur`
(and the same in `data/witnesses/read/L1.read.tsv`, leaf 30 line 13, so the read lines match the approved text).

**Decision:** 2026-12-21, Nathan: "Accept it". Applied the same day, each match checked once: `text/orig/L1.xml`,
`L1.read.tsv`, and the leaf file it is built from, `read/L1/n0030.tsv`. `check maffei L1` ok. In the reading text the
word is *præfīdere* (*fīdō*; no lexicon knows the compound, so the macron pass gives it a forms line).

## 2. L1.2 *euchi* is *euehi* on the page (Nathan's reading)

Phase 1 read *euchi* and phase 2 took it as a misprint (decided 10, then corrected silently by decided 12). Nathan,
2026-12-22, from a screenshot of the page: "There is clearly a bar on the third letter, though the photo quality is a
bit fuzzy." My crops of the Rome copy (archive.org n12, 1652 px the largest served) and the Granada copy (PDF p. 4,
rendered at 600 dpi from its 300 ppi 1-bit scan) showed no bar I could see; Nathan's reading of the page is taken over
mine. The printed text then has the right word and no misprint.

**Apply:** `works/maffei/text/orig/L1.xml`: `<lb/>euchi passus est!` → `<lb/>euehi passus est!`
(and the same in `data/witnesses/read/L1.read.tsv` and `data/witnesses/read/L1/n0012.tsv`, leaf 12 line 35:
`euchi passus est!` → `euehi passus est!`).

**Decision:** 2026-12-22, Nathan: "Apply it". Applied the same day, each match checked once: `text/orig/L1.xml`, `L1.read.tsv`, `read/L1/n0012.tsv`. *euchi* taken off decided 12's list.

## 3. L1.62 *concentum* is *concentu* on the page (Nathan's reading)

Phase 1 read a tilde over the *u* (*concentũ*) and wrote it out as *concentum* (`L1.doubts.tsv`, leaf 34 rows 17 and
31: "the tildes look like acute accents at 2x"; "the voters read concentu"); phase 2 took it as a printer's slip with a
note (decided 10). Nathan, 2026-12-22, on the crop of leaf n34 (p. 23), line 31: "I think your 'tilde' over the u in
concentu is just a smudge." The voters (Cologne, Antwerp OCR) print *concentu*, and the sense (*cum ficta
gratulatione et concentu*) wants it. The printed text then has the right word, and the note goes.

**Apply:** `works/maffei/text/orig/L1.xml`: `gratulatione, et concentum obuiam` → `gratulatione, et concentu obuiam`
(and the same in `data/witnesses/read/L1.read.tsv` and `data/witnesses/read/L1/n0034.tsv`, leaf 34 line 31). Then
remove the note row `L1.62#1 concentū Ed. 1588: concentum.` from `data/decisions/maffei.notes.tsv` and the forms row
`L1.62#1 concentum concentū …` from `maffei.forms.tsv` (it would match nothing), and note the change on the doubts
row (leaf 34 row 31).

**Decision:** 2026-12-22, Nathan: "Apply it". Applied the same day, each match checked once: `text/orig/L1.xml`, `L1.read.tsv`, `read/L1/n0034.tsv`; note and forms rows removed; doubts row 34/31 updated.

## 4. L1.61 *fit* is *ſit* on the page

Phase 1 read *fit* (`n0033.doubts.tsv`, leaf 33 row 43: "the f shows a crossbar at 4x (fit, not ſit); the sense would
also allow sit"), and Venice OCR has *fit*; `L1-misprints.md` kept it. The proofread (`L1-proofread.md`, "For Nathan's
eye") asked again: the clause is the praetor's reported speech, whose next clauses are subjunctive (*abstulerint*,
*abdiderit*, *luerit*). The Rome scan (archive.org n33) could not settle it. The Granada copy, PDF p. 15 (book p. 22),
rendered at 1200 dpi from its 300 ppi 1-bit scan, shows the letter with a nub on the left of the stem only, like the
ſ of *conſultum* and *ſuo* on the same line, and none of the full crossbar of the f in *fraudulenter* and *perfidiæ*
below. Nathan, 2026-12-22, on that crop: "Yes, ſit". The printed text then has *sit* (s for ſ), and the reading text
*cōnsultum sit* with no note.

**Apply:** `works/maffei/text/orig/L1.xml`: `in hospites consultum fit, id suo` → `in hospites consultum sit, id suo`
(and the same in `data/witnesses/read/L1.read.tsv` and `data/witnesses/read/L1/n0033.tsv`, leaf 33 line 43, and in
column 2 of the L1.61 row of `data/decisions/maffei.layout.tsv`); note the change on the doubts row (leaf 33 row 43).

**Decision:** 2026-12-22, Nathan: "Yes, ſit". Applied the same day, each match checked once: `text/orig/L1.xml`, `L1.read.tsv`, `read/L1/n0033.tsv`, `maffei.layout.tsv`; doubts row 33/43 updated.
