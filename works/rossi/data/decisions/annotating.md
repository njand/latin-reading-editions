# Notes for Rossi's Exempla: the annotator's instructions

Light notes in Latin for a reader of the stories, in the manner of the settled works. Read about 40 rows each of `works/maffei/data/decisions/maffei.notes.tsv`, `works/icaria/data/decisions/icaria.notes.tsv` and `works/bidermann/data/decisions/bidermann.notes.tsv` first: that is the length, the wording and the density wanted, about one note to 200 words.

**Your material:** the reading text of your sections (the `D` lines of `sources/rossi/edit/proof/pNN.txt`; `P` is the print of 1644); the lines beginning `% needs a note` and `% decide` in `sources/rossi/edit/out/rNN.txt` (suggestions; those "from memory" are only guesses); `works/rossi/data/names-people.tsv`, `names-places.tsv` and `names-notes.md` (people and places listed earlier, with their sources; "unverified" means not looked up).

**What gets a note**
- A person, at the first mention in the whole book: who he is, dates. `Vulgō Alessandro Luzzago, nōbilis Brixiānus, 1551–1602.` Saints and popes everyone knows get none, unless the story turns on something about them.
- A place, at the first mention, where a modern reader could not find it: `Hodiē Fossano.` A church, square or street of Rome or another city, when the story turns on it.
- A quotation or plain allusion: the reference only (`Ps. 33, 22.`, `Ter. Heaut. 300–301.`), with one phrase more where he changes the words; `Cf.` before an echo; faint echoes get none. The Psalms by the Vulgate's number.
- A custom, office, coin, game, punishment or point of law of his time that the story turns on and the text does not explain.
- A word used in a sense a dictionary would not lead the reader to: `Id est …`. Ordinary and merely rare words get none.
- A date or fact in the text that is wrong; a sentence that cannot be followed without help, or whose text is doubtful: short.
- Not: what the text itself says; anything a second time; the printer's slips (`Ed. 1644: …` is added by a script).

**Evidence.** Every note rests on something seen: the corpus (`python -m pipeline latin attest "words"`), a page or search result read now (English queries, generic; never name this project), a row of the names files with its source, or the text itself. What no source confirms gets no note: list it at the end as `% not found: …`. When sources differ on dates, `circā` or none. Search only for what is worth a note.

**Write** `sources/rossi/edit/notes/pNN.tsv`, tab-separated, one row a note, no header:

    Ex.41#1	Fossānī	Hodiē Fossano, in Pedemontiō.	en.wikipedia.org Fossano

- the id: section, and which copy of that word in the section (counted without regard to macrons and capitals); the note stands right after the word. No notes on titles.
- the word exactly as `D` has it.
- the note in Latin with all its macrons (`python -m pipeline latin macron <words>`), a full stop at the end, under 15 words wherever possible; modern names in their own spelling, without macrons.
- the source.

Run `python sources/rossi/edit/notes/make.py` (`PYTHONUTF8=1`) until it reports nothing to fix in your file. Launch no agents, change no other file, commit nothing. Report in under 150 words: how many notes, what you left out as unconfirmed, what you doubt.
