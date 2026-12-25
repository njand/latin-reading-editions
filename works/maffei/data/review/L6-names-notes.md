# Maffei book 6: people, places, notes and quantities of names (proposals)

*Drafted 2026-12-24. Nothing here is applied.* W = the English Wikipedia article named; the pages cited were read through the public API 2026-12-24 (mostly their openings;
coordinates from the same source). "The tool" is `python -m pipeline latin macron`. What no page read shows is marked *unverified*.

**Four decisions.** If you take every recommendation, book 6 gets **3 footnotes** (1 person, 1 thing, 1 on the text), `places.tsv` gets **7 rows**, and **6 names and words** get marks.
The book is almost all description of China, so few people are named, and Maffei explains the Chinese offices himself.

**What was checked.** On a copy of the repository the places and notes were added first: `propose` and `check` passed and, with the notes taken out, the draft was the same.
With the quantities added (and the notes' words changed with them) only the 13 copies of item 2 changed, and the tests passed.

**Order.** None of the three notes stands on a word that item 2 changes.

## 1. Notes

| Copy | Word | Note | Who or what | Source |
|---|---|---|---|---|
| L6.2#1 | *nōmine* (*Chia*) | *Id est thea.* | tea, "an aromatic beverage prepared by infusion of hot or boiling fresh water with … leaves"; Maffei does not say what plant it is | https://en.wikipedia.org/wiki/Tea |
| L6.11#1 | *Petauristæ* | *Ed. 1588: petoristæ.* | the note you asked for (`L4-L11-questions.md`) | `L6-transcription.md` |
| L6.14#1 | *Philippī* | *Philippus II; bibliothēca ejus est in El Escorial.* | Philip II; the *Laurentiāna bibliothēca* is that of San Lorenzo de El Escorial | https://en.wikipedia.org/wiki/Philip_II_of_Spain ; https://en.wikipedia.org/wiki/El_Escorial |

- *Chia* is set as a foreign word in the draft, and the program puts notes only on ordinary words, so the note stands on *nōmine*, just before it. *Thea* is in the tool (Wiktionary, "tea"). That Maffei's *Chia* is tea is by the sense (a hot drink pressed from a herb, used also in Japan); W "Gaspar da Cruz" has the form *cha* in a Portuguese book on China of the time.
- *Petauristæ*: the form is that of the slip notes (1.31, 1.51). The other three printings have *petoristæ* too, so a fuller note is possible: `Ed. 1588 et cēteræ: petoristæ.`
- *Philippī*: without the second half a reader will think of the Laurentian library in Florence, where the book was printed. That the library meant is the Escorial's is an inference from *Laurentiānā Philippī Rēgis*; the page has the full name
  (San Lorenzo), the library and Philip's order to build it.
  His dates are left to the dedication, addressed to the same king, where `Ded-edition.md` proposes a note on him (question 1).

**Apply:** append to `data/decisions/maffei.notes.tsv`:
```
L6.2#1	nōmine	Id est thea.
L6.11#1	Petauristæ	Ed. 1588: petoristæ.
L6.14#1	Philippī	Philippus II; bibliothēca ejus est in El Escorial.
```

**Decision:** (open)

## 2. Quantities of names no source marks

The rule is root `HUMAN.md` decided 18: (1) the source language's own length; (2) Latin tendencies; (3) modern stress on the Latin penult; else unmarked. The tool knows none of these forms. No row touches books 1–3.

| Name | Copies in 6 | Later | Proposed | Step | Evidence | Confidence |
|---|---:|---:|---|---|---|---|
| *Canton-*, *Cantonia*, *Cantoniī* | 7 | 1 (8.75) | *Cantōnis, Cantōnem, Cantōnia, Cantōniī* | 2, 3 | Latin *-ōn-* in the third declension; Portuguese *Cantão*, stressed on the end (by its spelling, unverified). Chinese has no vowel length to follow | medium |
| *cafuræ* (camphor) | 1 | 0 | *cāfūræ* | 1 | W "Camphor": Arabic *kāfūr* | high |
| *Mandarinum* | 1 | 0 | *Mandarīnum* | 2, 3 | *-īnus*; W "Mandarin (bureaucrat)": Portuguese *mandarim* [ˌmɐ̃dɐˈɾĩ], stressed on the end | high |
| *“sabellinās”* (sable) | 1 | 0 | *sabellīnās* | 2 | *-īnus* | medium |
| *Hoxionēs* (priests) | 2 | 0 | *Hoxiōnēs* | 2 | nouns in *-iō, -iōnis*; as the accepted *Cerigōnēs* | low |
| *“Banconēs”* (ships) | 1 | 0 | *Bancōnēs* | 2 | nouns in *-ō, -ōnis*; the same | low |

**Left unmarked.** Chinese words, with no length in the source and no Latin suffix: *Tutan*, *Ponchasius*, *Anchasius*, *Aitan* (*Aitanis, Aitanī*), *Luitisius*, *Loytiæ*, *Li*, *Pù*, *ychan*, *Chia*, *Lanteæ*. Also *Tamum*, *Cina*, *Andradius* (as books 4–5),
*martæ*, *moscus* (closed syllables), and *Japoniī*, as the settled *Japoniōs* (1.46). *Sīnæ*, *Massagetæ*, *porcellāna* and *juncus* are marked by the dictionaries.

**Apply:** append to `data/rules/macrons.tsv`:
```
canton	cantōn	approved	names rule, accepted for book 6 (L6-names-notes.md)
cafur	cāfūr	approved	names rule, accepted for book 6 (L6-names-notes.md)
mandarinum	mandarīnum	approved	names rule, accepted for book 6 (L6-names-notes.md); the whole word, so that the verb mandārint (9.32) is not caught
sabellin	sabellīn	approved	names rule, accepted for book 6 (L6-names-notes.md)
hoxion	hoxiōn	approved	names rule, accepted for book 6 (L6-names-notes.md)
bancon	bancōn	approved	names rule, accepted for book 6 (L6-names-notes.md)
```

**Decision:** (open)

## 3. The places

Index only; no footnotes (`works/maffei/HUMAN.md` decided 11). "Inferred" is my identification, not the source's; "uncertain" is a guess or nothing. China, Japan and Cambodia are named in 1.46 but have no row; the forms are given as item 2 would mark them.

| Latin | First | Today | Status |
|---|---|---|---|
| *Sīnæ seu Cina* | L1.46 | China | stated |
| *Japoniī* | L1.46 | Japan | stated |
| *Camboja* | L1.46 | Cambodia | stated |
| *Laurentiāna bibliothēca* | L6.14 | El Escorial | inferred |
| *Canton* | L6.34 | Guangzhou (Canton) | stated |
| *Cantōnia* | L6.34 | Guangdong | inferred |
| *Tamum* | L6.46 | Tamão, an island off the Pearl River; which one is not settled | stated |

- *Tamum*: W "Tamão" has the Portuguese settlement on an island in the Pearl River delta and says that its site is still debated (Nei Lingding, Chek Lap Kok, Lantau). So no coordinates.
- No row: *Sēricus vel Ēōus Ōceanus* (6.1, the ancients' name for the ocean east of China), *Belgæ* and *Latium* (comparisons), *Vāticānum* (named first in 5.44), *Malāca* (has a row).

**Apply:** append to `data/places.tsv`:
```
cina	Sīnæ seu Cina	Sīnārum Sīnīs Sīnæ Sīnās Sīna Sīnam Cinam	L1.46	China	China	35	103	region	stated	https://en.wikipedia.org/wiki/China	Maffei mostly names the people; Cina is the common name of his day. First named in book 1, without a row. The coordinates are the country's.
japonia	Japoniī	Japoniōs	L1.46	Japan	Japan	36	138	isles	stated	https://en.wikipedia.org/wiki/Japan	Named by the people. First named in book 1, without a row. The coordinates are the country's.
camboja	Camboja	Cambojæ Cambojānam	L1.46	Cambodia	Cambodia	12.5	105	region	stated	https://en.wikipedia.org/wiki/Cambodia	First named in book 1, without a row. The coordinates are the country's.
escorial	Laurentiāna bibliothēca	Laurentiānā	L6.14	El Escorial	Spain	40.59	-4.15	town	inferred	https://en.wikipedia.org/wiki/El_Escorial	King Philip's library, not the Laurentian library in Florence.
canton	Canton	Cantōnis Cantōnem	L6.34	Guangzhou (Canton)	China	23.13	113.26	town	stated	https://en.wikipedia.org/wiki/Guangzhou	Nominative not printed.
cantonia	Cantōnia	Cantōnia Cantōniæ	L6.34	Guangdong	China	23.4	113.5	region	inferred	https://en.wikipedia.org/wiki/Guangdong	The province whose capital is Canton.
tamum	Tamum	Tamum	L6.46	Tamão, an island off the Pearl River; site not settled	China			isles	stated	https://en.wikipedia.org/wiki/Tam%C3%A3o ; https://en.wikipedia.org/wiki/Battle_of_Tunmen	Nominative doubtful (Tamum or Tamus). Nei Lingding, Chek Lap Kok and Lantau have been proposed.
```

**Decision:** (open)

## 4. No note

- *Named in an earlier book, so any note belongs there:* Fernandus Andradius (6.46; first 5.21) is Fernão Pires de Andrade, died 1552 (W). Thomas Petrejus (6.46, 6.48; first 5.63) is Tomé Pires, born about 1468; W has him dead of disease in 1524, or alive in
  Jiangsu to 1540 (https://en.wikipedia.org/wiki/Tom%C3%A9_Pires). Barros, Góis and Osório have their notes in books 1 and 2.
- *Maffei explains them:* *Tutan*, *Ponchasius*, *Anchasius*, *Aitan*, *Luitisius*, *Loytiæ*, *Hoxionēs*, *Mandarinum*, *Li*, *Pù*, *ychan*, the ships. No page read gives Maffei's names of the offices beside the Chinese ones.
- *Known, or in any dictionary:* the Massagetæ and Scythæ, the Carthaginians, Vespasian, Caligula, Pythagoras, St Thomas.
- *munenere* → *mūnere* (6.22) was accepted without a note, like the other printer's slips of books 4–11.

**Decision:** (open)

## 5. Questions

1. **Philip II's dates.** `Ded-edition.md` proposes *Philippus II, Hispāniārum rēx 1556–1598, Lūsītāniæ 1580–1598.* on the dedication. If you refuse that note, or the dedication does not stand before book 1, the note here should be
   `Hispāniārum rēx 1556–1598; bibliothēca ejus est in El Escorial.` Recommended: the short form, as in item 1.
2. **The unnamed captains at Tamum (6.47).** *Quīdam … castellum excitārunt* is, by W "Fernão Pires de Andrade", the work of his brother Simão de Andrade, who came with three junks in August 1519, built a fort on the island and barred other foreigners from trading.
   Maffei leaves the name out on purpose. Recommended: no note, as it would name whom he does not.
3. **One name in two forms.** *Sīnæ* and *Cina* (6.1) are both his, the second given as the common name. *Canton* is the city, *Cantonia* the province: but in 6.34 *Cantonis emporiō* and *ōræ Cantoniæ* stand together, and *Cantoniæ* could be an adjective ("the
   Cantonese coast"). Recommended: leave it.
4. **The Great Wall (6.29).** *Ubi Scythæ contiguī sunt* means the Mongols and other peoples of the steppe (W "Great Wall of China": "nomadic groups from the Eurasian Steppe"). Recommended: no note, as *Scythæ* is the usual Latin for them.
5. **The woman with a child (6.36).** Maffei takes the image for a trace of Christianity. It is probably the goddess Guanyin (*unverified*). Recommended: no note.
6. **Open:** the Chinese originals of the offices, of *Hoxionēs* and of the ships.

**Decision:** (open)
