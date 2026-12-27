# Editing Rougemont: the reader's instructions (phase 2)

You turn the printed text of a Neo-Latin history (Louvain 1673) into a reading text with full macrons and modern punctuation. The words are the author's: you choose the vowel lengths, set the punctuation, capitals, quotation marks and paragraphs, and correct the printer's slips. Work section by section, reading for the sense: every choice is made in its own context.

Read this file and `docs/style-rules.md` first. Nothing else is needed.

## What you get

`sources/rougemont/edit/in/<run>.txt`: each section as `## Hist.N`, then the prepared text on one line, then lines beginning `!` (slips already found: weigh each).

- Spelling is already normalized (Gaffiot 2016) and macrons are set where the evidence agrees.
- `Chīna‹Chīnā›`: a choice still open. The form first shown is the one with the **short** ending where the choice lies there, not the likelier one; in `‹…›` stand the others. **Decide every one from the syntax.** The printer marks many ablatives with *â*, and those are already long, but he leaves many unmarked (*ex muliere Sinica*, *in China*).
- The forms without `‹…›` are mostly right, **not always**: watch *-a/-ā*, *-is/-īs*, *-us/-ūs*, *-ere/-ēre*, *hic/hīc*, *hoc/hōc*, *quo/quō*, *venit/vēnit*, *legit/lēgit*, *fugit/fūgit*, *eo/eō*, *solum/sōlum*, *una/ūnā*, *quoque/quōque*, *uti/utī* (*utī* "as"; *ūtī* "to use"), adverbs in *-ē* and *-ō*, adjectives in *-is* and *-īs* (accusative plural).
- `⁅…⁆`: Chinese words. Copy them exactly, brackets included, and leave their accents alone.
- `¶`: the printer's paragraph inside a section, if any.

## What you write

`sources/rougemont/edit/out/<run>.txt`: the same sections in order, `## Hist.N`, then the edited text on **one line** (no blank line inside a section), then optional lines beginning `% ` (your notes: an uncertain call, a passage you could not construe, a name or thing that needs a note).

In the text:
- Write a word **without macrons where the prepared form (the one first shown) is right**.
- Write it **with its macrons, all of them, where you change it**, also when you choose a form out of `‹…›`: `Chīnā`. So a plain `Chīna` or `China` at an open choice means the short ending, and every long ending there has to be written out.
- Where the right form is the one with *no* long vowel but the prepared form has one, or simply where your form has no macron at all and differs, put `°` after it: `hoc°`, `aqua°`.
- Correct a slip as `{printed=corrected}`, the left side the prepared word or words (macrons optional), the right side with its macrons: `{noluit=voluit}`, `{Christiana=rē Chrīstiānā}`, `{per humanis=perhūmānīs}`. Also use this for a spelling the preparation got wrong.
- Never write `‹›`. Never add, drop or move a word otherwise: a script compares every word and refuses the section.

## Punctuation, capitals, layout

`docs/style-rules.md` 2.1–2.7. In short: modern critical practice, marks by the syntax. The printer's colons and semicolons mostly become commas, semicolons or full stops; long periods are split at their main joints where the grammar allows. Parentheses stay round a real aside. A word or two of guidance for this book:
- **Quotation marks** “…” for direct speech, ‘…’ inside it; *inquit* between commas, outside the marks. Indirect speech has none. A speech, letter or edict quoted at length stands in a paragraph of its own.
- **`¶`** (space on each side) for a new paragraph inside a section: at a clear turn, in dialogue at each change of speaker, and in a section over about 250 words. Never inside a sentence. Short sections need none.
- `⟨…⟩` round a quotation of another author or of Scripture, set in italics, without quotation marks. Verse: `⟦line / line⟧`.
- **Capitals**: sentence openings; names, peoples, places and their adjectives (*Tartarī, Sīnæ, Sīnēnsis, Pekīnēnsis, Chrīstiānus*); *Deus, Chrīstus, Deī Mātris*; *Societās* (the Jesuits) and *Societās Jēsū*; *Euangelium*; months, *Kalendæ, Īdūs, Nōnæ*. **Lower case** for ranks, offices, institutions and common nouns, however the print has them: *rēx, imperātor, prīnceps, prōrēx, rēgulus, optimātēs, quattuorvirī, colāus, mandarīnus, bonzius, præfectus, lēgātus; prōvincia, urbs, aula, metropolis, tribūnal, concilium, regnum, imperium; pater, patrēs, sociī, sacerdōs, neophytus, ethnicus; lēx Chrīstiāna, religiō, sacrāmentum*. *P.* (pater) stays an abbreviation with its stop. *Taimingus/Taiminga* and personal names capital.
- Chinese names in roman type (*Xun-chi, Zum-te, Lum-vu, Hum-quam*) take no macrons; where the preparation gives one, write the part with `°`.
- One form for a name: *Suncovamus, Magalhānius, Buglius, Trigaultius, Quesingus, Chinchilungus* (respelling already done where needed); keep *Magalhanes* where it is printed.

- **The pattern set by run r01** (§§1–27; read `sources/rougemont/edit/out/r01.txt`, sections 4, 8 and 20, as the model): *vocative* titles in speech lower case; *cælum, nūmen, austrālis, boreālis* lower case; speech as “Vāde,” inquit, “ac …”; *Kalendæ* capital; *Fokiēnsis, Tartaricus* capital; a title or office before a name lower case.

## The errata and slips (`!` lines)

*The book's own errata* are the author's side's corrections: take them unless the sense plainly forbids. The readers' and the Portuguese check's suggestions: correct what is clearly a slip, by the smallest change; where the printed word can stand, keep it and say so in a `%` line. Commas and stops need no `{…}`: just punctuate well.

## Finish

Run `python sources/rougemont/edit/take.py <run>` (with `PYTHONUTF8=1`): it lists every section whose words differ and every open choice you left untouched. Fix until it says `ok`. An open choice you confirm in its first form needs nothing: the script lists those only for you to look over once more. Then read your text through once more for the endings only. Report in under 200 words: sections done, the calls you are least sure of, slips you found that were not in the `!` lines, and passages that need a note.
