# Book 11 (L11): words and layout

State: 82 sections, 11,265 words. 0 homographs open, 0 words without a decision. Layout rows for all 82 sections. `propose --force` and
`check maffei L11` pass, with the real repository's current pipeline. The whole draft was
read through once after the layout. No page image was looked at.

## 1. Questions for the editor

### A change outside the two decision files
1. **`works/maffei/text/orig/L11.xml`, L11.79** (approved printed text): the print's *re / rum* is one word broken at the line end without a hyphen,
   transcribed as two words. Changed in this copy only: `in summa re` + line break + `<lb/>rum omnium` → `in summa re<lb break="no" rend="none"/>rum omnium`.
   Recommend accepting, after a look at the page. Without it the L11.79 rows do not match the draft.

The ablatives *Gōā, Sōsā, Malācā* and *cœnobium* need the pipeline as it now stands in the real repository (checked: its current code gives the same
draft as this copy). The pipeline in this folder is now that code; the older copy is in `L11/pipeline-own/`.

### Respellings not covered by an approved rule (each set, Gaffiot's headword)
- tentare, tentandam → temptāre, temptandam (7, 44); hyberna → hīberna (36); mœror, mœrentibus → mæror, mærentibus (48, 61); cœnum → cænum (55);
  quandocunque → quandōcumque (57); nequid → nē quid (73); assueta → adsuēta (17); fastigiatur → fastīgātur (73; Gaffiot fastīgō);
  collacrymantibus → conlacrimantibus (50); semiermi → sēmiermī (54).
- Kept: *ut pote* as two words (23; Gaffiot has utpotĕ, one word; joining two printed words is not something the forms file can do. Recommend utpote); *idipsum* one word (7, 20, 38) but *id ipsum* (16), each as printed;
  *aliquandiu*; *retulit, retulere, retulimus* with one t as books 1–3 (Gaffiot rettulī).

### Printer's slip corrected
- L11.59 matitimæ → maritimæ.

### Words where the dictionary's reading was wrong or two readings are open
- 24 *deseruere*: the draft had dēservēre (serviō); set dēseruēre (dēserō).
- 3 *insula excedere*: read as ablative, īnsulā.
- 5 *abscidit femur*: abscīdit (abscīdō, cut off), not abscidit (abscindō).
- 8 *majoribus … bolis*: bolīs, from Gaffiot's bolus ("throw", so a shot); Wiktionary's bōlus (lump, ball) would give bōlīs.
- 26 *deflorata … gratia*, 24 *fama … aucta*, 36 *custodia … commissa*, 9 *eversa Goga … custodia tradita*: read as ablatives absolute.
- 29 *in prætoria Nonnium accessit*: ablative, "Nonnius on his flagship".
- 63 *recidit*: recidit, present; Gaffiot's perfect is reccidī. After abierat a perfect would suit better: reccidit is the alternative.
- 32 *subsidit*: subsīdit, present. 78 *supervenit*: supervēnit, perfect.
- 21 *Docerem* and 11 *Melicus*: names, not docērem or mēlicus; both unmarked.
- 60 *Colanus Sabia*: a man's name, but the approved row colan (the town Colānum) marks it Colānus. Recommend asking whether the row should reach him.
- 28 *Ninarao … mandat*: dative of an unclear nominative, left Ninarao.
- 17 *Mandoo dynasta sollicitante* and 19 *e Mandoo regno*: Mandoō, ablative of Mandoum (21).
- -ānus marked on Galvānus, Goveānus, Zeilānus, Reixelānus, Betelānam, Scalabitānus, Zebitānus, Cambaiānīs, Silveriānīs, Botelliānā, Franciscānus.

