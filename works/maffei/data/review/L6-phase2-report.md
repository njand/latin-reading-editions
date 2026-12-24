# L6 (book 6): words and layout

Parts 1 and 2 are done for all 48 sections. `propose --force` and `check maffei L6` pass with 0 homographs; 1602 rows for L6 in `maffei.forms.tsv`, 48 in
`maffei.layout.tsv`. The 87 pipeline tests pass. The resulting draft (`works/maffei/text/draft/L6.xml`) was read through once after the layout.

## 0. Two small pipeline fixes made in this copy: port them or L6 comes out wrong

Originals: `L6/macrons-before.py`, `L6/propose-before.py`. The rows alone do not give the right text without them.
- `pipeline/macrons.py`, `ligatures`: *introeunt* (44) came out *intrœunt*, and *cœnobiticam* (36) *coenobiticam*. The pattern now keeps intro- apart and lets coenob- take œ.
- `pipeline/propose.py`, `apply_stems`: the row `malaca → malāca` covers the whole word and wiped out a decided ablative (46 *Malācā* came out *Malāca*). A long last vowel is now kept
  when the row is as long as the word. The same fault would hit an ablative *Gōā*.
- `check` passes on L1–L3 with both changes. I did not re-propose L1–L3 to compare them word by word.

## 1. Questions, with my recommendation

**Respellings not covered by a rule (all applied in the draft)**
- 8 *cupedia* → *cuppēdia*; 8 *diuersoriis* → *dēversōriīs* (rules exist for -ium, -io); 9, 24 *baltheum, baltheo* → *balteum, balteō*; 14 *arctas* → *artās* (rules exist for arctum, arcta).
- 16 *Fœneratores* → *fēnerātōrēs*; 17 *vtrunque* → *utrumque*; 42 *nonnunquam* → *nōnnumquam*; 42 *comessantis* → *cōmissantis*; 38 *thura* → *tūra* (Gaffiot tūs; thūs also listed).
- 27 *adsuetudinem*, as printed; 19, 37 *assuetos* → *adsuētōs* (rule assuetus). 7 *læuigata* → *lēvigāta*, 14 *lęui* → *lēvī* (Gaffiot lēvis, smooth).
- 27 *delinitis* → *dēlīnītīs*, 39 *delinimentis* → *dēlīnīmentīs*: Gaffiot has dēlīniō; dēlīnīmentum is formed from it, not looked up successfully.
- 9 *acupingunt* → *acū pingunt* and 40 *quamoptimis* → *quam optimīs*, each printed as one word. Recommend two words.
- 16 *ut pote* kept as two words. Gaffiot has *utpote*. The tools cannot join two printed words in a forms row. Recommend *utpote*.
- 19 *verriculis* kept (drag-nets): the draft's rule had turned it into *vericulīs* (small spits).

**Printer's slips and doubtful words**
- 22 *munenere* → *mūnere* (the syllable set twice).
- 11 *petoristæ* → *petauristæ* (tumblers). The transcription summary says the other three printings also have *petoristæ*, so it may be Maffei's own spelling. Recommend *petauristæ* with a note.
- 23, 24 *Luitisius*: the draft's u/v rule gave *Lvitisius*; I set *Luitisius*. Recommend it.

**Two readings of the sense**
- 10 *decōris ac fōrmæ laudem*: from decor (beauty). Books 1–3 have *decoris* twice, from decus. Recommend *decōris*; likewise 3 *mīrō colōrum decōre*.
- 2 *Mēdica citreaque … māla*: Mēdica as "Median" with a capital (citrons). The print has lower case. Not in the tool's options; my reading.
- 2 *fīcūsque*: accusative plural, taken as fourth declension.
- 44 *cum quīnā ex intervallīs adōrātiōne*: "with a fivefold obeisance at intervals", ablative.
- 40 *diīs mānibus*: the Manes. Lower case; a capital (*Mānibus*) is possible.
- 31 *āctīs* (deeds). The *actīs* of books 1–3 is another use (*in fugam actīs*), marked short there; *ācta* already stands once in books 1–3. Gaffiot has *āctum*. Worth a look in the settled text.
- 12 *caro* (nominative, short o): not among the tool's options (*cārō, carō*).
- 15 *plateās*: Gaffiot plătĕa; the tool also offers *platēās*.

**Layout calls**
- Lowered: *deus* and *dii* of heathen gods, *sol*, *luna*, *prætor*, *imperator* (Vespasianus), *comites, duces, marchiones, barones*. 41 *lunæ* is a deity there, so a capital is possible.
- Kept as printed: *Rex*, and the Chinese titles *Loytiæ, Tutan, Ponchasius, Anchasius, Aitan, Luitisius, Hoxiones, Mandarinum*.
- Quotation marks on words named: “martās”, “sabellinās” (9), “Li”, “Pù”, “ychan” (15), “juncōs”, “Lanteās”, “Banconēs” (17), “Valē” (40). *Pù* keeps the printed accent. *Chia*, *Hoxiones* and *Mandarinum* are not in quotation marks.
- 14 *sermo. Latinæ … respondet. vulgo* made one sentence; 12 *viri. ac matronæ* → *virī; ac mātrōnæ*.
- 48 *Lusitani … circumsessi* is left without a verb before *sæva tempestas*; kept as printed.
- The other close calls are marked `edge:` in the rows (2, 9, 14–17, 27, 35, 36, 41, 48).

## 2. New names and foreign words without marks on the stem

- Places: *Cina* (China, the common name; *Sina* is Maffei's own), *Cantonia, Canton* (the province and city), *Cantonii* (its magistrates), *Tamum* (the island off Canton where Andrade anchored).
- People: *Fernandus Andradius* (Fernão Peres de Andrade), *Barrius* (João de Barros). *Osōrius* takes the existing stem row. The identifications are from general knowledge, not checked in a source.
- Chinese offices: *Tutan* (governor of a province), *Ponchasius* (revenue), *Anchasius* (justice), *Aitan*, gen. *Aitanis*, dat. *Aitanī* (war and fleet), *Luitisius* (the commander under him), *Loytiæ* (the graduates and mandarins), *Hoxiones* (priests), *Mandarinum* (the officials' language).
- Other: *Japoniī; Li, Pù, ychan* (measures); *Lanteæ, Bancones* (oared ships); *martæ, sabellinæ* (marten, sable); *Chia* (tea); *cafura* (camphor); *moscus* (musk).
- No source marks *subcernitur, pictilem, circumfovent* in the tool's list, though their marks need nothing added. *cœnobīticam, gesticulātōriās, encausticēn, cacodæmonēs* are marked from related words or by ending; no source seen has these forms.

## 3. Paragraph splits

3 (Dēnique nihil), 9 (Prīmāriī; Vestīmenta), 12 (Cibōs), 13 (Opificum), 15 (Itinerum), 16 (Suārum), 18 (Sunt, quī), 19 (Capiendī), 22 (Porrō ex Loytiārum), 31 (Dē omnī statū), 36 (Quī sapientiōrēs),
39 (Tum vērō), 40 (Quīndecim), 41 (Huic dē superīs), 46 (Ē Sīnārum prōvinciīs; Ibi Fernandus), 48 (Hunc maximē). None over 250 words.

## 4. Not finished or not checked

- No page image was opened; every reading rests on `text/orig/L6.xml` and the transcription summary.
- Words with a single dictionary reading were read through in context but not looked up one by one.
- The final read-through was by the same reader who made the calls, so a separate proofread is still needed.
