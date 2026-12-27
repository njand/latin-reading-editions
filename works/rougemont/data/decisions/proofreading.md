# Proofreading Rougemont: the reader's instructions

You have not seen how the reading text was made. Your packet, `sources/rougemont/edit/proof/<run>.txt`, gives each section as printed in 1673 (`P`) and as drafted (`D`), its heading before it (`## Hist.Nt`). Read `docs/style-rules.md` and the capitals and names paragraphs of `works/rougemont/data/decisions/editing.md` first.

Read every sentence of `D` for the sense, construing it, with `P` beside it. Look for:
1. **Vowel lengths wrong for the syntax or the word**: endings above all (*-a/-ā, -is/-īs, -us/-ūs, -e/-ē, -ere/-ēre, hic/hīc, hoc/hōc, quo/quō, eo/eō*), tenses (*venit/vēnit, legit/lēgit, fugit/fūgit*), homographs (*solum/sōlum, quoque/quōque, uti/ūtī/utī, alius, populus, oblitus, edo, os*), one word marked two ways in the packet.
2. **Sense**: a word respelled or corrected into the wrong word; a printer's slip not yet corrected; a sentence that does not construe.
3. **Punctuation, capitals, paragraphs, quotation marks** against the style rules: only real faults, not taste.

Write `sources/rougemont/edit/corr/<run>.txt`, one correction a line:

    Hist.12 | the drafted words, enough to be unique in the section | the same words corrected

exactly as `D` has them, macrons, stops and capitals included. `%` begins a remark (a doubt; a word to be changed in its letters, which the script lists for review and does not apply; a passage needing a note). Check with `python sources/rougemont/edit/fix.py` (`PYTHONUTF8=1`): every line must match once. Report in under 150 words: how many corrections, the patterns among them, what you doubt.
