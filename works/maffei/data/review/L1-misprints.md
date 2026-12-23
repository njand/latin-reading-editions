# Maffei book 1: the printer's slips, and the notes they need (proposals)

`HUMAN.md` decided 6 (M5): each slip of the printer that the reading text corrects is proposed with its evidence
and, once accepted, noted in one fixed formula giving the printed form (*Ed. 1588: quotamnis.*). The printed text
(`text/orig/L1.xml`) keeps every slip as printed. Here: the corrections (as forms lines, which `propose` already
applies), the doubts that turned out not to be slips, and the notes mechanism the corrections need (item 14: new
code). Each item has Apply lines and a Decision line.

**Evidence used** (2026-12-22):
- **Florence 1588**, the base: every word below was read on its page image at the gate 1 reading
  (`L1-transcription.md`, "Wording the page prints against the sense", each at 2x or more), or in the read lines'
  doubts (`data/witnesses/read/L1/n0022.doubts.tsv`).
- **The other printings' OCR** (the cached MDZ hOCR of Cologne 1589, Venice 1589 and Antwerp 1605, the phase 1
  voters), at the same passage. These are OCR readings, not page images, unless the item says the image was seen.
  Where an OCR reading would be easy to mistake, the image was read.
- **MDZ's search within Cologne 1589** (bsb10143392) where its cached pages did not reach the passage.

## Corrections (slips against the sense)

| # | Copy | Printed | Reading text | The other printings | Note |
|---|---|---|---|---|---|
| 1 | L1.2#1 | *euchi* | *ēvehī* | Cologne *euchi* (**image seen**: the same slip, plainly *c*); Antwerp OCR *euchi* | *Ed. 1588: euchi.* |
| 2 | L1.4#1 | *Guius* | *Cujus* | Cologne OCR *Cuius* | *Ed. 1588: Guius.* |
| 3 | L1.8#1 | *Occano* | *Ōceanō* | Cologne, Venice, Antwerp OCR *Oceano* | *Ed. 1588: Occano.* |
| 4 | L1.29#1 | *Crucę* | *Cruce* | Venice OCR *cruce*, Antwerp *Cruce* | *Ed. 1588: Crucę.* |
| 5 | L1.31#1 | *quod* (an *a* added in ink in the archive.org copy) | *quoad* | Cologne, Venice, Antwerp *quoad* (the read lines' doubts) | *Ed. 1588: quod.* |
| 6 | L1.39#1 | *iurę* | *jūre* | Venice OCR *iure*, Antwerp *iu-re* | *Ed. 1588: iurę.* |
| 7 | L1.44#1 | *inueruallo* | *intervallō* | Cologne search: *interuallo* on canvas 23, the page of *Barptolemæus Diazius* | *Ed. 1588: inueruallo.* |
| 8 | L1.47#1 | *quotamnis* | *quotannīs* | Cologne OCR *quotan-nis* | *Ed. 1588: quotamnis.* |
| 9 | L1.51#1 | *luoctuosa* | *lūctuōsa* | Cologne, Venice, Antwerp OCR *luctuosa* | *Ed. 1588: luoctuosa.* |
| 10 | L1.62#1 | *concentum* | *concentū* | Cologne, Antwerp OCR *concentu* | *Ed. 1588: concentum.* |
| 11 | L1.63#1 | *parno* | *parvō* | Cologne, Venice OCR *paruo* | *Ed. 1588: parno.* |

Why each is against the sense: *euchi*, *Guius*, *Occano*, *inueruallo*, *quotamnis*, *luoctuosa*, *parno* are no
Latin words; *Crucę* and *iurę* are ablatives (*prælātā Cruce*, *jūre beneficiāriō*) with a printer's *ę*; *quod
licet fruātur* wants *quoad* ("as far as he may enjoy"); *cum fictā grātulātiōne et concentum* wants the ablative
after *cum*. Quantities: Gaffiot *ēvĕhō*, *cŭjus*, *Ōcĕănus*, *quŏăd*, *jūrĕ*, *lūctŭōsus*, *concentŭs, ūs*,
*parvus*; *intervallō* as the draft has it elsewhere in book 1; *quotannīs* as the lookup gives it
(Morpheus, Wiktionary; Gaffiot leaves the ending unmarked).

**Apply** (with item 14, so no correction stands without its note): append to
`works/maffei/data/decisions/maffei.forms.tsv`:
```
L1.2#1	euchi	ēvehī	printer's slip for euehi (L1-misprints.md 1)
L1.4#1	Guius	Cujus	printer's slip for Cuius (L1-misprints.md 2)
L1.8#1	Occano	Ōceanō	printer's slip for Oceano (L1-misprints.md 3)
L1.29#1	Crucę	Cruce	printer's slip for Cruce; abl. with prælata (L1-misprints.md 4)
L1.31#1	quod	quoad	printer's slip for quoad, as the other printings (L1-misprints.md 5)
L1.39#1	iurę	jūre	printer's slip for iure; abl. with beneficiario (L1-misprints.md 6)
L1.44#1	inueruallo	intervallō	printer's slip for interuallo (L1-misprints.md 7)
L1.47#1	quotamnis	quotannīs	printer's slip for quotannis (L1-misprints.md 8)
L1.51#1	luoctuosa	lūctuōsa	printer's slip for luctuosa (L1-misprints.md 9)
L1.62#1	concentum	concentū	printer's slip for concentu; abl. with cum (L1-misprints.md 10)
L1.63#1	parno	parvō	printer's slip for paruo; abl. with filio (L1-misprints.md 11)
```
and to `works/maffei/data/decisions/maffei.notes.tsv` (item 14) one row each, the note after the corrected word:
`L1.2#1	ēvehī	Ed. 1588: euchi.` … `L1.63#1	parvō	Ed. 1588: parno.` (the note column as in the table). Then
rerun propose: these eleven words change, with their notes, and nothing else (checked by diffing the draft).

