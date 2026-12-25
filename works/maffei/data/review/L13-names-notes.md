# Maffei book 13: people, places, notes and quantities of names (proposals)

*Drafted 2026-12-24. Nothing here is applied.* W = the English Wikipedia article named, "pt" the Portuguese one; the pages cited were read through the public API 2026-12-24 (mostly their openings; coordinates from the same source).
"The tool" is `python -m pipeline latin macron`. What no page read shows is marked *unverified*.

**Five decisions.** If you take every recommendation, book 13 gets **7 footnotes** (4 on people, 1 on the date of an expedition, 1 on a word, 1 on a cannon), `places.tsv` gets **5 rows** and four more forms or sources, and **2 names** and one slip get marks.
It is drafted on the assumption that book 12's list (`L12-names-notes.md`) is taken: it has the notes on João de Castro (12.86) and Ibrahim Adil Shah (12.51), so there is none here.

**Order.** Apply the quantities (item 2) last, or change the words with them: a note's `word` must be the draft's. The one word of item 1 that item 2 would change is *Pataniō* → *Patāniō*.

## 1. The notes

| Copy | Word | Note | Who or what | Source |
|---|---|---|---|---|
| L13.3#1 | *Pataniō* | *Rēx gentis Pathan: fortasse Islam Shah Suri, 1545–1554.* | the king of the *Patanes*, the Pathans of northern India. Inferred: see below | https://en.wikipedia.org/wiki/Islam_Shah_Suri ; https://en.wikipedia.org/wiki/Sur_Empire ; https://en.wikipedia.org/wiki/Pathans_in_India |
| L13.8#1 | *Sepulvedæ* | *Lūsītānus nauarchus, obiit 1553.* | Manuel de Sousa Sepúlveda, once captain of Diu, of the famous shipwreck in Natal in 1552 | https://pt.wikipedia.org/wiki/Hist%C3%B3ria_Tr%C3%A1gico-Mar%C3%ADtima |
| L13.58#1 | *intergerīnōs* | *Id est intergerīvōs: parietēs inter ædēs commūnēs.* | the note asked for: see below | Lewis & Short, *intergerivus*, *intergeries* |
| L13.72#1 | *Arabicīs* | *Fortasse Tiro de Diu, nunc in mūsēō mīlitārī Olisīpōnēnsī.* | the great basilisk with Arabic inscriptions, cast in 1533. Inferred: see below | https://en.wikipedia.org/wiki/Tiro_de_Diu |
| L13.85#1 | *Nonniō* | *Lūsītānus mathēmaticus, 1502–1578.* | Pedro Nunes (*Petrus Nonius*) | https://en.wikipedia.org/wiki/Pedro_Nunes |
| L13.85#1 | *Lūdovīcī* | *Emmanuēlis rēgis fīlius, 1506–1555.* | the infante Luís, duke of Beja; worded as the note on *Alphōnsī* (10.47) | https://en.wikipedia.org/wiki/Lu%C3%ADs_of_Portugal,_Duke_of_Beja |
| L13.85#1 | *Cæsaris* | *Carolī V (L1.43), annō 1535.* | Charles V's conquest of Tunis; Maffei names neither him nor the year here | https://en.wikipedia.org/wiki/Conquest_of_Tunis_(1535) |

- *Pataniō*: the least certain. "Pathan" is the Indian word for a Pashtun (W "Pathans in India"), and in 1546 northern India was ruled by the Afghan Sur dynasty, which had driven out the Mughals (W "Sur Empire"). That fits a rich and rival king next to Gujarat, now that the
  *Mogor* no longer threatens (13.8). Islam Shah reigned from 27 May 1545 to 1554. No page read says that the Portuguese *Patanes* were he and his people. Not the *Patanīs* of 7.27 (Patani in Siam), nor the town *Patane* (11.11, 13.78).
