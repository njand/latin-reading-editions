# Evidence for the notes: instructions

Gather evidence for the notes of one tale; decide nothing, write no final notes. Work from the repo root with `PYTHONUTF8=1`.
The tale is `works/bidermann/data/witnesses/read/<division>.read.tsv` (abbreviations written out; the misprints are the printer's). Read it whole first.
Look things up with `python -m pipeline latin …` (read-only; `python -m pipeline latin --help` lists the commands, `attest` and `ls` among them) and, for persons, places, customs and sources outside it, a few web searches.
Gaffiot 2016 may be used to decide, never copied.

Write `works/bidermann/data/review/<division>-dossier.md` with these parts, each entry giving the 1642 page, the words, and **the evidence actually seen** (tool output, or a page read, with its link). Mark anything only believed as *unverified*, and say when a lookup returned nothing.
1. **Quotations and echoes** of ancient authors or Scripture (italic type is a hint): the passage, its exact ancient wording where the tool shows it, and how Bidermann changes it.
2. **Persons, places, customs, law, realia** an educated reader would not know.
3. **Hard or rare words and senses**: those outside Gaffiot or used in a late or unusual sense, with a short Latin or English gloss of your own.
4. **Passages hard to construe**: how you take them; where the text may be corrupt, say so.
5. **The story's sources**: earlier tellings you can actually find and read, if any.

Commit nothing, launch no agents, write to no other file. Save as you go. Final message: under 120 words, with the most useful finds.
