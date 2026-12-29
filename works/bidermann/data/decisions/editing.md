# Editing Bidermann's tales: the reader's instructions (phase 2)

You turn the printed text of a Neo-Latin tale (Lucerne 1642) into a reading text with full macrons and modern punctuation. The words are the author's: you choose the vowel lengths, set the punctuation, capitals, quotation marks and paragraphs, and correct the printer's slips. Work section by section, reading for the sense: every choice is made in its own context.

Read this file and `docs/style-rules.md` first, then the check reports named in your launch message (the parts *Munich 1654* and *For the reading text*). Work from the repo root with `PYTHONUTF8=1`.

## What you get

`sources/bidermann/edit/in/<run>.txt`: for each section its title as `## II2.20t`, then its text as `## II2.20`, each on one line.

- Spelling is already normalized (Gaffiot 2016) and macrons are set where the evidence agrees.
- `magna‹magnā›`: a choice still open. The form first shown is the one with the **short** ending where the choice lies there, not the likelier one; in `‹…›` stand the others. **Decide every one from the syntax.**
- `Bertulfus¿`: no source marks this word. Give its macrons if you can support them (Latin ending, a related word, `python -m pipeline latin macron WORD`); otherwise leave the stem bare. Leave the `¿` out of your text. Names: *Bertulfus, Ansberta, Eberhardus* and their like take no macron in the stem, but do in the endings (*Bertulfō*).
- The forms without `‹…›` are mostly right, **not always**: watch *-a/-ā*, *-is/-īs*, *-us/-ūs*, *-ere/-ēre*, *hic/hīc*, *hoc/hōc*, *quo/quō*, *venit/vēnit*, *legit/lēgit*, *fugit/fūgit*, *eo/eō*, *solum/sōlum*, *una/ūnā*, *quoque/quōque*, *uti/utī* (*utī* "as"; *ūtī* "to use"), adverbs in *-ē* and *-ō*, adjectives in *-is* and *-īs* (accusative plural).
- `¶`: the printer's paragraph inside a section, if any.

## What you write

`sources/bidermann/edit/out/<run>.txt`: the same sections in order, `## II2.20`, then the edited text on **one line** (no blank line inside a section), then optional lines beginning `% ` (your notes: an uncertain call, a passage you could not construe, a name or thing that needs a note).

In the text:
- Write a word **without macrons where the prepared form (the one first shown) is right**.
- Write it **with its macrons, all of them, where you change it**, also when you choose a form out of `‹…›`: `Chīnā`. So a plain `Chīna` or `China` at an open choice means the short ending, and every long ending there has to be written out.
- Where the right form is the one with *no* long vowel but the prepared form has one, or simply where your form has no macron at all and differs, put `°` after it: `hoc°`, `aqua°`.
- Correct a slip as `{printed=corrected}`, the left side the prepared word or words (macrons optional), the right side with its macrons: `{passum=pessum}`, `{poetatarum=poētārum}`, `{ab latrari=adlātrārī}`. Also use this for a spelling the preparation got wrong.
- Never write `‹›`. Never add, drop or move a word otherwise: a script compares every word and refuses the section.

## Punctuation, capitals, layout

`docs/style-rules.md` 2.1–2.7. In short: modern critical practice, marks by the syntax. The printer's colons and semicolons mostly become commas, semicolons or full stops; long periods are split at their main joints where the grammar allows. Parentheses stay round a real aside. For this book:
- **Quotation marks** “…” for direct speech, ‘…’ inside it; a colon before direct speech; *inquit* between commas, outside the marks. Indirect speech has none, however long (Bidermann uses it a great deal, and prints some of it in italics: decide from the syntax).
- **`¶`** (space on each side) for a new paragraph inside a section: at a clear turn, in dialogue at each change of speaker, and in a section over about 250 words. Never inside a sentence. Short sections need none.
- `⟨…⟩` round a quotation of another author that stands as his words, set in italics, without quotation marks. A tag woven into the sentence stands plain. Verse set as verse: `⟦line / line⟧`.
- **Capitals**: sentence openings; names, peoples, places and their adjectives; *Deus, Dīvus* before a name; months, *Kalendæ*. **Lower case** for ranks, offices, kin, animals and common nouns, however the print has them: *rēx, prīnceps, cīvitās, dominus, vīllicus, dracō, canis, equus, vulpēs, uxor, regiō, salūs*. A capital printed only for emphasis or in small capitals is lowered.
- A title takes no full stop at the end and one capital at its start: `Bertulfī respōnsiō`.
- One form for a name: *Bertulfus* throughout (also where the print has *Bertholdus, Bertolfus*).

## The printer's slips

The check reports list the proposed corrections with their ground. Take those that are clearly slips, by the smallest change; where the 1642 word can stand, keep it and say so in a `% ` line. Where only the sense supports a correction, or both words can stand, decide, and say so in a `% ` line beginning **decide:**. Commas and stops need no `{…}`: just punctuate well.

## Finish

Run `python sources/bidermann/edit/take.py <run>`: it lists every section whose words differ and every open choice you left untouched. Fix until it says `ok`. An open choice you confirm in its first form needs nothing: the script lists those only for you to look over once more. Then read your text through once more for the endings only, run it again, and last run `python sources/bidermann/edit/take.py <run> --write --quiet`. Launch no agents, commit nothing, write no other file. Report in under 200 words: sections done, slips corrected that need Nathan's eye, the calls you are least sure of, and passages that need a note.
