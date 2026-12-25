# Maffei book 11: people, places, notes and quantities of names (proposals)

*Drafted 2026-12-24. Nothing here is applied.* W = the English Wikipedia article named, "pt" the Portuguese one; the pages cited were read through the public API 2026-12-24 (mostly their openings; coordinates from the same source).
"The tool" is `python -m pipeline latin macron`. What no page read shows is marked *unverified*.

**Five decisions.** If you take every recommendation, book 11 gets **19 footnotes** (18 on people, 1 on a people), `places.tsv` gets **22 rows**, and **12 names** get marks. It is drafted on the assumption that book 10's list (`L10-names-notes.md`) is taken; what was checked is said there.

**Order.** Apply the quantities (item 2) last, or change the words with them: a note's `word` must be the draft's. The words of item 1 that items here and in book 4's list would change are *Resbutīs* → *Resbūtīs*, *Crementina* → *Crementīna* and *Mamudium* → *Mamūdium*.

## 1. People, and a people

| Copy | Word | Note | Who | Source |
|---|---|---|---|---|
| L11.11#1 | *Baduriō* | *Gujarat rēx 1526–1535 et 1536–1537.* | Bahadur Shah | https://en.wikipedia.org/wiki/Bahadur_Shah_of_Gujarat |
| L11.15#1 | *Stephanus* | *Vascī fīlius, posteā Indiæ prætor, circā 1505–1576.* | Estêvão da Gama, governor 1540–1542 | https://en.wikipedia.org/wiki/Est%C3%AAv%C3%A3o_da_Gama_(16th_century) |
| L11.16#1 | *Sōsa* | *Lūsītānus nauarchus, posteā Indiæ prætor, circā 1500–1564.* | Martim Afonso de Sousa, governor 1542–1545 | https://en.wikipedia.org/wiki/Martim_Afonso_de_Sousa ; https://pt.wikipedia.org/wiki/Martim_Afonso_de_Sousa |
| L11.16#1 | *Resbutīs* | *Gēns Indiæ (hodiē Rajput).* | the Rajputs | https://en.wikipedia.org/wiki/Rajput |
| L11.17#1 | *Crementina* | *Rani Karnavati, obiit 1535.* | Karnavati or Karmavati, widow of Rana Sanga of Mewar, regent for her son | https://en.wikipedia.org/wiki/Rani_Karnavati |
| L11.17#1 | *Miramudius* | *Humayun, Mogorum rēx 1530–1540 et 1555–1556.* | the second Mughal emperor | https://en.wikipedia.org/wiki/Humayun |
| L11.17#1 | *Tamberlane* | *Vulgō Timur, obiit 1405.* | Timur, "also known as Tamerlane" | https://en.wikipedia.org/wiki/Timur |
| L11.25#1 | *Franciscus* | *Galliæ rēx 1515–1547.* | Francis I | https://en.wikipedia.org/wiki/Francis_I_of_France |
| L11.37#1 | *Mamudium* | *Gujarat rēx 1537–1554.* | Mahmud Shah III, born 1526 | https://en.wikipedia.org/wiki/Mahmud_Shah_III_of_Gujarat |
| L11.40#1 | *Solimānum* | *Ægyptī præfectus, circā 1467–1547.* | Hadım Suleiman Pasha, "of Greek descent" | https://en.wikipedia.org/wiki/Had%C4%B1m_Suleiman_Pasha |
| L11.55#1 | *Noronia* | *Lūsītānus, Indiæ prætor, 1479–1540.* | Garcia de Noronha, viceroy | https://en.wikipedia.org/wiki/Garcia_de_Noronha |
| L11.56#1 | *Albuquercium* | *Gōæ episcopus 1537–1553.* | João Afonso de Albuquerque, Franciscan, first bishop of Goa | https://en.wikipedia.org/wiki/Jo%C3%A3o_Afonso_de_Albuquerque_(bishop) |
| L11.58#1 | *Tavorā* | *Lūsītānus, circā 1495–1576.* | Rui Lourenço de Távora, captain at Bassein, named viceroy in 1576 but dead on the voyage out | https://pt.wikipedia.org/wiki/Rui_Louren%C3%A7o_de_T%C3%A1vora |
| L11.65#1 | *Thōmā* | *Persārum rēx 1524–1576.* | Tahmasp I, Ismail's son | https://en.wikipedia.org/wiki/Tahmasp_I |
| L11.65#1 | *Reixelānus* | *Hasan Soltan Rishahri, obiit 1540.* | the ruler of Rishahr, besieged in 1539–1540 | https://en.wikipedia.org/wiki/Rishahr |
| L11.68#1 | *Asnafasagaris* | *Abassīnōrum rēx 1540–1559.* | Galawdewos, "also known as Claudius", throne name Atsnaph Sagad | https://en.wikipedia.org/wiki/Gelawdewos |
| L11.68#1 | *Elisabēthæ* | *Seble Wongel, obiit 1567.* | widow of Lebna Dengel (*Dāvīd*, 5.26) | https://en.wikipedia.org/wiki/Seble_Wongel |
| L11.69#1 | *Gradaametēs* | *Ahmad ibn Ibrahim al-Ghazi, circā 1506–1543.* | the imam of Adal, "Grañ Ahmed", the left-handed | https://en.wikipedia.org/wiki/Ahmad_ibn_Ibrahim_al-Ghazi |
| L11.69#1 | *Chrīstophorus* | *Vascī fīlius, circā 1516–1542.* | Cristóvão da Gama | https://en.wikipedia.org/wiki/Crist%C3%B3v%C3%A3o_da_Gama |

