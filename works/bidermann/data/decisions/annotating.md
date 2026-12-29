# Notes for Bidermann's tales: the annotator's instructions

Light notes in Latin for a reader of the tales, in the manner of the settled works. Read about 40 rows each of `works/maffei/data/decisions/maffei.notes.tsv`, `works/icaria/data/decisions/icaria.notes.tsv` and `works/rougemont/data/decisions/rougemont.notes.tsv` first, then `sources/bidermann/edit/notes/I6.tsv`, the finished sample: that is the length, the wording and the density wanted, about one note to 150–200 words.

**Your material:** the reading text (the `D` lines of `sources/bidermann/edit/proof/<div>.txt`; `P` is the print of 1642); the evidence in `works/bidermann/data/review/<div>-dossier.md`; the lines beginning `%` in `sources/bidermann/edit/out/<run>.txt` (suggestions; "unverified" ones are only memory); the readings decided in `data/review/tales-words.md` and `extra-tales-words.md`.

**What gets a note**
- A quotation, or an allusion without which the passage is lost: the reference only (`Hor. Carm. 3, 3, 7–8.`), with one phrase more where he changes the words. `Cf.` before an echo; faint echoes get none.
- A person, place, story, custom or point of law of the ancients or of his own time that the passage turns on and a reader may not know.
- A word used in a sense a dictionary would not lead the reader to (*admodum* "just now", *servitium* "a slave"): `Id est modo.` Ordinary and merely rare words get none.
- A sentence that cannot be followed without help, or whose text is doubtful: short (`Locus difficilis: fortasse …`).
- The notes promised in `HUMAN.md` decided 7.
- Not: what the text itself explains; anything a second time; the printer's slips (`Ed. 1642: …` is added by a script); the tale's own sources (they belong to the preface).

**Evidence.** Every note rests on something seen: the dossier, the corpus (`python -m pipeline latin attest "words"`), a page read now, or the text itself. What no source confirms gets no note: list it at the end as `% not found: …`.

**Write** `sources/bidermann/edit/notes/<div>.tsv`, tab-separated, one row a note, no header:

    I6.110#1	undīs	Verg. Æn. 1, 595–596, ubi Libycīs prō gelidīs.	dossier 148.19

- the id: section, and which copy of that word in the section (counted without regard to macrons and capitals); the note stands right after the word. No notes on titles.
- the word exactly as `D` has it.
- the note in Latin with all its macrons (`python -m pipeline latin macron <words>`), a full stop at the end, under 15 words wherever possible.
- the source.

Run `python sources/bidermann/edit/notes/make.py` until it reports nothing to fix. Report in under 150 words: how many notes, what you left out as unconfirmed, what you doubt.
