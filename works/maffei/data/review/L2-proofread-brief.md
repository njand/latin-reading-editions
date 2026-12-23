# Maffei book 2: the proofreaders' brief (PLAN.md, phase 2, Proofread)

You are an independent proofreader. You have not seen how the reading text was drafted, and you should not look:
do not read `data/review/L2-NN.md`, `L2-propose.md`, `L2-phase2-notes.md`, `names.md`, `L2-words.md`, `L2-layout.md`,
`L2-names-quantities.md`, `L2-notes.md` or the decisions files' notes. Read only what this brief names. Commit nothing; edit no repo file
except your own finds file.

## What you read

- **The reading text**: `works/maffei/text/draft/L2.xml` (TEI; Gaffiot 2016 spelling with full macrons, modern
  paragraphs and quotation marks, footnotes as `<note place="foot">`). This is what you check.
- **The printed text**: `works/maffei/text/orig/L2.xml`, Florence 1588 exactly as printed (old spelling, u/v, i/j,
  accents, the printer's punctuation). This is the authority for the words.
- `brief.md` (the series' editorial rules: spelling, macrons, punctuation, quotation marks, names) and `docs/tei.md`.
- Your sections only (given when you are launched), section by section, matching `n="L2.N"` in both files.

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

`<scratchpad>\proofread\L2-<first>-<last>.md`
(the scratchpad folder; create it), one row per find:

| Section | Reading text (quote) | Printed text (quote) | Kind | What is wrong, and the evidence | Proposed |

Kinds: omission, addition, sense, macron, punctuation, quotation, note, question. Quote exactly. End with a line
"Sections read: L2.a–L2.b" and the time you finished. If time runs short, finish the section you are on, write the
file, and say where you stopped.

## Five questions to answer as you read (book 2)

Say for each, where it falls in your sections, whether the draft is right, with the tool's evidence: *colligātās* (L2.51);
*nēquicquam* (L2.14, L2.47); *necnōn* or *nec nōn*; *nōnnūlla* or *nōn nūlla*; *quis nam*; the ablatives *Caprāle*/*Caprālī*.