- *Sepulvedæ*: the page has him in India from 1534, captain of Diu, and gone into the bush after burying his wife and children in January 1553. He is the *Emmanuēl Sōsa* of 13.19 too.
- *intergerīnōs*: no dictionary consulted has *intergerinus* (the tool, Lewis & Short, the Neo-Latin Lexicon), and a search of the Latin Library finds no form of it. Lewis & Short have *intergĕrīvus*, "that is placed between", as a noun "a partition, party-wall" (Pliny 13.82, 35.173; 11.23 of the bees' wax walls),
  and *intergeries*, "a partition, party-wall". The tool gives *intergerīvus*, so the long *ī* of the draft agrees. A turned letter (*u* for *n*) could make one word of the other, but the printed text reads *intergerinos*, and the OCR of Antwerp 1605 (image 454) has *intergerinos* as well. So the note explains, and nothing is corrected.
  The sense fits: holes through the walls between houses, so that men could pass under cover.
- *Arabicīs*: Maffei saw in the Lisbon arsenal one gun of the 35 taken in 1546, "marked with Arabic letters, of rough work, but unusual size". The page has a basilisk in one piece, without ornament except Arabic inscriptions, sent from Diu to Lisbon and now in the military museum there. But it ties
  the gun to the siege of **1538**, not to 1546. Hence *fortasse*. If you want only what is certain, leave this one out.

**Apply:** append to `data/decisions/maffei.notes.tsv`:
```
L13.3#1	Pataniō	Rēx gentis Pathan: fortasse Islam Shah Suri, 1545–1554.
L13.8#1	Sepulvedæ	Lūsītānus nauarchus, obiit 1553.
L13.58#1	intergerīnōs	Id est intergerīvōs: parietēs inter ædēs commūnēs.
L13.72#1	Arabicīs	Fortasse Tiro de Diu, nunc in mūsēō mīlitārī Olisīpōnēnsī.
L13.85#1	Nonniō	Lūsītānus mathēmaticus, 1502–1578.
L13.85#1	Lūdovīcī	Emmanuēlis rēgis fīlius, 1506–1555.
L13.85#1	Cæsaris	Carolī V (L1.43), annō 1535.
```

**Decision:** (open)

## 2. Quantities of names no source marks

The rule is root `HUMAN.md` decided 18: (1) the source language's own length; (2) Latin tendencies; (3) modern stress on the Latin penult; else unmarked. The tool knows none of these forms.

| Name | Copies | Proposed | Step | Evidence | Confidence |
|---|---:|---|---|---|---|
| *Patanius* | 3 | *Patānius* | 1 | W "Pathaan (film)", in the search result: Hindi [pəʈʰaːn]. Holds only if the king is a Pathan (item 1) | medium |
| *Marganum* | 1 | *Margānum* | 3 | W "Margao": Portuguese *Margão*, [mɐɾɡɐ̃ũ], stressed on the syllable that is the Latin penult | medium |

One slip against book 5: *Antōnius Persona* (13.82) should be *Persōna*, as *Alphōnsō Persōnā* in 5.30 (accepted), the same family name.

**Left unmarked.** *Barocum* (W "Bharuch": [bʰəɾutʃ], short), *Reinelum* (as *Rainelum* in book 10's list), *Sepulveda* (stressed on the *u*, which is closed). Penult before a vowel, so nothing to settle: *Pheus*, *Lacteus*, *Casalius*, *Ataidius*, *Bermudius*, *Frerius*, *Carriagius*, *Passanius*, *Carvallius*; penult closed: *Camigna*.
*Rumecān*, *Jusarcān* and *Celabatecān* are already approved (`L12-L16-words.md`), and *Agacīnum* has its row.

**Apply:** set in `data/decisions/maffei.forms.tsv`: `L13.3#1 patanio Patāniō`; `L13.8#1 patanium Patānium`; `L13.9#1 patanius Patānius`; `L13.79#1 marganum Margānum`; `L13.82#1 persona Persōna`. (By copies, not by a row `patan` in `macrons.tsv`, which would touch *Patane* and *Patanī*.)

**Decision:** (open)

## 3. The places

Index only; no footnotes (`works/maffei/HUMAN.md` decided 11). "Inferred" is my identification, not the source's.

| Latin | First | Today | Status |
|---|---|---|---|
| *Patānius rēx* | L13.3 | Sur Empire (northern India) | inferred |
| *Barocum* | L13.76 | Bharuch | stated |
| *Margānum* | L13.79 | Margao | stated |
| *Agacīnum* (Goa) | L13.79 | Agassaim | stated |
| *Tūnēs* | L1.74 | Tunis | stated |

- **Rows that already stand, and what book 13 adds.**
  - `betele`: *Mortuōrum īnsula* (13.61) is the same island. The pt page says that after the slaughter of 1531 the *Ilha de Bete* was called "Ilha dos Mortos". Add the form *Mortuōrum* and that source. The bare form also stands in 6.40 (*Mortuōrum exsequiæ*), where it is no place.
  - `rainelum`: *Reinelum* (13.7), with *Surratum*, is the same town; add the form.
  - `patane`: *Patanem* (13.78), "Arabum colōniam", with *Patem* beside it as in 11.11; add the form. *Pate* has no row, since book 11's was uncertain; still open.
  - `bardesium`: *Bārdēsiānōs* (13.75) and `salsetagoa`: *Salsetānōs*, *Salsetānum*, *Salsetānam* (13.75, 79) are the districts of Goa; add the forms.
- *Agacīnum* near Goa is not the *Agacīnum* of 5.31 (Gresik) nor the *Agazinum* of 10.5 (Agashi). Maffei puts it "ad veteris Gōæ ruīnās": W "Gopakapattana" has the old port at Goa Velha (15.444, 73.881), with a road from Agassaim. No row for old Goa, whose form *Gōæ* is the city's.
- *Maurītānia* (13.53, and 1.9 on), *Āfrica*, *Asia* and *Eurōpa* have no rows in the settled books either.

**Apply:** append to `data/places.tsv`:
```
patanius	Patānius rēx	Patāniō Patānium Patānius	L13.3	Sur Empire (northern India)	India			region	inferred	https://en.wikipedia.org/wiki/Sur_Empire ; https://en.wikipedia.org/wiki/Pathans_in_India	Named by its king. By the name (Pathan) and the date.
barocum	Barocum	Barocum	L13.76	Bharuch	India	21.712	72.993	town	stated	https://en.wikipedia.org/wiki/Bharuch ; https://en.wikipedia.org/wiki/Gujarati%E2%80%93Portuguese_conflicts	Portuguese Baroche. The second article has its sack by Jorge de Meneses in 1547, which Maffei does not tell.
marganum	Margānum	Margānum	L13.79	Margao	India	15.2736	73.9581	town	stated	https://en.wikipedia.org/wiki/Margao	In Salcete, as Maffei says.
agacinumgoa	Agacīnum (Goa)	Agacīnō	L13.79	Agassaim	India	15.4264	73.8989	town	stated	https://en.wikipedia.org/wiki/Agassaim ; https://en.wikipedia.org/wiki/Gopakapattana	Beside the ruins of old Goa (Goa Velha). Not the Agacīnum of 5.31, in Java.
tunes	Tūnēs	Tūnētānum Tūnētānam	L1.74	Tunis	Tunisia	36.8064	10.1817	town	stated	https://en.wikipedia.org/wiki/Tunis ; https://en.wikipedia.org/wiki/Conquest_of_Tunis_(1535)	Named only in the adjective.
```
and add to the forms: `Mortuōrum` to `betele` (with the source https://pt.wikipedia.org/wiki/Conflitos_Luso-Guzerates ), `Reinelum` to `rainelum`, `Patanem` to `patane`, `Bārdēsiānōs` to `bardesium`, `Salsetānōs Salsetānum Salsetānam` to `salsetagoa`.

**Decision:** (open)

## 4. No note

- *Noted in an earlier book:* Sofar (10.9), Mamudius (11.37), Badurius (11.11), Solimanus (11.40), Garzias Noronia (11.55), Garzias Sala (7.42), Azedecan (4.52), Joannes III and cardinal Henricus (Ded.1), Charles V (1.43); in book 12's list: Castrius (12.86) and Idalcan (12.51). Xaverius is introduced in 12.11.
- *Maffei explains them, or no page with dates was found:* **Joannes Mascarenias**, captain of Diu (13.5; not the Petrus Mascarenia of books 9 and 12), Rumecan, Jusarcan, Hieronymus and Franciscus Menesius, Antonius and Ludovicus Sosa, Simon Pheus, Jacobus Lacteus, Fernandus Carvallius, Jacobus Gnaja,
  Antonius Passanius, Alvarus Acunia, Antonius Correa, Nicolaus Consalvus, Cosmus Paiva, Vasæus Fernandus, Eduardus Barbutus, Athanasius Frerius, Jacobus Almeida, Joannes Ataidius, Franciscus Silvius, Alvarus Camigna, Alvarus Gamma, Antonius Persona, Salvator Fernandus, Joannes Carriagius, Celabatecan, Jacobus Bermudius.
- *Dates found, but Maffei says who they are:* the governor's sons Fernandus (1528–1546, killed in 13.48) and Alvarus (1525–1577), in the genealogy of https://pt.wikipedia.org/wiki/Jo%C3%A3o_de_Castro . Antonius Casalius, the Franciscan (13.65), is there too, as guardian of São Francisco at Castro's deathbed, without dates.
- *Explained in the text:* the *basiliscī* (13.27), *successiōnēs* (13.88).

**Decision:** (open)

## 5. Questions

1. **The king of the *Patanes*** (13.3, 8, 9). Is an inferred identification with *fortasse* wanted? If not, the shorter `Rēx gentis Pathan.` still tells him from Patani and Patane. Recommended: the fuller note.
2. **The cannon (13.72).** The page's gun belongs to 1538. Recommended: keep the note with *fortasse*, since the inscription, the size, the plain work and Lisbon all agree.
3. **The day of the battle (13.65).** Maffei: 11 November, St Martin's. W "Siege of Diu (1546)" also has 11 November; W "Gujarati–Portuguese conflicts" and its pt counterpart have the 10th. Recommended: nothing.
4. **Who took Dabul (13.78).** Maffei gives it to Castrius on his way home. The pt page on the war with Bijapur (https://pt.wikipedia.org/wiki/Guerra_Luso-Bijapur_(1547%E2%80%931548) ) gives an attack on it to João de Mascarenhas, returning from Gujarat, and a sack in the campaign of early 1548. Recommended: nothing.
5. **The battle in Salcete (13.79–83).** The same page puts it in the hills of Colem and has "Calabatecão" (*Celabatecān*) killed, as Maffei does; it gives Castro 1,500 horse and 4,000 foot, Maffei 180 horse and about 4,300 foot. Recommended: nothing.
6. **Seasons.** Maffei counts them by the monsoon: winter from April (13.6), autumn ending in March (13.10), so *appetente vēre* (13.61) is about September or October and *ineunte autumnō* (13.74) is some months after November. A reader may stumble at 13.61, but 13.6 explains it. Recommended: no note.
7. **One name in two forms.** *Reinelum* and *Rainelum* (10.1); *Rumæpolis* and *Rumæus pōns*; *Cambajānī* and *Cambæī* (13.8); *Guzarātēs* (13.16) and *Guzarātas* (13.64), a Greek accusative or a first-declension one. Recommended: keep all as printed.
8. **Agreements checked:** the siege from April to November 1546, Sofar killed by a cannon shot at the head, the death of Rumecan and of Fernandus, Castro at Tunis with the infante Luís and in India with Garcia de Noronha, his travel books, the title of viceroy with 10,000 cruzados and three more years, his death in 1548 with Xavier beside him,
   Garcia de Sá's succession, the university of Évora founded by cardinal Henry: the pages read have the same, or nearly.
9. **Open:** *Pate*; dates for Joannes Mascarenias, who will be wanted if a later book gives him a larger part; Jusarcan.

**Decision:** (open)
