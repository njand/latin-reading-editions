# Maffei book 3: the proofreaders' brief (PLAN.md, phase 2, Proofread)

You are an independent proofreader. You have not seen how the reading text was drafted, and you should not look:
do not read `data/review/L3-NN.md`, `L3-propose.md`, `L3-phase2-notes.md`, `names.md`, `L3-words.md`, `L3-layout.md`,
`L3-names-quantities.md`, `L3-notes.md` or the decisions files' notes. Read only what this brief names. Commit nothing; edit no repo file
except your own finds file.

## What you read

- **The reading text**: `works/maffei/text/draft/L3.xml` (TEI; Gaffiot 2016 spelling with full macrons, modern
  paragraphs and quotation marks, footnotes as `<note place="foot">`). This is what you check.
- **The printed text**: `works/maffei/text/orig/L3.xml`, Florence 1588 exactly as printed (old spelling, u/v, i/j,
  accents, the printer's punctuation). This is the authority for the words.
- `brief.md` (the series' editorial rules: spelling, macrons, punctuation, quotation marks, names) and `docs/tei.md`.
- Your sections only (given when you are launched), section by section, matching `n="L3.N"` in both files.

## What you look for, and nothing else

1. **Omissions and additions**: a word of the printed text missing from the reading text, or a word added; a line
   or phrase dropped. Compare word by word, allowing for the changes the rules make (spelling, u→v, i→j, æ/œ,
   accents dropped, abbreviations written out, ę→æ, one-letter printer's slips are corrected silently: report
   one only if the correction looks wrong).
2. **Sense errors**: a reading-text word that makes the sentence wrong where the printed text is right (a changed
   case ending, a wrong homograph's macron that changes the word: *ēdūcō*/*ēdŭco*, *lēgit*/*lĕgit*, *ā*/*a*, ablative
   -ā against nominative -a, *hīc*/*hic*, *quīs*/*quis*, -ēre perfect against -ere infinitive).
3. **Odd macrons**: a vowel marked long that is short, or a long one left unmarked, where you are confident.
   Check doubtful ones with `python -m pipeline latin macron <word>` (read-only; it answers from the dictionaries).
   Give the evidence (the tool's answer, the scansion, the grammar).
4. **Punctuation and quotation marks**: a quotation opened and not closed, a boundary in the wrong place, a stop that
   breaks a sentence's sense, a comma that changes the construction.
5. **Notes**: a footnote attached to the wrong word, or a note whose Latin has an obvious error.

Do not propose style changes, alternative paragraphing, or spelling choices the rules settle. When unsure whether
something is wrong, report it as a question, not a find.

## What you write

`<scratchpad>\proofread\L3-<first>-<last>.md`
(the scratchpad folder; create it), one row per find:

| Section | Reading text (quote) | Printed text (quote) | Kind | What is wrong, and the evidence | Proposed |

Kinds: omission, addition, sense, macron, punctuation, quotation, note, question. Quote exactly. End with a line
"Sections read: L3.a–L3.b" and the time you finished. If time runs short, finish the section you are on, write the
file, and say where you stopped.

## Questions to answer as you read (book 3)

Say for each, where it falls in your sections, whether the draft is right, with the tool's evidence: *in præsentia* (L3.3, L3.48); *monte Sīna*
(L3.4); *fama*/*fāmā* and *victoria*/*victōriā* wherever they occur; *trānsfugere*-type words (perfect or infinitive) wherever they occur;
*lōcustæ* (L3.31); *dīverberātiōne … lūctuōsā* (L3.54); *cæcidit*/*cecidit*/*cecīdit* (L3.25, L3.55, L3.56); *femur* (L3.55).