### Layout calls that could go either way
- L11.3: edge: insula excedere: insula read as ablative ('leave the island'), so insulā
- L11.7: edge: cum speculatoriis navigiis missi: cum taken as the preposition, missi with sunt understood
- L11.30: edge: defunctum periculo … confidens: no comma, defunctum (se) with confidens
- L11.46: edge: “aquas vivas” could stand in quotation marks (a sailors' term); left plain, as appellant marks it
- L11.48: edge: quoad … efflavit: the subject passes to the son
- L11.51: edge: sed iisdem … dicuntur: the construction changes (culti, sed iisdem capita præcisa); left as Maffei's
- L11.82: edge: justa … exsequiæ … persolutæ: the participle agrees with the nearer subject
- Titles lowered as in books 1–3: prætor, quæstor, satrapæ, episcopus, sol, luna, prætoria (the ship). Rex, Regina, Sultanus, Septentrio, Oriens, Auster kept as printed.
- Speeches set apart: Silveria (43), the dying Christophorus and his mother (48).

## 2. New proper names with an unmarked stem
Identifications are from the text; those marked * are believed, not checked.
- **Portuguese:** Nonnius (Nuno da Cunha*, governor), Silveria (Jacobus and Antonius), Saldania, Deza, Botellius, Paiva, Cotinius (Lupus Sosa Cotinius, historian of the siege),
  Noronia (Garzias, governor), Albuquercius (also Joannes, bishop), Lupius Sosa, Tavora, Ferreria, Castrius, Galvanus (captain of Ternate), Goveanus/Govea, Petrejus, Castanosius
  (wrote the account of the Ethiopian war), Carvalialius, Gamma (Stephanus, Christophorus), Magalianes (gen. Magalianis: Magellan*).
- **Gujarat and India:** Badurius (Bahadur Shah*), Mamudius (his nephew), Tocan (Melicus), Saca, Mustafa, Sofar, Ninarao, Driacan, Madremalucus, Alucan, Jazius (Malik Ayaz*), Crementina
  (queen of Sanga), Miramudius (Humayun*), Tamberlanes, Mogores, Resbuti (Rajputs*), Patemarcar, Aloisius (son of Barbara).
- **Turks, Persians, Moluccas:** Hamedius (Nocoda), Mammalucus, Tamasus, Ismaeles, Reixelanus, Cazican, Cacizii (Muslim clerics), Aerius, Sabia, Celebii, Geilolii.
- **Ethiopia:** Gradaametes (Ahmad Gragn*), Barnagazius (Bahr Negash*, a title), Asnafasagar (Claudius), Elisabetha.
- **Places:** Dium, Bazainum, Damanum, Ciaulum, Betele, Goga, Cialis (acc. Cialem), Tanaha (Tanahensis), Bandora, Pate, Patane, Mangalor, Salsetanæ, Citor, Mandoum, Doceris (acc. Docerem), Varivenes,
  Dabulum, Couletes, Madaba, Rumæpolis, Madrafaba, Sanga, Ugentana, Gidda, Camaranum, Zebitum, Ternates, Reixelum, Philoteras, Alcocer, Suaquenum, Torum, Mazua, Abassia,
  Baroa, Zeila, Adel, Mangadafus, Ofala, Borba, Cambaia; the ships Dobriga and Callaica.

## 3. Paragraph splits
The longest paragraph is under 200 words.
- L11.5: ¶ before Post hæc (from the fight to the fleet). Paragraphs of 73 and 31 words
- L11.7: ¶ before Inde (the reconnaissance); edge: cum speculatoriis navigiis missi: cum taken as the preposition, missi with sunt understood. Paragraphs of 97 and 86 words
- L11.11: ¶ before Eadem pæne vastitas (the next year). Paragraphs of 83 and 123 words
- L11.14: excesserit. Puro → excesserit: puro (2.2, mirum explained); ¶ before Ad extremas munitiones (the second fight). Paragraphs of 81 and 112 words
- L11.15: ¶ before Circa idem tempus (Malacca). Paragraphs of 89 and 60 words
- L11.16: ¶ before Sosa (the attack). Paragraphs of 83 and 91 words
- L11.17: solita. itemque → solita; itemque (2.3, the list of duo hostes); ¶ before Duo tum (the enemies in the north). Paragraphs of 79 and 131 words
- L11.18: ¶ before Armorum telorumque (from the men to the arms). Paragraphs of 86 and 99 words
- L11.21: ¶ before Ibi (at Diu). Paragraphs of 87 and 78 words
- L11.26: ¶ before Ita non modo purgatus (the reward). Paragraphs of 148 and 43 words
- L11.27: ¶ before Eodem tempore (Cochin). Paragraphs of 27 and 82 words
- L11.32: ¶ before Interea (from the rescue to the King's end). Paragraphs of 52 and 131 words
- L11.39: ¶ before Relicta (the enemy in the town). Paragraphs of 81 and 74 words
- L11.41: ¶ before Ab Zebito Adenum (Aden). Paragraphs of 72 and 143 words
- L11.42: instructi. dextrum → instructi: dextrum (2.2, the order of the fleet listed); ¶ before Interea (at Diu). Paragraphs of 70 and 85 words
- L11.43: ¶ around the speech (2.6, 2.7). Paragraphs of 18, 105 and 8 words
- L11.44: ¶ before At Solimanus (the first assault). Paragraphs of 65 and 57 words
- L11.45: ¶ before Eodem fere tempore (Alucan's withdrawal). Paragraphs of 64 and 70 words
- L11.48: the two speeches set apart (2.6, 2.7); edge: quoad … efflavit: the subject passes to the son. Paragraphs of 82, 42, 13, 57 and 30 words
- L11.50: ¶ before Inter eam inruptionem (the standard). Paragraphs of 49 and 138 words
- L11.52: extrema ventum erat. una → erat: una (2.2, the explanation); ¶ before Verum atrocissima (the last assault). Paragraphs of 54 and 99 words
- L11.53: ¶ before Inter hæc (the relief and the Turks' flight). Paragraphs of 46 and 105 words
- L11.56: ¶ before Vincentio etiam (the story). Paragraphs of 65 and 93 words
- L11.57: leges. Uti → leges: uti (2.2, the terms); ¶ before Noronia and before Pax (the treaty). Paragraphs of 34, 80 and 42 words
- L11.60: ¶ before Horum precibus (the edict). Paragraphs of 79 and 70 words
- L11.66: dissererent, multo → dissererent: multo (2.2, reported speech announced by ita); ¶ before Ea superstitione objecta (the outcome). Paragraphs of 95 and 48 words
- L11.69: ¶ before Hæc Abassini (the decision). Paragraphs of 51 and 69 words
- L11.70: ¶ before Ab jugo degressi (at Baroa). Paragraphs of 91 and 36 words
- L11.72: ¶ before Mox (the council). Paragraphs of 57 and 100 words
- L11.74: ¶ before Regina (her train). Paragraphs of 59 and 93 words
- L11.77: ¶ before Ubi propius ventum est (the battle). Paragraphs of 47 and 110 words
- L11.78: accepit. neque → accepit; neque (2.3); ¶ before Nec Lusitani (the winter camps). Paragraphs of 97 and 101 words
- L11.79: re rum joined (the print breaks the word at the line end without a hyphen); ¶ before In Reginæ tentorio (the tent). Paragraphs of 98 and 53 words
- L11.80: ¶ before Ad tabernaculum (his death). Paragraphs of 72 and 93 words
- L11.81: ¶ before Contracto certamine (the last battle). Paragraphs of 82 and 68 words
- L11.82: ¶ before Neque ita multo post (the dead and the survivors); edge: justa … exsequiæ … persolutæ: the participle agrees with the nearer subject. Paragraphs of 103 and 49 words

## 4. Not finished or not checked
- No page image, and no other printing, was consulted. The broken word in L11.79 rests on the transcription alone.
- Names were not compared with books 4–10, which other sessions are editing: spellings and marks of names shared with them need one pass across the books.
- No notes drafted, no places added to `data/places.tsv`.
- To carry over: the L11 rows of `maffei.forms.tsv` and `maffei.layout.tsv`, and the L11.79 change to the printed text. Work files: `L11/c1–c6.txt`, `unk.txt`, `extra.py`, `lay1–lay6.txt`.