**Decision:** Accepted (Nathan, 2026-12-22: "Accept as recommended"). Applied with item 14: the eleven forms lines appended (*Crucę* and *iurę* named by their respelled
forms *Crucæ*, *iuræ*, as the forms file matches words); the layout rows of the eleven sections corrected to the new
words (*euchi* → *evehi* and so on, each matched once in its row), since a row must have the draft's words;
`maffei.notes.tsv` written with the eleven notes, each on copy 1 of its word (checked: the only copy in its
section). Propose rerun: these eleven words and *Ichthyophagōs* (item 13) changed, nothing else (the draft
compared word by word, 15,847 words before and after), and the draft has the eleven notes, numbered 1–11.

## Doubts that are not slips (kept, no note)

12. **L1.44 *Barptolemæus*** (Bartolomeu Dias). The gate 1 list and M7 took it for a slip, to be corrected with a
    note. But every printing has it: Cologne OCR *Barptolemæus*, Venice *Barptolemeus*, Antwerp *Bar-ptolemæus*.
    So the form is not Florence's slip but the text's (the author's, or one his revised Cologne edition kept).
    **Proposal:** keep *Barptolemæus* in the reading text, unmarked (no source knows it), as Maffei's form under
    the one-form rule, and revisit if a later book prints the name otherwise. This reverses M7's "a misprinted name
    (*Barptolemæus*) is corrected with a note", which rested on the slip being Florence's.
    **Apply:** none (the draft already has *Barptolemæus*); `names.md` gets a line recording the call.
    **Decision:** Accepted (Nathan, 2026-12-22: "Accept as recommended"). *Barptolemæus* kept, unmarked; recorded in `names.md`.

13. **Smaller doubts, settled without a change** (recorded here so the gate need not reopen them):
    - L1.45 *Icthyophagos*: a period spelling (Cologne, Antwerp *Ithyophagos*), not a slip against the sense. The
      series' spelling takes Gaffiot's headword *Ichthyŏphăgī*. **Apply:** in `maffei.forms.tsv` replace the line
      `L1.45#1	Icthyophagos	Icthyophagōs	acc. pl.; Gaffiot Ichthyŏphăgī, Latin ending marked` with
      `L1.45#1	Icthyophagos	Ichthyophagōs	acc. pl.; Gaffiot's spelling Ichthyŏphăgī (period spelling, no note: L1-misprints.md 13)`.
    - L1.47 *omni spe sibi enitendum* (the layout reader asked whether *ope* was meant): Cologne OCR has *omni spe*
      too. Kept as printed; the sense ("with every hope") stands.
    - L1.61 *consultum fit* (the reader asked whether *sit* was meant): the page shows *fit* at 4x (gate 1 doubt),
      and Venice OCR has *fit*. Kept.
    - L1.55 *Coelio*: Antwerp and Venice OCR have *Cælio*. A spelling of the name, not a slip; the draft's *Cœliō*
      stands (the name occurs once in book 1).
    - L1.18 *nullidum*: settled in the layout pass as Gaffiot's *nūllusdum* (*nūllīdum*), not a slip.

    **Decision:** Accepted (Nathan, 2026-12-22: "Accept as recommended"). The *Ichthyophagōs* line replaced as above (and the L1.45 layout row's word with it);
the other four kept as printed, no change.

## 14. The notes mechanism (new code)

**The problem.** `propose` writes no notes: the draft has none, and the corrections above need theirs (as will the
identifying notes of M5, which come next).

**Proposal:**
- A new file `works/maffei/data/decisions/maffei.notes.tsv`, header `id	word	note`: `id` is `L1.12#2`, the word's
  copy in its section as the forms file counts it; `word` is the word as the draft has it (macrons included), to
  check the row lands where meant; `note` is the note's text, written as it will be printed.
- `propose` puts `<note place="foot" n="N">…</note>` (`docs/tei.md`) right after that word, before any
  punctuation that follows it (`brief.md`: "a one-line footnote after the word it explains"), numbering the notes
  1, 2, 3 … through the division.
- It refuses, like the forms and layout files: a row whose id matches no word, a row whose word is not the
  draft's word there, and two rows on one copy.
- The review files show each note in the Apply lines of its sentence, so `review check` covers them.
- Tests: a note lands after its word and before a comma; the numbering runs through a division; a row with the
  wrong word is refused.
- `check maffei L1` is run on the result; notes are allowed in the reading text (`docs/tei.md`), and if the check
  refuses them it gets the same change, with a test.

**Apply:** the code and tests above, then the rows of item 1–11's notes; propose rerun, the draft diffed.

**Open inside it, your call:** `brief.md` says notes write words out, not abbreviated, but M5's formula is
*Ed. 1588: …*. Either keep *Ed. 1588* (decided 6, short and fixed, defined once in the front matter) or write it out
(*Ēditiō annī 1588: …*). Recommended: keep *Ed. 1588*, as decided 6 has it; a formula defined once is not a word
the reader must parse.

**Decision:** Accepted (Nathan, 2026-12-22: "Accept as recommended"). *Ed. 1588* kept. Built: `propose.load_notes`, `apply_notes` (a token ("n", text, number)
that `text_of` writes as `<note place="foot" n="N">`); refusals for a row on no word, two rows on one copy and
a row whose word is not the draft's; tests `test_notes` and `test_note_on_another_word_is_refused` (75 pass).
`check maffei L1` ok with the notes in; every review file L1-01 … L1-21 0 failed, the notes in their Apply lines.