- *Baduriō*: the page breaks his reign where Humayun held Gujarat, which is 11.21–24.
- *Crementina*: by the story (Bahadur's siege of Chittor, 1535), the name and the husband. Maffei makes *Sanga* the kingdom; it was her husband's name (item 3 and question 1).
- *Miramudius*: by the story. The name itself is not Humayun's; whether it is his *Nasir al-Din Muhammad* misheard is a guess.
- *Reixelānus* and *Cazicān*: the page has Ghazi Khan besiege Rishahr for Shah Tahmasp, ask the Portuguese captain of Hormuz for ships in 1539, and the town surrender in February 1540; its lord was executed. Maffei agrees throughout.
- *Asnafasagaris*: *Abassīnōrum* with a long *i*, as in the settled text. Three settled notes on 1.50 have *Abassinōrum* without the mark (question 7).
- *Solimānum* (11.40): a second note on the name would not be needed for the sultan (11.21), whom `L7-names-notes.md` identifies at 7.7.

**Apply:** append to `data/decisions/maffei.notes.tsv`:
```
L11.11#1	Baduriō	Gujarat rēx 1526–1535 et 1536–1537.
L11.15#1	Stephanus	Vascī fīlius, posteā Indiæ prætor, circā 1505–1576.
L11.16#1	Sōsa	Lūsītānus nauarchus, posteā Indiæ prætor, circā 1500–1564.
L11.16#1	Resbutīs	Gēns Indiæ (hodiē Rajput).
L11.17#1	Crementina	Rani Karnavati, obiit 1535.
L11.17#1	Miramudius	Humayun, Mogorum rēx 1530–1540 et 1555–1556.
L11.17#1	Tamberlane	Vulgō Timur, obiit 1405.
L11.25#1	Franciscus	Galliæ rēx 1515–1547.
L11.37#1	Mamudium	Gujarat rēx 1537–1554.
L11.40#1	Solimānum	Ægyptī præfectus, circā 1467–1547.
L11.55#1	Noronia	Lūsītānus, Indiæ prætor, 1479–1540.
L11.56#1	Albuquercium	Gōæ episcopus 1537–1553.
L11.58#1	Tavorā	Lūsītānus, circā 1495–1576.
L11.65#1	Thōmā	Persārum rēx 1524–1576.
L11.65#1	Reixelānus	Hasan Soltan Rishahri, obiit 1540.
L11.68#1	Asnafasagaris	Abassīnōrum rēx 1540–1559.
L11.68#1	Elisabēthæ	Seble Wongel, obiit 1567.
L11.69#1	Gradaametēs	Ahmad ibn Ibrahim al-Ghazi, circā 1506–1543.
L11.69#1	Chrīstophorus	Vascī fīlius, circā 1516–1542.
```

**Decision:** (open)

## 2. Quantities of names no source marks

The rule is root `HUMAN.md` decided 18: (1) the source language's own length; (2) Latin tendencies; (3) modern stress on the Latin penult; else unmarked. The tool knows none of these forms, except *citor* (a verb form, another word). No row touches books 1–10.

| Name | Copies | Proposed | Step | Evidence | Confidence |
|---|---:|---|---|---|---|
| *Resbuti* | 1 | *Resbūtī* | 1 | W "Rajput": *Rājpūt* | high |
| *Citor* | 3 | *Citōr, -ōris* | 1 | W "Chittorgarh": [t͡ʃɪt̪ːɔːɽ…]; the nominative as *Meliāpōr*. The word cited as native, “Citor” (11.19), stays as printed | high |
| *Cialis* | 2 | *Ciālem*, *Ciālēnsī* | 1 | W "Chaliyar": Malayalam [tʃaːlijaːr] (read for `L9-names-notes.md`, which proposes *Ciāles* for the river) | medium |
| *Suaquenum* | 1 | *Suāquenum* | 1 | W "Suakin": *Sawākin* | high |
| *Alcocer* | 1 | *Alcocēris* | 1 | W "El Qoseir": *el-Qoṣēr* | high |
| *Tamasus* | 1 | *Tamāsus* | 1 | W "Tahmasp I": *Ṭahmāsb* | high |
| *Alucan* | 6 | *Alucān* | 1 | *khān* long, as the settled *Idalcān*; W "Siege of Diu (1538)": "Alu Cham" | medium |
| *Cazican* | 2 | *Cazicān, -ānis* | 1 | the same; W "Rishahr": Ghazi Khan | high |
| *Driacan* | 1 | *Driacān* | 1 | the same; W "Mahmud Shah III of Gujarat": Darya Khan | high |
| *Crementina* | 2 | *Crementīna* | 2 | *-īna* | medium |
| *Castanosius* | 2 | *Castanōsius* | 2 | *-ōsus* with *-ius*; Portuguese *Castanhoso*, by its spelling | medium |
| *Govea*, *Goveanus* | 3 | *Govēa*, *Govēānus* | 3 | Portuguese *Gouveia*, by its spelling; as *Corrēa* in `L7-names-notes.md` | medium |

One slip against settled book 1: *Torum* (11.68, *Elānam seu Torum*) should be *Tōrum*, as 1.48 and the row *Tōrum* in `places.tsv`.

**Already in another book's list**, with copies here: *Mamūdius*, *Jāzius*, *Dābulum*, *Guzarātēs*, *Mammalūcus* (book 4); *Camarānum*, *Ternātēnsis* (5); *Zebītum* (7: *Zebītum*, *Zebītō*, *Zebītānō*, *Zebītānīs*); *Mangalōr*, *Geilōliī* (10); *Magaliānis*, *Coulētem*, *Madāba*, *Madrafāba* (8); *Bazaīnum*, *Dēza*, *Tānahēnsis* (9).

**Left unmarked.** Short in the source, or no evidence: *Damanum*, *Tocan* (W "Gujarati–Portuguese conflicts": Malik Tokan; not a *khān* on any page read), *Badurius* (W *Bahadur*; the *hā* is contracted), *Miramudius*, *Hamedius*, *Tamberlanes* (Persian *lang* is short, unverified; Italian *Tamerlano* would give *ā*), *Madremalucus*, *Mogores*, *Ninarao*, *Betele*,
*Goga*, *Pate*, *Patane*, *Doceris*, *Varivenes*, *Dobriga*, *Tavora* (stressed on the first syllable: W pt *Távora*), *Nocoda*, *Reixelum*, *Gradaametes*, *Adel*, *Abassia*, *Baroa*, *Mangadafus*, *Ofala*, *Patemarcar*, *Sabia*. Penult closed, a diphthong, or before a vowel: *Bandora* (W "Bandra"), *Mandoum*, *Saldania*,
*Botellius*, *Noronia*, *Ferreria*, *Carvalialius*, *Rumæus*, *Cacizii*, *Borba*. *Philoteras* would take a long *o* by its Greek (W "Philotera": Φιλωτέρα), if Maffei's *Philoteras* is the port named from her: likely, but no page read says so.

**Apply:** append to `data/rules/macrons.tsv`:
```
resbut	resbūt	approved	names rule, accepted for book 11 (L11-names-notes.md)
citor	citōr	approved	names rule, accepted for book 11 (L11-names-notes.md)
suaquen	suāquen	approved	names rule, accepted for book 11 (L11-names-notes.md)
alcocer	alcocēr	approved	names rule, accepted for book 11 (L11-names-notes.md)
tamas	tamās	approved	names rule, accepted for book 11 (L11-names-notes.md)
alucan	alucān	approved	names rule, accepted for book 11 (L11-names-notes.md)
cazican	cazicān	approved	names rule, accepted for book 11 (L11-names-notes.md)
driacan	driacān	approved	names rule, accepted for book 11 (L11-names-notes.md)
crementin	crementīn	approved	names rule, accepted for book 11 (L11-names-notes.md)
castanos	castanōs	approved	names rule, accepted for book 11 (L11-names-notes.md)
gouean	govēān	approved	names rule, accepted for book 11 (L11-names-notes.md); before the row gouea
gouea	govēa	approved	names rule, accepted for book 11 (L11-names-notes.md)
```
and append to `data/decisions/maffei.forms.tsv`: `L11.68#1 torum Tōrum`; `L11.10#1 cialem Ciālem`; `L11.10#1 cialensi Ciālēnsī`; and set `L11.17#1 citor Citōr`.

**Decision:** (open)

## 3. The places

Index only; no footnotes (`works/maffei/HUMAN.md` decided 11). "Inferred" is my identification, not the source's; "uncertain" is a guess or nothing. The forms are given as item 2 would mark them.

| Latin | First | Today | Status |
|---|---|---|---|
| *Betele īnsula* | L11.2 | Shiyal Bet | stated |
| *Goga* | L11.9 | Ghogha | stated |
| *Ciālis* | L11.10 | Chaliyam | stated |
| *Bandora* | L11.11 | Bandra | inferred |
| *Pate* | L11.11 | port near Patan (Veraval) | uncertain |
| *Patane* | L11.11 | Patan (Prabhas Patan, at Somnath)? | inferred |
| *Mangalōr* (Gujarat) | L11.11 | Mangrol | stated |
| *Salsetānæ īnsulæ* | L11.17 | Salsette Island (Mumbai) | inferred |
| *Citōr* | L11.17 | Chittorgarh | stated |
| *Doceris* | L11.21 | Mandsaur | inferred |
| *Varivenes* | L11.24 | unidentified fort on the Indus | uncertain |
| *Scalabis* | L11.32 | Santarém | inferred |
| *Borba* | L11.56 | Borba | stated |
| *Reixelum* | L11.65 | Rishahr | stated |
| *Philoteras seu Alcocer* | L11.68 | El Qoseir | stated |
| *Suāquenum seu Aspis* | L11.68 | Suakin | stated |
| *Abassia* | L1.41 | Ethiopia (Abyssinia) | stated |
| *Adel* | L11.69 | Adal Sultanate | stated |
| *Baroa* | L11.70 | Debarwa | stated |
| *Mangadafus mōns* | L11.78 | unidentified mountain of southern Tigray | uncertain |
| *Ofala mōns* | L11.78 | Wofla (Ofla) | inferred |
| *Mogorum rēgnum* | L11.17 | Mughal Empire | stated |

- **Rows drafted for other books, which these pages settle or help.**
  - `sanga` (book 4, "uncertain"): the kingdom of *Sanga*, whose capital is *Citōr*, is **Mewar**. W "Rani Karnavati": her husband was Rana Sanga of Mewar, so Maffei, or his source, has taken the king's name for the kingdom's. Recommended row, in place of book 4's: see the second Apply block.
  - `mandoa` (book 4): *Mandoum*, *Mandoō* (11.17, 19, 21) are the same place, the city of Mandu; add the forms.
  - `gogala` (book 4, "uncertain"): *Rumæpolis* (11.35–48) is the same mainland town. W "Siege of Diu (1538)" has the stronghold "Gogala (Bender-i Türk) near the city", which gives both of Maffei's names. Recommended: status "stated", that source added, and the forms *Rumæpolim Rumæpolī*.
  - `madaba` (book 8, "inferred"): 11.37–38 support its Champaner. W "Siege of Diu (1538)" has the army of 10,000 foot and 5,000 horse gathered at Champaner, Maffei's exact figures for *Madaba*. This answers question 8.7 of book 8's list; add that source to the row.
  - `madrafaba` (book 8, "inferred": Jafrabad): for 11.45 the same article has the Turkish fleet shelter at Mahuwa instead. Maffei's five leagues from Diu fit Jafrabad. Keep book 8's row, with a word on Mahuwa in its note.
  - `ugentana` (book 9, "inferred": Johor): the burnt city up the river (11.15) may be Johor Lama, "the old capital" on the Johor River (https://en.wikipedia.org/wiki/Johor_Lama, 1.574, 104.022).
- Named first in other books: *Dīum*, *Dābulum* (4); *Camarānum* (5); *Gidda*, *Zebītum*, *Zeila*, *Mazua* (7); *Couletum* (8.82), *Bazaīnum* (9.49), *Damanum* (10.5). *Zeila* (11.69) is the *Zeila* of 7.12.

**Apply:** append to `data/places.tsv`:
```
betele	Betele īnsula	Betelem Betele Betelānam	L11.2	Shiyal Bet	India			isles	stated	https://en.wikipedia.org/wiki/Siege_of_Diu_(1531)	The article: Siyâl Bet, in Barros "Ilha de Bet", taken shortly before the attack on Diu. No coordinates read.
goga	Goga	Gogā	L11.9	Ghogha	India	21.68	72.28	town	stated	https://en.wikipedia.org/wiki/Ghogha ; https://en.wikipedia.org/wiki/Siege_of_Diu_(1531)	
cialis	Ciālis	Ciālem Ciālēnsī	L11.10	Chaliyam	India	11.1559	75.8082	town	stated	https://en.wikipedia.org/wiki/Chaliyam	The article has the Portuguese fort of 1531. The Ciāles amnis of 9.59 is its river, the Chaliyar.
bandora	Bandora	Bandoram	L11.11	Bandra	India	19.0576	72.8297	town	inferred	https://en.wikipedia.org/wiki/Bandra	By the name and the nearness to Tanaha.
pate	Pate	Pate	L11.11	port near Patan (Veraval)	India			town	uncertain	https://en.wikipedia.org/wiki/Siege_of_Diu_(1531)	The article lists "Patam, Pate" among the towns sacked, without placing them.
patane	Patane	Patane	L11.11	Patan (Prabhas Patan, at Somnath)?	India	20.8897	70.4067	town	inferred	https://en.wikipedia.org/wiki/Prabhas_Patan ; https://en.wikipedia.org/wiki/Siege_of_Diu_(1531)	By the name and the coast. The second article lists Somnath and "Patam" separately. Not the Patanī of 7.27.
mangalorguzarat	Mangalōr (Gujarat)	Mangalōr Mangalōre	L11.11	Mangrol	India	21.12	70.12	town	stated	https://en.wikipedia.org/wiki/Mangrol,_Gujarat ; https://en.wikipedia.org/wiki/Siege_of_Diu_(1531)	Maffei himself keeps it apart from the Mangalōr of the Malabar coast.
salsetae	Salsetānæ īnsulæ	Salsetānæ	L11.17	Salsette Island (Mumbai)	India	19.2	72.9	isles	inferred	https://en.wikipedia.org/wiki/Salsette_Island ; https://en.wikipedia.org/wiki/Gujarati%E2%80%93Portuguese_conflicts	By the company of Bazaīnum. Not the Salsetāna portōria of 10.65, which are in Goa.
citor	Citōr	Citōr Citōrem	L11.17	Chittorgarh	India	24.88	74.63	town	stated	https://en.wikipedia.org/wiki/Chittorgarh ; https://en.wikipedia.org/wiki/Rani_Karnavati	Capital of the kingdom Maffei calls Sanga.
mogores	Mogorum rēgnum	Mogorēs Mogoribus Mogorī Mogor Mogoricī Mogorem	L11.17	Mughal Empire	India and Afghanistan			region	stated	https://en.wikipedia.org/wiki/Mughal_Empire ; https://en.wikipedia.org/wiki/Humayun	Named by the people and their king.
doceris	Doceris	Docerem	L11.21	Mandsaur	India	24.072	75.069	town	inferred	https://en.wikipedia.org/wiki/Mandsaur ; https://en.wikipedia.org/wiki/Bahadur_Shah_of_Gujarat	The second article has Humayun rout Bahadur near Mandsaur after the fall of Chittor. Nominative not printed.
varivenes	Varivenes	Varivenem Varivenēs	L11.24	unidentified fort on the Indus	Pakistan			town	uncertain		
scalabis	Scalabis	Scalabitānus	L11.32	Santarém	Portugal	39.2339	-8.6861	town	inferred	https://en.wikipedia.org/wiki/Santar%C3%A9m,_Portugal	Named only in the adjective. That Scalabis is Santarém is general knowledge, not in the part of the article read.
borba	Borba	Borbā	L11.56	Borba	Portugal	38.8	-7.45	town	stated	https://en.wikipedia.org/wiki/Borba,_Portugal	
reixelum	Reixelum	Reixelānus Reixelum	L11.65	Rishahr	Iran	28.8961	50.8319	town	stated	https://en.wikipedia.org/wiki/Rishahr	Near Bushehr. The article tells the same siege.
philoteras	Philoteras seu Alcocer	Philoteras Alcocēris	L11.68	El Qoseir	Egypt	26.1039	34.2811	town	stated	https://en.wikipedia.org/wiki/El_Qoseir	The place is stated for Alcocer. The ancient name is Maffei's; the article has Myos Hormos.
suaquenum	Suāquenum seu Aspis	Suāquenum Aspidem	L11.68	Suakin	Sudan	19.1025	37.33	town	stated	https://en.wikipedia.org/wiki/Suakin	The ancient name is Maffei's.
abassia	Abassia	Abassiam Abassiæ Abassīnōrum Abassīnī	L1.41	Ethiopia (Abyssinia)	Ethiopia and Eritrea			region	stated	https://en.wikipedia.org/wiki/Ethiopian_Empire	First named in book 1, by its people, without a row; the country's name first in 11.69.
adel	Adel	Adelis	L11.69	Adal Sultanate	Ethiopia, Somalia and Djibouti			region	stated	https://en.wikipedia.org/wiki/Adal_Sultanate	
baroa	Baroa	Baroam	L11.70	Debarwa	Eritrea	15.1	38.8333	town	stated	https://en.wikipedia.org/wiki/Debarwa ; https://en.wikipedia.org/wiki/Crist%C3%B3v%C3%A3o_da_Gama	The second article has the Portuguese reach Debarwa on the same march.
mangadafus	Mangadafus mōns	Mangadafum	L11.78	unidentified mountain of southern Tigray	Ethiopia			mountains	uncertain	https://en.wikipedia.org/wiki/Crist%C3%B3v%C3%A3o_da_Gama	The article reports two opinions: a village Wajarat, or the Zobil mountains.
ofala	Ofala mōns	Ofalam	L11.78	Wofla (Ofla)	Ethiopia	12.5	39.3333	mountains	inferred	https://en.wikipedia.org/wiki/Battle_of_Wofla ; https://en.wikipedia.org/wiki/Ofla	The article on the battle has the camp of the rainy season at Wofla, near Lake Ashenge.
```
and in the rows of `L4-names-notes.md`, if accepted: put this one in place of its `sanga`, and add `Mandoō Mandoum` to the forms of `mandoa` and `Rumæpolim Rumæpolī` to those of `gogala`, whose status becomes `stated`, with the source https://en.wikipedia.org/wiki/Siege_of_Diu_(1538) :
```
sanga	Sanga	Sangæ Sangam	L4.1	Mewar	India			region	inferred	https://en.wikipedia.org/wiki/Mewar ; https://en.wikipedia.org/wiki/Rani_Karnavati	The kingdom of Rana Sanga, whose name Maffei gives to the country. Capital Citōr (11.17).
```

**Decision:** (open)

## 4. No note

- *Noted, or named in an earlier book:* Nonnius Acunia (3.36, noted), Eduardus Patiecus (2.43, noted), Lupus Vasæus (9), Antonius Silveria (9.24), Sofar, Mustafa, Aerius, Antonius Galvanus and the bishop Fernandus (10), Jazius (4.3), Magalianes (8.1), Barnagazius (7.57), the sultan Solimanus (7.7), Ismael (3.39, noted).
- *Maffei explains them, and no page with dates was found:* Tocan and Saca (sons of Jazius: Malik Tokan and Malik Ishaq in the pages on the wars), Jacobus Silveria, Antonius Petronius, Antonius Saldania, Fernandus Deza, Emmanuel Sosa, Vascus and Joannes Petrejus, Ninarao, Tristanus Paiva, Franciscus Patiecus, Franciscus Govea, Barbara and
  her sons, Jacobus Lupius Sosa, Michael Ferreria, Patemarcar, Carvalialius, Georgius Castrius, Vincentius, Castanosius, Colanus Sabia, Nocoda Hamedius.
- *Pages without the dates a note needs:* Jacobus Botellius (Diogo Botelho Pereira; the voyage was from November 1535 to May 1536, https://en.wikipedia.org/wiki/Diogo_Botelho_Pereira), Lupus Sosa Cotinius (Lopo de Sousa Coutinho, historian of the siege, W "Siege of Diu (1538)"), Jacobus of Borba (Diogo de Borba, W "Saint Paul's College, Goa"),
  the regents Driacan, Madremalucus and Alucan (Darya Khan, Imad-ul-Mulk, "Alu Cham"), Cazican (Ghazi Khan).
- *Explained in the text:* the *Mogorēs*, *Janizarī*, *Gangaridēs*, *aquæ vīvæ*, the *Argō*.

**Decision:** (open)

## 5. Questions

1. **The queen of Sanga (11.20).** Maffei has her flee Citor by known paths with her children, and the townspeople burn themselves. W "Rani Karnavati": "She refused to flee" and died in the mass burning (*jauhar*) on 8 March 1535; her sons had been sent away before. The note's *obiit 1535*
   shows the reader a hint of it. Recommended: no more, since later legend may colour the modern account too.
2. **Whose son Mamudius was (11.37).** Maffei: born of Badurius's **sister**, and *avunculī cædem* in 11.57 follows from it. W "Mahmud Shah III of Gujarat" and W "Gujarat Sultanate": son of his **brother** Latif Khan. The sister's son was Miran Muhammad of Khandesh, whom Bahadur had named, and who died on his way to the
   throne. Maffei has run the two together. Recommended: a fuller note, `Gujarat rēx 1537–1554; rēctē frātris fīlius.` in place of the one in item 1.
3. **_Colānus Sabia_ (11.60).** *Kolano* is the Moluccan word for a ruler (W "Sultanate of Tidore": "the first kolano (ruler)"; W "Sultanate of Jailolo": "the king (Kolano)"), so Maffei seems to have taken a title for a name. The mark comes from the row for the town *Colānum*; the names rule would give the same, since Malay stresses the penult (unverified).
   Recommended: keep *Colānus*, no note.
4. **_Tyrannus, dē quō suprā dēmōnstrātum est_ (11.65).** No earlier mention of Reixelanus was found in books 1–10 by script, under this name or one near it. Perhaps Maffei means the Persian vassals of book 5. Open.
5. **Abrahemus the *purpurātus* (11.40).** By title and date he is Ibrahim Pasha, Suleiman's grand vizier, about 1495–1536 (https://en.wikipedia.org/wiki/Pargal%C4%B1_Ibrahim_Pasha). The page does not connect him with the fleet at Suez, and he was dead two years before it sailed. Recommended: no note until a source does;
   then `Solimānī purpurātus, circā 1495–1536.`
6. **Two Mustafas.** The Mustafa of 10.9–11.21 deserts to the Mughals; the Mustafa Mammalucus who gets Zabid in 11.41 is another man, as the byname suggests. Recommended: leave it.
7. **_Abassinōrum_ in three settled notes** (1.50: *Alexander*, *Sersadeneghil*, *Nahu*) has a short *i*, while the settled text has *Abassīn-* everywhere (decided 16). Recommended: correct the three rows of `maffei.notes.tsv` and the notes in `text/L1.xml`: `Abassinōrum rēx` → `Abassīnōrum rēx`.
8. **One name in two forms.** *Couletum* (8.82) and *Couletem* (11.27), the same port by book 8's list (Koyilandy); *Mandoa* (4.1) and *Mandoum*; *Govea* and *Goveanus*, one man (11.39, 47); *Sōsa Cotinius*; *Rumepolis* (4.4) and *Rumæpolis*; *Thōmās* and *Tamasus*, which Maffei gives as alternatives. Recommended: keep all as printed.
9. **The Turks from Zabid (11.78).** Maffei has a thousand musketeers and ten guns; W "Cristóvão da Gama" has 2,900. For the queen's train (11.74) he has fifty servants and thirty maids; the page has thirty men and fifty women. Recommended: nothing, as the sources of both are not compared.
10. **Agreements checked:** the dead and wounded at Betele (17 and 120), Bahadur's death early in 1537, the hanging of the king of Aden, the 1,500 janissaries, Noronia's death in 1540, the old woman who betrayed Christophorus, Gradaametes killed by a Portuguese shot: the pages read have the same, or nearly.
11. **Open:** Varivenes, Mangadafus, Pate, Ninarao, Nocoda Hamedius, the origin of *Miramudius*.

**Decision:** (open)
