# Editing Rossi's *Exempla*: the reader's instructions (phase 2)

You turn the printed text of a Neo-Latin book of 177 short true stories (Cologne 1644) into a reading text with full macrons and modern punctuation. The words are the author's: you choose the vowel lengths, set the punctuation, capitals, quotation marks and paragraphs, and correct the printer's slips. Work story by story, reading for the sense: every choice is made in its own context.

Read this file and `docs/style-rules.md` first; nothing else is needed. Work from the repo root with `PYTHONUTF8=1`.

## What you get

`sources/rossi/edit/in/<run>.txt`: for each story its title as `## Ex.20t`, then its text as `## Ex.20`, each on one line, then lines beginning `!` (suspected slips: weigh each).

- Spelling is already normalized (Gaffiot 2016) and macrons are set where the evidence agrees.
- `magna‹magnā›`: a choice still open. The form first shown is usually the one with the short ending, but **not always, and the order says nothing about which is likelier**; in `‹…›` stand the others. **Decide every one from the syntax.**
- `Luzāgus¿`: no dictionary marks this word. A name's stem has been marked by the series' names rule where that gives an answer: keep it, and mark only the ending: **every long ending of a `¿` word has to be written out** (*Luzāgō*, *ā Gualbertō*), since nothing else will supply it. For another word give the macrons you can support (Latin ending, a related word, `python -m pipeline latin macron WORD`); otherwise leave the stem bare. Leave the `¿` out of your text.
- `ōtiō≈ocio`: a respelling made without an approved rule; the printed word follows `≈`. Nearly all are right. Where it made a different word, correct it with `{…}`. Leave `≈…` out of your text.
- The forms without `‹…›` are mostly right, **not always**: watch *-a/-ā*, *-is/-īs*, *-us/-ūs*, *-ere/-ēre*, *hic/hīc*, *hoc/hōc*, *quo/quō*, *venit/vēnit*, *legit/lēgit*, *fugit/fūgit*, *eo/eō*, *solum/sōlum*, *una/ūnā*, *quoque* "also" / *quōque* (from *quisque*, or *et quō*; shown without a choice), *solō* "soil" / *sōlō* "alone", *uti/utī* (*utī* "as"; *ūtī* "to use"), adverbs in *-ē* and *-ō*, adjectives in *-is* and *-īs* (accusative plural).
- `¶`: the printer's paragraph inside a story, if any; you may drop or move it.
- Where the lengths of a common stem are disputed: *profūsus, mātrōna, narrō, nōnne*, and *nupt-* short throughout (*nupta, nuptiæ, nuptuī*), as in the earlier editions.

## What you write

`sources/rossi/edit/out/<run>.txt`: the same sections in order, `## Ex.20t`, `## Ex.20`, each with its edited text on **one line** (no blank line inside a section), then optional lines beginning `% ` (your notes: an uncertain call, a passage you could not construe, a name, quotation or thing that needs a note).

In the text:
- Write a word **without macrons where the prepared form (the one first shown) is right**.
- Write it **with its macrons, all of them, where you change it**, also when you choose a form out of `‹…›`: `magnā`. So a plain `magna` at an open choice means the short ending, and every long ending there has to be written out.
- Where the right form is the one with *no* long vowel but the prepared form has one, put `°` after it: `hoc°`, `solum°`.
- Correct a slip as `{printed=corrected}`, the left side the prepared word or words (macrons optional), the right side with its macrons: `{scelerari=scelerātī}`, `{qui cum=quīcum}`. Also use this for a spelling the preparation got wrong.
- Never write `‹›`. Never add, drop or move a word otherwise: a script compares every word and refuses the section. A word that has to go (*à à carceris*) is `{à à=ā}`.

## Punctuation, capitals, layout

`docs/style-rules.md` 2.1–2.7. In short: modern critical practice, marks by the syntax. The printer's colons and semicolons mostly become commas, semicolons or full stops; **he puts a comma between almost any two phrases, and most of those go** (no comma between subject and verb, verb and object, or before a phrase); long periods are split at their main joints where the grammar allows. Parentheses stay round a real aside. For this book:
- **Quotation marks** “…” for direct speech, ‘…’ inside it; always a colon before direct speech; *inquit* between commas, outside the marks. Indirect speech has none, however long.
- **`¶`** (space on each side) for a new paragraph inside a story: where a new story or the moral begins, at a clear turn, in dialogue at each change of speaker, and in a story over about 250 words. Never inside a sentence. Short stories need none.
- `⟨…⟩` round a quotation of another author or of Scripture that stands as his words, set in italics, without quotation marks; it may not cross a `¶`. A tag woven into the sentence stands plain. Verse set as verse: `⟦line / line⟧`. Name the source in a `% ` line if you know it, marked *from memory*.
- **Capitals**: sentence openings; names, peoples, places and their adjectives; *Deus, Chrīstus, Deīpara, Virgō* (Mary), *Spīritus Sānctus*; *Urbs* where it is Rome; *Dīvus, Sānctus* only before a name; *Societās Jēsū*, *Ōrātōrium* (the congregation); feasts and months, *Kalendæ*. The Jesuits' *Societās* standing alone keeps its capital; *congregātiō*, *sodālitās* and other bodies are lower case. **Lower case** for ranks, offices, orders of men and common nouns, however the print has them: *rēx, prīnceps, pontifex maximus, cardinālis, episcopus, sacerdōs, dominus, frāter, pater, religiōsus, monachus, ecclēsia, ædēs, missa, eucharistia, rēs pūblica, senātus*; *capuccīnus, franciscānus* and the like are lower case as common nouns of an order's member. *Dominus* capital only for God.
- **Abbreviations**: *Remp., Reip., Respub.* are written out, `{Remp=rempūblicam}`, without the stop. All others (*P., F., B., S., D., Io., Soc., Congr., Pont. Max., S. R. E., I. C., Kal.*) stay as printed with their stop, *Jō.* for *Io.*; capitals as printed.
- **A title** takes no full stop at the end and one capital at its start.

## The printer's slips (`!` lines)

*table* and *1645 mends* are misprints with the reading proposed: take them where they are clearly slips, by the smallest change. *1645* lines are differences of wording in the 1645 reprint, which the author did not revise: keep 1644 unless it cannot stand. *reader* lines are guesses from the sense. Where the 1644 word can stand, keep it and say so in a `% ` line. Where only the sense supports a correction, or both words can stand, decide, and say so in a `% ` line beginning **decide:**. A slip not listed: the same. Commas and stops need no `{…}`: just punctuate well.

## Finish

Work in stretches: write a few stories, append them, go on, so that nothing is lost if you are stopped. Run `python sources/rossi/edit/take.py <run>`: it lists every section whose words differ and every open choice you left untouched. Fix until it says `ok`. An open choice you confirm in its first form needs nothing: the script lists those only for you to look over once more. Then run `python sources/rossi/edit/view.py <run> --text`, which prints your text with every macron as it will stand (ignore the capitals there; `!!` lists words you marked quite differently from the preparation: check that none is only partly marked), read that through once for the endings, correct, and last run `python sources/rossi/edit/take.py <run> --write --quiet`. Launch no agents, commit nothing, write no other file. Report in under 200 words: stories done, slips corrected that need Nathan's eye, the calls you are least sure of, and passages that need a note.
