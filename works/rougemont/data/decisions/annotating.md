# Notes for Rougemont: the annotator's instructions

Light notes in Latin for a reader of the *Historia*, in the manner of the settled works. Read about 80 rows of `works/maffei/data/decisions/maffei.notes.tsv` and 40 of `works/icaria/data/decisions/icaria.notes.tsv` first: that is the length, the wording and the density wanted.

**Your material:** the reading text of your sections (the `D` lines of `sources/rougemont/edit/proof/p*.txt`; `P` is the print of 1673); `works/rougemont/data/review/Hist-notes-sources.md` (people and events already looked up) and `Hist-places.md` (places); the lines beginning `%` in `sources/rougemont/edit/out/r*.txt` (an earlier reader's suggestions; those marked "unverified" are only guesses).

**What gets a note**
- A person, at the first mention in the whole book: who he is, dates. Formula: `Lūsītānus nauarchus, circā 1465–1499.`; for the Chinese, the name in today's spelling: `Vulgō Zheng Zhilong, 1604–1661.`; Jesuits `Vulgō Gabriel de Magalhães, Lūsītānus, 1610–1677.`
- A place, at the first mention, where a modern reader could not find it: `Hodiē Hangzhou.`
- A Chinese office or word the text does not explain; an institution (`Tribūnal suppliciōrum (Xingbu).`).
- A quotation or plain allusion: the reference only (`Verg. Æn. 1, 83.`, `Matth. 10, 19.`). Check it with a source or the corpus (`python -m pipeline latin attest "words"`).
- A date or fact in the text that is wrong or a construction that cannot be understood without help. Short: `Rēctē 1666.`
- Not: what the text itself says or explains; dictionary meanings; anything a second time; the misprints (`Ed. 1673: …` is made by a script).

**Evidence.** Every note rests on something you saw: a row of the two files above, a page or search extract you read now, the corpus, or the text itself (give its section). Search the web for what is still a guess (English queries, generic; never name this project). What no source confirms gets no note: list it at the end as `% not found: …`. When sources give different dates, `circā` or both, as Maffei does.

**Write** `sources/rougemont/edit/notes/<run>.tsv`, tab-separated, one row a note, no header:

    Hist.8#1	Chinchilungus	Vulgō Zheng Zhilong, 1604–1661.	en.wikipedia.org Zheng Zhilong

- the id: section and which copy of that word in the section (counted without regard to macrons and capitals); the note stands right after it. For a heading, `Hist.8t#1`: avoid headings, put the note in the text.
- the word exactly as `D` has it, one word (a word inside Chinese tone-marked names cannot carry a note: use the Latin word next to it).
- the note in Latin, with all its macrons (check each word with `python -m pipeline latin macron <words>`), a full stop at the end, modern names in their own spelling without macrons. Under 15 words wherever possible.
- the source.

Then report in under 200 words: how many notes, what you could not confirm, and anything in the text that the search showed to be read or identified wrongly.
