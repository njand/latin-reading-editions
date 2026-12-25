# Books 4–11: names, notes and places, one set for all eight books (proposals)

*Prepared 2026-12-24.* The research, with its sources and evidence, is in the eight pages `L4-names-notes.md` … `L11-names-notes.md`. This page puts them together, settles what touches more than one book, and is **the one to decide on**. Everything
below was tried on a copy (on top of `L4-L11-proofread.md`): see the end. The identifications rest on English and Portuguese Wikipedia, mostly the openings of articles, read 2026-12-24; no chronicle was read.

## 1. The notes (107)

One note per person, at the first mention in the work, by the formulas of `L1-notes.md`; corrections of Maffei begin *Rēctē*. Changed from the eight pages:
- **Left out:** *Jōannī* (8.61), since the dedication has John III; *Alodīnus* (5.8), because Maffei seems to run three kings of Malacca together and the note would rest on the name alone.
- **Added from the pages' questions:** *Acēnōrum* (4.37), *Idalcānem* (4.46), *Zufolarīnus* (4.52), *Lacsamana* (5.28), *Occidentem* (5.35), *Jācōbus* (10.7), a fuller note on *Mamūdium* (11.37); and *fascēs* (8.69), from the proofread.
- **Wording:** *Indiæ prætor* throughout for a governor of India, as Maffei calls him (7.42 had *gubernātor*).
- 6.14 is short because the dedication's note gives Philip II's dates.

The least certain, if you want to look at a few: *Rēctē Orientem* (5.35: Batochina taken as Halmahera), *Rēctē Occidentem* (10.60: Macazar as Sulawesi), *Rēctē sextō* (10.50: 1536), *Corrēam* (7.36), *Rafus* as *Xarafus* (9.52), *Acēnōrum* (4.37).

**Apply:** append to `data/decisions/maffei.notes.tsv`:
```
L4.1#1	Mamūdium	Gujarat rēx 1459–1511.
L4.3#1	Persa	Rēctē Kurdus: Amir Husain al-Kurdi.
L4.3#1	Jāzius	Vulgō Malik Ayyaz, obiit 1522.
L4.5#1	Nizāmalucus	Ahmadnagar rēx 1490–1508 vel 1509.
L4.28#1	Joviō	Historicus Italus, 1483–1552.
L4.30#1	Cotinium	Lūsītānus dux, nātus ante 1475, obiit 1510.
L4.35#1	Sequeria	Lūsītānus nauarchus, 1465–1530.
L4.37#1	Mamūdiī	Malācæ rēx 1488–1511, obiit 1528.
L4.37#1	Texeriam	Lūsītānus nauarchus, circā 1465–1510.
L4.37#1	Acēnōrum	Fortasse Pacēnōrum: cf. L5.3.
L4.46#1	Timōja	Pīrāta Indus, obiit 1512.
L4.46#1	Idalcānem	Ismail Adil Shah, Bijapur rēx 1510–1534.
L4.52#1	Zufolarīnus	Posteā Azedecān (L10.65), obiit 1549.
L4.55#1	frusta	Ed. 1588: frustra.
L4.63#1	Cæruleōs	Canōnicī sæculārēs Sānctī Jōannis Evangelistæ, vulgō Lóios.
L5.13#1	Abrēus	Lūsītānus nauarchus, circā 1480–1514.
L5.21#1	Andradium	Lūsītānus nauarchus, obiit 1552.
L5.26#1	Dāvīd	Abassīnōrum rēx 1508–1540.
L5.26#1	Helenæ	Abassīnōrum rēgīna, obiit 1522.
L5.26#1	Matthæus	Abassīnōrum lēgātus, obiit 1520.
L5.26#1	Hēnrīcum	Posteā episcopus Uticēnsis, circā 1495–1531.
L5.28#1	Lacsamana	Nōmen mūneris, nōn hominis.
L5.29#1	Onuzius	Vulgō Pati Unus, Demak rēx 1518–1521.
L5.33#1	Serrānī	Lūsītānus nauarchus, obiit 1521.
L5.34#1	Almansōrī	Tidōris rēx circā 1512–1526.
L5.34#1	Boleifī	Ternātis rēx circā 1500–1521.
L5.35#1	Occidentem	Rēctē Orientem.
L5.44#1	II	Pontifex Maximus 1503–1513.
L5.44#1	X	Pontifex Maximus 1513–1521.
L5.46#1	Vasæō	Lūsītānus episcopus, obiit 1516.
L5.46#1	Villanovānō	Comes urbis Portimão, circā 1465–1527.
L5.49#1	magistrātum	Edd. 1589, 1605: Præturam.
L5.56#1	Tōrum	Armūziæ rēx circā 1514–1522.
L5.60#1	Lemius	Lūsītānus lēgātus, circā 1485–1535.
L5.62#1	Alphōnsus	Anteā Blasius vocātus, circā 1501–1581.
L5.63#1	Thōmās	Lūsītānus pharmacopōla et lēgātus, nātus circā 1468.
L6.2#1	nōmine	Id est thea.
L6.11#1	Petauristæ	Ed. 1588: petoristæ.
L6.14#1	Philippī	Philippus II; bibliothēca ejus est in El Escorial.
L7.3#1	Solimānus	Vulgō Selman Reis, obiit 1528.
L7.5#1	Selȳmō	Turcārum rēx 1512–1520.
L7.7#1	Paracātēs	Barakat II, Mecæ prīnceps, obiit 1525.
L7.7#2	Solimānō	Turcārum rēx 1520–1566.
L7.19#1	Crisnarāō	Narsingæ rēx 1509–1529.
L7.21#1	Perestrellius	Lūsītānus nauarchus, flōruit 1514–1517.
L7.26#1	Cœlius	Lūsītānus nauarchus, nātus circā 1485, obiit 1553 vel 1554.
L7.36#1	Corrēam	Lūsītānus nauarchus, circā 1487–1566.
L7.42#1	Sala	Garcia de Sá, posteā Indiæ prætor, circā 1486–1549.
L7.57#1	Galvānī	Lūsītānus historicus et lēgātus, obiit 1517.
L7.62#1	Alvarus	Lūsītānus sacerdōs, nātus circā 1465, obiit inter 1536 et 1541.
L7.69#1	Brittō	Lūsītānus nauarchus, obiit 1521: alius ab eō, quī L7.23 obiit.
L8.1#1	Magaliānes	Lūsītānus nauarchus, circā 1480–1521.
L8.3#1	Serrānus	Nauarchus, obiit 1521.
L8.5#1	Mathānī	Lapulapu, prīnceps īnsulæ Mactan annō 1521.
L8.5#1	Fernandī	Rēctē Carolī: rēgulus Humabon.
L8.9#1	Vīcētīnus	Antonio Pigafetta, itineris scrīptor, circā 1492–1534.
L8.10#1	Cānus	Hispānus nauarchus, nātus 1486 vel 1487, obiit 1526.
L8.10#1	Vardulōrum	Gēns antīqua Hispāniæ, in hodiernā Gipuzkoa.
L8.11#1	Cingalās	Gēns īnsulæ Ceilānī (hodiē Sinhalese).
L8.23#1	Mamūdium	Rēctē Muzaffar Shah II, Gujarat rēx 1511–1526.
L8.28#1	Mocrinus	Baharēnī rēx, obiit 1521.
L8.40#1	Menesiō	Lūsītānus, Indiæ prætor, nātus ante 1488, obiit post 1539.
L8.43#1	Balochiīs	Gēns Persidis (hodiē Baloch).
L8.54#1	Mamūdium	Armūziæ rēx 1522–1534.
L8.59#1	Boahātem	Ternātis rēx 1521–1529.
L8.65#1	Brigantiō	Lūsītānus, posteā Indiæ prōrēx, 1528–1575.
L8.69#1	fascēs	Ed. 1588: faces.
L8.75#1	Mellus	Lūsītānus nauarchus, nātus circā 1480, obiit ante 1523.
L8.80#1	Menesius	Lūsītānus, Indiæ prætor, circā 1496–1526.
L8.102#1	VII	Pontifex Maximus 1523–1534.
L9.2#1	Vasæī	Lūsītānus, Indiæ prætor, nātus circā 1480, obiit 1534 vel 1538.
L9.10#1	Caprālium	Lūsītānus, posteā Indiæ prætor, nātus 1500.
L9.33#1	Carquiciānus	Hispānus nauarchus, obiit 1527.
L9.34#1	Menesius	Lūsītānus nauarchus, circā 1498–1537.
L9.50#1	Lupium	Lūsītānus historicus, circā 1500–1559.
L9.52#1	Rafus	Īdem ac Xarafus (L8.30).
L9.52#1	Tōrum	Rēctē Mamūdium: Tōrus jam obierat (L8.54).
L10.2#1	Naiteās	Gēns Indiæ (hodiē Nawayath).
L10.7#1	Jācōbus	Īdem ac Dīdacus (L10.1).
L10.9#1	Sofar	Vulgō Khoja Zufar, circā 1500–1546.
L10.13#1	Catabrunus	Posteā Geilōlī rēx circā 1536–1551.
L10.27#1	convehendum	Sīc ed. 1588, prō convehendam.
L10.39#1	Aerium	Ternātis rēx 1535–1570.
L10.45#1	Galvānī	Lūsītānus dux et historicus, circā 1490–1557.
L10.47#1	Alphōnsī	Emmanuēlis rēgis fīlius, 1509–1540.
L10.50#1	septimō	Rēctē sextō.
L10.60#1	Orientem	Rēctē Occidentem.
L10.64#1	Fernandus	Fernando Vaqueiro, obiit 1535.
L11.11#1	Baduriō	Gujarat rēx 1526–1535 et 1536–1537.
L11.15#1	Stephanus	Vascī fīlius, posteā Indiæ prætor, circā 1505–1576.
L11.16#1	Sōsa	Lūsītānus nauarchus, posteā Indiæ prætor, circā 1500–1564.
L11.16#1	Resbūtīs	Gēns Indiæ (hodiē Rajput).
L11.17#1	Crementīna	Rani Karnavati, obiit 1535.
L11.17#1	Miramudius	Humayun, Mogorum rēx 1530–1540 et 1555–1556.
L11.17#1	Tamberlane	Vulgō Timur, obiit 1405.
L11.25#1	Franciscus	Galliæ rēx 1515–1547.
L11.37#1	Mamūdium	Gujarat rēx 1537–1554; rēctē frātris fīlius.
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

**Decision:** 2026-12-24, Nathan: "Accept all". Applied.

## 2. Quantities of names (names rule, root `HUMAN.md` decided 18)

96 stems and 59 single forms. No name is marked two ways in the eight pages. Settled here:
- *Raciolum* is two towns: Raichur (book 7), *Rāciōlum* on its own language's evidence, and Rachol in Goa (book 10), which stays unmarked. So book 7 has forms rows, not a stem.
- *Acēnus* like *Pacēnus* and *Miracēnus* (`acen acēn`).
- Camphor: *cāfūræ* (book 6) and *caphūram* (book 10) are one word; the dictionaries give *caphūra*, so *cafūræ*.

**Apply:** append to `data/rules/macrons.tsv`, `approved`:
```
mamud	mamūd
hocen	hocēn
iazi	jāzi
nizamaluc	nizāmaluc
guzarat	guzarāt
mammaluc	mammalūc
dabul	dābul
bardes	bārdēs
camalcan	camālcān
onor	onōr
pangin	pangīn
ticuarin	ticuarīn
balaluan	balalvān
miracen	miracēn
timoi	timōj
machiad	machiād
bintan	bintān
camaran	camarān
nordin	nordīn
roztomacan	roztomacān
abdal	abdāl
almansor	almansōr
ternat	ternāt
tidor	tidōr
amboin	amboīn
batochin	batochīn
agacin	agacīn
lucopin	lucopīn
canton	cantōn
mandarinum	mandarīnum
sabellin	sabellīn
hoxion	hoxiōn
bancon	bancōn
selym	selȳm
paracat	paracāt
zebit	zebīt
ceilif	ceilīf
molan	molān
crisnara	crisnarā
arquic	arquīc
ancostan	ancostān
camboian	cambojān
martaban	martabān
arvan	arvān
correa	corrēa
correæ	corrēæ
calacin	calacīn
sudamicin	sudamicīn
samibelegan	samibelegān
caravel	caravēl
magalian	magaliān
mathan	mathān
sadradin	sadradīn
bardadin	bardadīn
laudin	laudīn
boahat	boahāt
bacian	baciān
paleacat	paleacāt
coulet	coulēt
maquien	maquiēn
catif	catīf
madab	madāb
madrafab	madrafāb
dofar	dofār
fonsec	fonsēc
tanah	tānah
bacanor	bacanōr
mexi	mexī
dez	dēz
bazain	bazaīn
bombain	bombaīn
azedecan	azedecān
mangalor	mangalōr
geilol	geilōl
mindana	mindanā
camiguin	camiguīn
cetigan	cetigān
siligan	siligān
pimilaran	pimilarān
uaigaman	vaigamān
tamaran	tamarān
momoi	momōj
resbut	resbūt
citor	citōr
suaquen	suāquen
alcocer	alcocēr
tamas	tamās
alucan	alucān
cazican	cazicān
driacan	driacān
crementin	crementīn
castanos	castanōs
gouean	govēān
gouea	govēa
cafur	cafūr
acen	acēn
```
In `data/decisions/maffei.forms.tsv`, set or append:
```
L5.14#1	abreo	Abrēō
L5.30#1	persona	Persōnā
L5.30#2	persona	Persōna
L5.33#1	abrei	Abrēī
L9.31#1	bactiano	Baciānō
L9.48#1	maini	Maīnī
L9.49#1	maino	Maīnō
L7.66#1	gateis	Gāteīs
L8.45#1	boti	Bōtī
L8.56#1	zenzibaris	Zanzibāris
L11.10#1	cialem	Ciālem
L11.10#1	cialensi	Ciālēnsī
L11.17#1	citor	Citōr
L5.13#1	abreus	Abrēus
L5.17#1	abreus	Abrēus
L5.31#1	abreus	Abrēus
L5.32#1	abreus	Abrēus
L5.56#1	torum	Tōrum
L5.57#1	torus	Tōrus
L5.58#1	torum	Tōrum
L5.58#1	torus	Tōrus
L5.59#1	torus	Tōrus
L5.61#1	torum	Tōrum
L7.7#1	paracates	Paracātēs
L7.12#1	avalites	Avalitēs
L8.37#1	botus	Bōtus
L8.46#1	uega	Vēga
L8.46#2	uega	Vēga
L8.47#1	uega	Vēga
L8.48#1	uega	Vēga
L8.48#2	uega	Vēga
L8.52#1	uega	Vēga
L8.63#1	friae	Frīæ
L8.65#1	frias	Frīās
L8.45#1	soarem	Xoārem
L8.22#1	torus	Tōrus
L8.28#1	toro	Tōrō
L8.28#2	toro	Tōrō
L8.29#1	torus	Tōrus
L8.30#1	torus	Tōrus
L8.36#1	toro	Tōrō
L8.37#1	toro	Tōrō
L8.37#1	torum	Tōrum
L8.42#1	torum	Tōrum
L8.42#1	toro	Tōrō
L8.46#1	tori	Tōrī
L8.49#1	torus	Tōrus
L8.52#1	torus	Tōrus
L8.53#1	toro	Tōrō
L9.52#1	torum	Tōrum
L9.53#1	toro	Tōrō
L9.49#1	mainum	Maīnum
L9.59#1	ciales	Ciāles
L10.37#1	velosus	Velōsus
L11.68#1	torum	Tōrum
L7.63#1	raciolum	Rāciōlum
L7.65#1	raciolum	Rāciōlum
L7.65#2	raciolum	Rāciōlum
L7.68#1	raciolum	Rāciōlum
```

**Decision:** 2026-12-24, Nathan: "Accept all". Applied.

## 3. One place, one form (`works/maffei/HUMAN.md` decided 7)

*Soarem* → *Xoārem* (8.45; Sohar, settled 3.43); *Zenzibāris* → *Zanzibāris* (8.56; settled 1.75, 2.41); *Bactiānō* → *Baciānō* (9.31; six times against two in the whole work).

**Settled books, not yet in a release (4 words):** *Quexomen* → *Queixomen* (3.56; three times against one in the whole work); *Abdalæ*, *Abdala* → *Abdālæ*, *Abdāla* (3.19); *Gangeticī* → *Gangēticī* (2.26, as 4.35 and 9.22).
Also three rows of `maffei.notes.tsv` (1.50) still say *Abassinōrum*, where the settled text already has *Abassīnōrum*.

**Apply:** the forms and layout rows of 8.45, 8.56, 9.31; in `text/L2.xml` and `text/L3.xml` the four words, each matched once; the rows `quexome` and `gangeticus` of `places.tsv`; the three rows of `maffei.notes.tsv`.

**Decision:** 2026-12-24, Nathan: "Accept all". Applied.

## 4. Places (157 rows)

The index of places and the maps are made from these. **34 names are left out**, because nobody could say where they are (their rows stay in the eight pages): an index entry "unidentified" helps no reader. *Sanga* is Mewar (book 11's evidence); *Gogala* is Ghoghla, now stated by a source.

**Apply:** append to `data/places.tsv`:
```
cambaja	Cambaja	Cambajæ Cambaja Cambaicæ Cambajānum Cambaicum Cambajam	L4.1	Gujarat (the Gujarat Sultanate)	India	23.22	72.655	region	stated	https://en.wikipedia.org/wiki/Gujarat ; https://en.wikipedia.org/wiki/Battle_of_Diu	The Portuguese called Gujarat Cambaia. The coordinates are the modern state's.
mandoa	Mandoa	Mandoam Mandoō Mandoum	L4.1	Mandu (the Malwa Sultanate)	India	22.3353	75.4158	region	inferred	https://en.wikipedia.org/wiki/Mandu,_Madhya_Pradesh ; https://en.wikipedia.org/wiki/Malwa_Sultanate	By the name and by lying east of Gujarat.
gedrosia	Gedrōsiī	Gedrōsiōs	L4.1	Makran coast	Pakistan and Iran	25.3054	60.6411	region	inferred	https://en.wikipedia.org/wiki/Makran	Named by the people, "Nautacōs seu Gedrōsiōs", west of Gujarat. That Gedrosia is Makran is general knowledge, not read.
sanga	Sanga	Sangæ Sangam	L4.1	Mewar	India			region	inferred	https://en.wikipedia.org/wiki/Mewar ; https://en.wikipedia.org/wiki/Rani_Karnavati	The kingdom of Rana Sanga, whose name Maffei gives to the country. Capital Citōr (11.17).
decania	Decania	Decaniō Decania Decanī Decanium Decanæ	L3.19	Deccan	India	15	77	region	stated	https://en.wikipedia.org/wiki/Deccan_Plateau	First named by its people (Decaniī).
cilicia	Cilicia	Ciliciam Ciliciā	L4.2	Cilicia	Turkey	36.985	35.12	region	stated	https://en.wikipedia.org/wiki/Cilicia	
rhodus	Rhodus	Rhodiæ Rhodiō	L4.2	Rhodes	Greece	36.17	27.92	isles	stated	https://en.wikipedia.org/wiki/Rhodes	Named only in Rhodia mīlitia and Rhodium mare.
pelusium	Pēlūsium	Pēlūsium	L4.2	Pelusium	Egypt	31.0417	32.545	town	stated	https://en.wikipedia.org/wiki/Pelusium	
dium	Dīum	Dīum Diēnsibus Dīō Dīī Diēnsēs Diēnsis	L4.3	Diu	India	20.7158	70.9858	isles	stated	https://en.wikipedia.org/wiki/Diu,_India ; https://en.wikipedia.org/wiki/Battle_of_Diu	Island and town.
gogala	Gogala seu Rumepolis	Gogala Rumepolis Rumæpolim Rumæpolī	L4.4	Ghoghla, opposite Diu	India			town	stated	https://en.wikipedia.org/wiki/Siege_of_Diu_(1538)	The mainland town opposite Diu.
byzantium	Bȳzantium	Bȳzantiō	L4.4	Istanbul (Constantinople)	Turkey	41.0125	28.98	town	stated	https://en.wikipedia.org/wiki/Constantinople	
ciaulum	Ciaulum	Ciaulum Ciaulō	L4.5	Chaul	India	18.5461	72.9272	town	stated	https://en.wikipedia.org/wiki/Chaul ; https://en.wikipedia.org/wiki/Battle_of_Chaul	
dabulum	Dābulum	Dābulum Dābulī Dābulō	L4.19	Dabhol	India	17.5868	73.1752	town	stated	https://en.wikipedia.org/wiki/Dabhol ; https://en.wikipedia.org/wiki/Battle_of_Diu	
capua	Capua	Capuam	L4.27	Capua	Italy			town	stated	https://en.wikipedia.org/wiki/Capua	Only as a comparison. The article read gives no coordinates.
tomarium	Nabantia seu Tomarium	Nabantiam Tomarium	L4.28	Tomar (the Convent of Christ)	Portugal	39.6047	-8.4175	town	stated	https://en.wikipedia.org/wiki/Convent_of_Christ_(Tomar)	
baticala	Baticala	Baticalæ Baticalā	L4.29	Bhatkal	India	13.967	74.567	town	stated	https://en.wikipedia.org/wiki/Bhatkal ; https://en.wikipedia.org/wiki/Battle_of_Diu	
surratum	Surratum	Surratum	L4.35	Surat	India	21.205	72.84	town	inferred	https://en.wikipedia.org/wiki/Surat	By the name, on the coast of Cambaja.
somatra	Somatra	Somatram Somatrā Somatræ Somatra	L1.46	Sumatra	Indonesia	0	102	isles	stated	https://en.wikipedia.org/wiki/Sumatra	First named in book 1, without a row.
sicilia	Sicilia	Siciliam Siciliēnsis	L4.35	Sicily	Italy	37.5	14	isles	stated	https://en.wikipedia.org/wiki/Sicily	Only as a comparison.
aetna	Ætna	Ætnæ	L4.36	Mount Etna	Italy	37.755	14.995	mountains	stated	https://en.wikipedia.org/wiki/Mount_Etna	Only as a comparison.
pedir	Pedir	Pedirēnsī	L4.37	Pidie (Pedir)	Indonesia	4.6667	96	region	stated	https://en.wikipedia.org/wiki/Pidie_Regency ; https://en.wikipedia.org/wiki/Capture_of_Malacca_(1511)	Named only by its king.
sion	Sion	Sionis Sioniī	L4.37	Siam (the Ayutthaya Kingdom)	Thailand			region	stated	https://en.wikipedia.org/wiki/Ayutthaya_Kingdom	Once Sion seu Sabannus.
java	Java	Javā Javæ Javam	L1.46	Java	Indonesia	-7.4917	110.0044	isles	stated	https://en.wikipedia.org/wiki/Java	In 1.46 and 5.29 two islands, a greater and a lesser. Which the lesser is, is not settled.
ticuarina	Ticuarīna īnsula	Ticuarīnō	L4.45	Tiswadi (the island of Goa)	India	15.4986	73.8293	isles	inferred	https://en.wikipedia.org/wiki/Tiswadi_taluka	By the sense: the island on which Goa stands.
onor	Onor	Onōris Onōre Onōrem	L4.46	Honavar	India	14.28	74.4439	town	stated	https://en.wikipedia.org/wiki/Honnavar ; https://pt.wikipedia.org/wiki/Conquista_portuguesa_de_Goa	
panginum	Pangīnum	Pangīnum Pangīnō	L4.47	Panjim (Panaji)	India	15.4989	73.8278	town	stated	https://en.wikipedia.org/wiki/Panaji ; https://pt.wikipedia.org/wiki/Conquista_portuguesa_de_Goa	A fort in Maffei.
bardesium	Bārdēsium	Bārdēsium Bārdēsiō	L4.47	Bardez (the mainland opposite Panjim)	India	15.5894	73.8183	region	inferred	https://en.wikipedia.org/wiki/Bardez_taluka	A fort in Maffei; which one is not settled. The coordinates are the district's.
narsinga	Narsinga	Narsingæ Narsingānō	L4.48	Vijayanagara Empire	India	15.3333	76.46	region	stated	https://en.wikipedia.org/wiki/Vijayanagara_Empire ; https://en.wikipedia.org/wiki/Vijayanagara	The coordinates are the capital's.
palmula	Palmula	Palmulānō	L4.62	Palmela	Portugal	38.5667	-8.9	town	inferred	https://en.wikipedia.org/wiki/Palmela	By the name. Named only in the adjective.
compostella	Compostella	Compostellānō	L4.62	Santiago de Compostela	Spain	42.8778	-8.5444	town	stated	https://en.wikipedia.org/wiki/Santiago_de_Compostela	Named only in the adjective.
callaica	Callaica terra	Callaicæ	L4.62	Galicia	Spain	42.8	-7.9	region	stated	https://en.wikipedia.org/wiki/Galicia_(Spain)	
pacensis	Pācēnsis urbs	Pācēnsī Bejānum	L5.2	Beja	Portugal	38.0333	-7.8833	town	stated	https://en.wikipedia.org/wiki/Beja,_Portugal	Named only in the adjectives Pācēnsis and Bejānus.
pacenus	Pacēnum rēgnum	Pacēnō Pacēnī Pacēnum	L5.3	Pasai (Samudera Pasai)	Indonesia			region	stated	https://en.wikipedia.org/wiki/Samudera_Pasai_Sultanate ; https://en.wikipedia.org/wiki/Capture_of_Malacca_(1511)	On the north coast of Sumatra. No coordinates in the article read.
panensis	Panēnsis urbs	Panēnsium Panēnsis Panis	L5.5	Pahang	Malaysia			region	inferred	https://en.wikipedia.org/wiki/Pahang	By the name. No coordinates in the article read.
bintanum	Bintānum īnsula	Bintānum Bintānī	L5.15	Bintan	Indonesia	1.0767	104.5003	isles	stated	https://en.wikipedia.org/wiki/Bintan_Island	Island and town.
benestarinum	Benestarīnum	Benestarīnum Benestarīnō Benestarīnī	L5.18	Benastarim, on the island of Goa	India			town	stated	https://en.wikipedia.org/wiki/Rasul_Khan	The fort of the siege of 1512. No coordinates in the article read.
aquaelupiae	Aquæ Lupiæ	Lupiās	L5.24	Guadalupe (the monastery)	Spain	39.4528	-5.3275	town	inferred	https://en.wikipedia.org/wiki/Monastery_of_Saint_Mary_of_Guadalupe	By the name, the shrine of the Virgin and the position: "old Lusitania" is Extremadura.
muar	Muar fl.	Muaris	L5.28	Muar River	Malaysia	2.05	102.5667	river	stated	https://en.wikipedia.org/wiki/Muar_River	The coordinates are the river mouth's. The Muar of 5.34 (Batochina Muaris) is another.
bengala	Bengāla	Bengālā	L1.46	Bengal	India and Bangladesh			region	stated	https://en.wikipedia.org/wiki/Bengal	First named in book 1, without a row.
agacinum	Agacīnum	Agacīnum	L5.31	Gresik	Indonesia	-7.1539	112.6561	town	inferred	https://en.wikipedia.org/wiki/Gresik_Regency ; https://en.wikipedia.org/wiki/Francisco_Serr%C3%A3o	The second article has the ships at Gresik on this voyage.
amboinum	Amboīnum īnsula	Amboīnum	L5.31	Ambon	Indonesia	-3.6381	128.1172	isles	stated	https://en.wikipedia.org/wiki/Ambon_Island	
rucutellum	Rucutellum	Rucutellī Rucutellānīs Rucutellānī Rucutellō	L5.33	town in Hitu, northern Ambon	Indonesia			town	inferred	https://en.wikipedia.org/wiki/Francisco_Serr%C3%A3o	The article has Serrão landed in Hitu.
veranula	Veranula	Veranulā	L5.34	Luhu, on the Hoamoal Peninsula of Seram	Indonesia			town	inferred	https://en.wikipedia.org/wiki/Francisco_Serr%C3%A3o	The article has Hitu at war with Luhu.
batochinamuar	Batochīna Muaris	Batochīnæ	L5.34	Seram	Indonesia	-3.1333	129.5	isles	inferred	https://en.wikipedia.org/wiki/Seram_Island ; https://en.wikipedia.org/wiki/Francisco_Serr%C3%A3o	Follows from Veranula.
ternates	Ternātes	Ternātis Ternātem Ternātēnsī	L5.34	Ternate	Indonesia	0.78	127.3819	isles	stated	https://en.wikipedia.org/wiki/Ternate	
tidoris	Tidōris	Tidōris Tidōrēnsēs	L5.34	Tidore	Indonesia	0.6833	127.4	isles	stated	https://en.wikipedia.org/wiki/Tidore	
mauricabatochina	Batochīna Maurica	Batochīna Mauricam	L5.35	Halmahera	Indonesia	0.65	127.9	isles	inferred	https://en.wikipedia.org/wiki/Halmahera	Maffei puts it west of the Moluccas; Halmahera lies east of them.
camaranum	Camarānum īnsula	Camarānum	L5.40	Kamaran	Yemen	15.35	42.59	isles	stated	https://en.wikipedia.org/wiki/Kamaran	
mehum	Mehum īnsula	Mehum	L5.42	Perim (Mayyun)	Yemen	12.66	43.42	isles	inferred	https://en.wikipedia.org/wiki/Perim	By the position in the strait and the Arabic name.
ligustica	Ligustica ōra	Ligusticæ	L5.45	coast of Liguria	Italy	44.45	8.7667	coast	stated	https://en.wikipedia.org/wiki/Liguria	
igaeditana	Igæditāna urbs	Igæditānō	L5.46	Guarda (the see of Idanha-a-Velha, ancient Egitânia)	Portugal	40.5333	-7.3333	town	inferred	https://en.wikipedia.org/wiki/Guarda,_Portugal ; https://en.wikipedia.org/wiki/Idanha-a-Velha ; https://pt.wikipedia.org/wiki/Pedro_Vaz_Gavi%C3%A3o	Named only by its bishop, who was bishop of Guarda.
villanova	Villa Nova	Villanovānō	L5.46	Portimão	Portugal	37.1369	-8.5383	town	stated	https://en.wikipedia.org/wiki/Portim%C3%A3o ; https://pt.wikipedia.org/wiki/Martinho_de_Castelo_Branco	Formerly Vila Nova de Portimão. Named only by its count.
camparis	Camparis	Camparis Camparāna Camparānī	L5.49	Kampar	Indonesia	0.469	103.145	region	stated	https://en.wikipedia.org/wiki/Kampar_River ; https://en.wikipedia.org/wiki/Capture_of_Malacca_(1511)	The coordinates are the river's.
lingua	Lingua	Linguæ Linguānus	L5.50	Lingga	Indonesia	-0.2667	104.4833	isles	inferred	https://en.wikipedia.org/wiki/Lingga_Regency	By the name.
siacanus	Siacāna urbs	Siacānum Siacānō	L5.55	Siak	Indonesia	0.7956	102.0519	town	inferred	https://en.wikipedia.org/wiki/Siak_Sri_Indrapura	By the name. Named only by its ruler.
cina	Sīnæ seu Cina	Sīnārum Sīnīs Sīnæ Sīnās Sīna Sīnam Cinam	L1.46	China	China	35	103	region	stated	https://en.wikipedia.org/wiki/China	Maffei mostly names the people; Cina is the common name of his day. First named in book 1, without a row. The coordinates are the country's.
japonia	Japoniī	Japoniōs	L1.46	Japan	Japan	36	138	isles	stated	https://en.wikipedia.org/wiki/Japan	Named by the people. First named in book 1, without a row. The coordinates are the country's.
camboja	Camboja	Cambojæ Cambojānam	L1.46	Cambodia	Cambodia	12.5	105	region	stated	https://en.wikipedia.org/wiki/Cambodia	First named in book 1, without a row. The coordinates are the country's.
escorial	Laurentiāna bibliothēca	Laurentiānā	L6.14	El Escorial	Spain	40.59	-4.15	town	inferred	https://en.wikipedia.org/wiki/El_Escorial	King Philip's library, not the Laurentian library in Florence.
canton	Canton	Cantōnis Cantōnem	L6.34	Guangzhou (Canton)	China	23.13	113.26	town	stated	https://en.wikipedia.org/wiki/Guangzhou	Nominative not printed.
cantonia	Cantōnia	Cantōnia Cantōniæ	L6.34	Guangdong	China	23.4	113.5	region	inferred	https://en.wikipedia.org/wiki/Guangdong	The province whose capital is Canton.
tamum	Tamum	Tamum	L6.46	Tamão, an island off the Pearl River; site not settled	China			isles	stated	https://en.wikipedia.org/wiki/Tam%C3%A3o ; https://en.wikipedia.org/wiki/Battle_of_Tunmen	Nominative doubtful (Tamum or Tamus). Nei Lingding, Chek Lap Kok and Lantau have been proposed.
gidda	Gidda	Gidda Giddæ Giddam Giddā	L7.1	Jeddah	Saudi Arabia	21.5433	39.1728	town	stated	https://en.wikipedia.org/wiki/Jeddah	
mitylenae	Mitylēnæ	Mitylēnæus	L7.3	Mytilene (Lesbos)	Greece	39.1036	26.5547	town	stated	https://en.wikipedia.org/wiki/Mytilene ; https://en.wikipedia.org/wiki/Selman_Reis	Named only in the adjective; the article on the man has the island, Lesbos.
elach	Elach	Elach	L7.4	Lahej?	Yemen	13.05	44.8833	town	inferred	https://en.wikipedia.org/wiki/Lahej	By the name and the nearness to Aden. Maffei makes it the capital of the king of Aden, which the article does not say.
zebitum	Zebītum	Zebītum Zebītō Zebītānō Zebītānīs	L7.5	Zabid	Yemen	14.2	43.3167	town	stated	https://en.wikipedia.org/wiki/Zabid	
ceilifum	Ceilīfum	Ceilīfō Ceilīfānōrum	L7.11	As-Salif	Yemen	15.3108	42.6731	town	inferred	https://en.wikipedia.org/wiki/As-Salif	By the name and the place: a village on the coast facing Kamaran.
avalites	Avalitēs seu Zeila	Avalitēs Zeila Zeilānā Zeilānī Zeilānō Zeilānum Zeilānus	L7.12	Zeila	Somalia (Somaliland)	11.3539	43.4731	town	stated	https://en.wikipedia.org/wiki/Zeila	Maffei gives both names; most modern scholars also identify Avalites with Zeila.
ponda	Ponda	Ponda Pondam	L7.14	Ponda	India	15.4028	74.0078	town	stated	https://en.wikipedia.org/wiki/Ponda,_Goa	
hudia	Hudia	Hudiam Hudiā	L7.26	Ayutthaya	Thailand	14.3478	100.5606	town	inferred	https://en.wikipedia.org/wiki/Phra_Nakhon_Si_Ayutthaya_(city)	Maffei: the capital of the kingdom of Siam.
patani	Patanī	Patanīs	L7.27	Patani (Pattani)	Thailand	6.8678	101.25	region	stated	https://en.wikipedia.org/wiki/Patani_Kingdom ; https://en.wikipedia.org/wiki/Pattani_province	Named by the people. The coordinates are the modern province's.
pagus	Pāgus seu Pagodes	Pāgum Pāgō Pagodem	L7.29	Pago, on the Muar river (Pagoh?)	Malaysia	2.15	102.7667	town	inferred	https://en.wikipedia.org/wiki/Battle_of_Pago ; https://en.wikipedia.org/wiki/Pagoh	The article on the battle has Pago; that it is modern Pagoh is by the name and the river.
columbanum	Columbānum	Columbānī Columbānam Columbānus Columbānum	L7.30	Colombo	Sri Lanka	6.9344	79.8428	town	inferred	https://en.wikipedia.org/wiki/Colombo	Named only by its king and coast.
martabanum	Martabānum	Martabānum	L7.36	Mottama (Martaban)	Myanmar	16.53	97.6022	town	stated	https://en.wikipedia.org/wiki/Mottama	
calacinum	Calacīnum	Calacīnum	L7.51	Kelshi?	India			town	inferred	https://en.wikipedia.org/wiki/Kelashi	By the name: a seaside village in the same district as Dabhol. The article read gives no coordinates.
meten	Meten	Meten	L7.55	Maydh (Mette)?	Somalia (Somaliland)	11.005	47.11	town	inferred	https://en.wikipedia.org/wiki/Maydh	By the name (the article has the spelling Mette) and the course from Cape Guardafui to the strait.
mazua	Mazua	Mazua	L7.58	Massawa	Eritrea	15.6092	39.4453	isles	stated	https://en.wikipedia.org/wiki/Massawa ; https://pt.wikipedia.org/wiki/Ma%C3%A7u%C3%A1	Maffei makes it the ancient Ptolemāis ferārum, whose site is unidentified (https://en.wikipedia.org/wiki/Ptolemais_Theron).
arquicum	Arquīcum	Arquīcō Arquīcī Arquīcānō Arquīcum	L7.58	Hergigo (Arkiko)	Eritrea			town	stated	https://en.wikipedia.org/wiki/Hergigo	The article read gives no coordinates; on the mainland across from Massawa.
visio	Vīsiōnis ædēs	Vīsiōnis	L7.59	Debre Bizen monastery?	Eritrea	15.3333	39.0833	town	inferred	https://en.wikipedia.org/wiki/Debre_Bizen	By the nearness to Massawa and the sound of Bizen, taken for "vision": a guess that no page read confirms.
raciolum	Rāciōlum	Rāciōlum	L7.63	Raichur	India	16.2	77.37	town	stated	https://en.wikipedia.org/wiki/Raichur ; https://en.wikipedia.org/wiki/Battle_of_Raichur	
acenum	Acenum	Acenus Acenum Acena	L7.42	Aceh (Banda Aceh)	Indonesia	5.55	95.3175	town	stated	https://en.wikipedia.org/wiki/Battle_of_Aceh_(1521) ; https://en.wikipedia.org/wiki/Banda_Aceh	The king (Acenus) is named in 7.42, the town in 7.72. Whether the Acenī of 4.37 are the same is open (L4-names-notes.md).
baetis	Bætis fl.	Bætī	L8.2	Guadalquivir	Spain	36.7833	-6.35	river	stated	https://en.wikipedia.org/wiki/Guadalquivir	Map point: the coordinates of the page (the mouth).
julianus	Sānctī Jūliānī fl.	Jūliānī	L8.2	Puerto San Julián	Argentina	-49.3	-67.7167	bay	stated	https://en.wikipedia.org/wiki/Puerto_San_Juli%C3%A1n	Maffei has a river at 50 degrees; the page has a harbour at 49°18′ S.
euripus	Eurīpus (Magellan's strait)	eurīpus eurīpō	L8.3	Strait of Magellan	Chile	-54	-71	strait	stated	https://en.wikipedia.org/wiki/Strait_of_Magellan	Maffei says only that it was named after its finder (8.4).
subum	Subum īnsula	Subum	L8.5	Cebu	Philippines	10.32	123.75	isles	stated	https://en.wikipedia.org/wiki/Cebu ; https://en.wikipedia.org/wiki/Rajah_Humabon	
mathanus	Mathānus	Mathānī	L8.5	Mactan	Philippines	10.3	123.9667	isles	stated	https://en.wikipedia.org/wiki/Mactan ; https://en.wikipedia.org/wiki/Battle_of_Mactan	Nominative doubtful (Mathānus or Mathānum). Named by its king.
vicetia	Vīcētia	Vīcētīnus	L8.9	Vicenza	Italy	45.55	11.55	town	stated	https://en.wikipedia.org/wiki/Vicenza	Named only by its citizen (Pigafetta).
guetaria	Guetaria	Guetariā	L8.10	Getaria	Spain	43.3044	-2.2036	town	stated	https://en.wikipedia.org/wiki/Getaria,_Spain	Elcano's birthplace.
pyrenaeus	Pyrēneus	Pyrēneum	L8.10	Pyrenees	Spain and France	42.7	0.6	mountains	stated	https://en.wikipedia.org/wiki/Pyrenees	
novahispania	Nova Hispānia	Hispāniā	L8.10	New Spain (Mexico)	North America			region	stated	https://en.wikipedia.org/wiki/New_Spain	No coordinates read.
madaba	Madāba	Madāba	L8.20	Champaner (Muhammadabad)	India (Gujarat)	22.4859	73.5371	town	inferred	https://en.wikipedia.org/wiki/Champaner ; https://en.wikipedia.org/wiki/Siege_of_Diu_(1538)	The first page: Mahmud Begada renamed Champaner Muhammadabad and moved the capital there from Ahmedabad. The second: the army of 1538 gathered at Champaner, where Maffei (L11.37-38) has Madāba.
catifa	Catīfa	Catīfā	L8.36	Qatif	Saudi Arabia	26.556	49.996	town	stated	https://en.wikipedia.org/wiki/Qatif ; https://en.wikipedia.org/wiki/Muqrin_ibn_Zamil	
madrafaba	Madrafāba	Madrafābam	L8.38	Jafrabad	India (Gujarat)	20.8667	71.3667	town	inferred	https://en.wikipedia.org/wiki/Jafrabad	Inferred from the distance: Maffei, 25 miles beyond Diu; at 11.45 its harbour is five leagues beyond Diu; between the two pages' coordinates about 43 km. The name (Muzaffarabad?) is on no page read.
pemba	Pemba	Pembæ	L8.56	Pemba Island	Tanzania	-5.1667	39.7833	isles	stated	https://en.wikipedia.org/wiki/Pemba_Island	
querimba	Querimba	Querimbam	L8.56	Quirimbas Islands	Mozambique	-12.1467	40.5725	isles	stated	https://en.wikipedia.org/wiki/Quirimbas_Islands	Maffei means one island (Quirimba); the coordinates are the archipelago's.
bacianum	Baciānum īnsula	Baciānum	L8.58	Bacan	Indonesia	-0.615	127.515	isles	stated	https://en.wikipedia.org/wiki/Bacan_Islands ; https://en.wikipedia.org/wiki/Sultanate_of_Bacan	Printed Bactiano at L9.31.
paleacate	Paleacāte	Paleacāte	L8.65	Pulicat	India (Tamil Nadu)	13.4177	80.3185	town	stated	https://en.wikipedia.org/wiki/Pulicat	
daia	Daia	Daiānum Daiānus	L8.67	Daya, in Aceh	Indonesia (Sumatra)			region	stated	https://en.wikipedia.org/wiki/Ali_Mughayat_Syah	Named only by its ruler; the nominative is ours. No coordinates read.
mariacum	Mariacum	Mariacum	L8.78	Marieko, on Tidore	Indonesia			town	stated	https://en.wikipedia.org/wiki/Al-Mansur_of_Tidore	No coordinates read.
maquienum	Maquiēnum īnsula	Maquiēnum	L8.78	Makian	Indonesia	0.3333	127.3667	isles	stated	https://en.wikipedia.org/wiki/Makian	
couletum	Coulētum	Coulētum	L8.82	Koyilandy (Coulete)	India (Kerala)	11.439	75.695	town	stated	https://en.wikipedia.org/wiki/Koyilandy	The page gives Coulete as an old name. The row pandarana has the same modern town and point.
celebes	Celebes	Celebes	L8.101	Sulawesi (Celebes)	Indonesia	-2	121	isles	stated	https://en.wikipedia.org/wiki/Sulawesi	Maffei: Celebes populōs, the people.
sequeriae	Gometiī Sequeriæ īnsula	Sequeriæ	L8.101	Ulithi	Micronesia	9.97	139.67	isles	inferred	https://en.wikipedia.org/wiki/Gomes_de_Sequeira ; https://en.wikipedia.org/wiki/Ulithi	The identification is W. A. Lessa's (1975), as the first page reports it.
dofar	Dofar	Dofārem	L8.102	Dhofar (the ruins at Al-Baleed, Salalah)	Oman	17.0064	54.1306	town	stated	https://en.wikipedia.org/wiki/Al-Baleed_Archaeological_Park ; https://en.wikipedia.org/wiki/Dhofar	
dalaca	Dalaca	Dalaca	L8.102	Dahlak Archipelago	Eritrea	15.8333	40.2	isles	stated	https://en.wikipedia.org/wiki/Dahlak_Archipelago	
bononia	Bonōnia	Bonōniæ	L8.102	Bologna	Italy	44.4939	11.3428	town	stated	https://en.wikipedia.org/wiki/Bologna	
bacanor	Bacanor	Bacanōris	L9.3	Barkur	India (Karnataka)	13.4668	74.7498	river	inferred	https://en.wikipedia.org/wiki/Barkur	A river and a town of one name. The page does not give the Portuguese name Bacanor: the identification is from general knowledge.
ugentana	Ugentāna	Ugentānam	L9.19	Johor	Malaysia	1.4794	103.7264	region	inferred	https://en.wikipedia.org/wiki/Johor_Sultanate	Malay Ujong Tanah for Johor is from general knowledge; the page does not have it. The coordinates are the page's for the sultanate.
sunda	Sunda	Sunda Sundam Sundæ	L9.21	Sunda Kelapa (Jakarta)	Indonesia (Java)	-6.1239	106.8086	town	inferred	https://en.wikipedia.org/wiki/Sunda_Kelapa	The page: the main port of the Sunda Kingdom. Maffei calls Sunda a town.
tolocum	Tolocum	Tolocum	L9.41	Toluko (Fort Tolukko), Ternate	Indonesia	0.8139	127.3881	town	inferred	https://en.wikipedia.org/wiki/Fort_Tolukko	Inferred by the name; Maffei has a village four miles from the town.
catua	Catua	Catuæ Catuam	L9.45	Chettuva	India (Kerala)	10.5583	76.0347	river	stated	https://en.wikipedia.org/wiki/Chettuva	The page: Portuguese Chatuá. A river (9.45) and a village (9.46).
termapatanum	Termapatanum	Termapatanum	L9.45	Dharmadom (Dharmapattanam)	India (Kerala)	11.7935	75.4709	town	stated	https://en.wikipedia.org/wiki/Dharmadom	Maffei has the battle in sight of Cananor, which fits.
porca	Porca	Porcam	L9.46	Purakkad	India (Kerala)			town	inferred	https://en.wikipedia.org/wiki/Purakkad	The page does not give the Portuguese name Porca. No coordinates read.
bombainum	Bombaīnum	Bombaīnum	L9.48	Mumbai (Bombay harbour)	India (Maharashtra)	19.0761	72.8775	bay	stated	https://en.wikipedia.org/wiki/Mumbai ; https://en.wikipedia.org/wiki/Gujarati%E2%80%93Portuguese_conflicts	The coordinates are the city's.
mainus	Maīnus fl.	Maīnī Maīnum Maīnō	L9.48	Mahim Creek	India (Mumbai)	19.035	72.84	river	inferred	https://en.wikipedia.org/wiki/Mahim ; https://en.wikipedia.org/wiki/Mahim_Bay	Inferred by the name. The page on the conflicts puts the defeat in the Nagothana river.
nagotane	Nagotane	Nagotanem	L9.49	Nagothane	India (Maharashtra)	18.53	73.13	river	stated	https://en.wikipedia.org/wiki/Nagothane	A river at 9.56.
tanaha	Tānaha	Tānaham	L9.49	Thane	India (Maharashtra)	19.1972	72.9722	town	stated	https://en.wikipedia.org/wiki/Thane	
bazainum	Bazaīnum	Bazaīnum	L9.49	Vasai (Bassein)	India (Maharashtra)	19.47	72.8	town	stated	https://en.wikipedia.org/wiki/Vasai	
ciales	Ciāles fl.	Ciāles	L9.59	Chaliyar (at Chaliyam, Portuguese Chale)	India (Kerala)	11.16	75.8	river	inferred	https://en.wikipedia.org/wiki/Chaliyar ; https://en.wikipedia.org/wiki/Chaliyam	Nominative doubtful. Book 11 has the town, Cialis (11.10).
rainelum	Rainelum	Rainelum Rainelānī	L10.1	Rander	India	21.2189	72.7962	town	stated	https://en.wikipedia.org/wiki/Rander ; https://en.wikipedia.org/wiki/Gujarati%E2%80%93Portuguese_conflicts	The second article has António da Silveira destroy Surat and Rander in 1530.
damanum	Damanum	Damanum Damanō Damanī	L10.5	Daman	India	20.4169	72.8383	town	stated	https://en.wikipedia.org/wiki/Daman,_India ; https://en.wikipedia.org/wiki/Gujarati%E2%80%93Portuguese_conflicts	
agazinum	Agazinum	Agazinum	L10.5	Agashi	India			town	inferred	https://en.wikipedia.org/wiki/Siege_of_Diu_(1531)	By the name: the article lists Agashi among the towns sacked on this coast in those years. No coordinates read.
mangalor	Mangalōr	Mangalōrem	L10.8	Mangaluru (Mangalore)	India	12.8717	74.8425	town	stated	https://en.wikipedia.org/wiki/Mangalore	On the Malabar side; the Mangalōr of 11.11 and 11.32 is Mangrol in Gujarat.
geilolum	Geilōlum	Geilōliī Geilōlius Geilōlium Geilōlī Geilōlum Geilōliō	L10.13	Jailolo	Indonesia			region	stated	https://en.wikipedia.org/wiki/Sultanate_of_Jailolo	Kingdom and town on the west side of Halmahera. No coordinates in the article read.
mauricae	Mauricæ īnsulæ seu Morum	Mauricæ Mauricās Mauricīs Morum Morō	L10.14	Moro: Morotai and the coast of northern Halmahera	Indonesia	2.3	128.4	isles	stated	https://en.wikipedia.org/wiki/North_Halmahera_Regency ; https://en.wikipedia.org/wiki/Morotai	The coordinates are Morotai's.
tabona	Tabona	Tabonam Tabonā	L10.21	Tobona, a village on Ternate	Indonesia			town	stated	https://en.wikipedia.org/wiki/Dayal_of_Ternate	The article tells the same story. No coordinates read.
borneum	Bornēum īnsula	Bornēum	L1.46	Borneo	Malaysia, Indonesia and Brunei	0	114	isles	stated	https://en.wikipedia.org/wiki/Borneo	First named in book 1, without a row.
borneumurbs	Bornēum urbs	Bornēum	L10.25	Brunei (the old capital)	Brunei	4.5	114.6667	town	inferred	https://en.wikipedia.org/wiki/Sultanate_of_Brunei_(1368%E2%80%931888) ; https://en.wikipedia.org/wiki/Brunei	The king's city, after which Maffei says the island is named. The coordinates are the country's.
mindanaum	Mindanāum	Mindanāum Mindanāō	L10.40	Mindanao	Philippines	8	125	isles	stated	https://en.wikipedia.org/wiki/Mindanao	
siriagum	Siriagum	Siriagum	L10.40	Surigao?	Philippines			town	inferred	https://en.wikipedia.org/wiki/Surigao	By the name and the nearness to Mindanao. No coordinates read.
papuae	Papuæ īnsulæ	Papuarum Papuās	L10.41	Raja Ampat Islands	Indonesia	-0.2333	130.5079	isles	inferred	https://en.wikipedia.org/wiki/Raja_Ampat_Islands	By the names of the four kings; the article has Waigeo and Waigama among the old kingdoms.
vaigamanus	Vaigamānus	Vaigamānō	L10.41	Waigama	Indonesia			region	inferred	https://en.wikipedia.org/wiki/Raja_Ampat_Islands	Named by its king. No coordinates read.
vaigeus	Vaigeus	Vaigeō	L10.41	Waigeo	Indonesia	-0.2	130.8333	isles	inferred	https://en.wikipedia.org/wiki/Waigeo	Named by its king.
macazar	Macazar	Macazare Macazar Macazarēs Macazarēnsī	L10.59	Sulawesi (the Makassar country)	Indonesia	-2	121	isles	inferred	https://en.wikipedia.org/wiki/Sulawesi ; https://en.wikipedia.org/wiki/Makassar	Maffei takes it for an island of its own, apart from the Celebii, and puts it east of the Moluccas. The coordinates are Sulawesi's.
butuanius	Butuanius rēx	Butuanius	L10.63	Butuan	Philippines	8.948	125.543	town	inferred	https://en.wikipedia.org/wiki/Butuan	Named by its king.
camiguinus	Camiguīnus rēx	Camiguīnus	L10.63	Camiguin	Philippines	9.17	124.72	isles	inferred	https://en.wikipedia.org/wiki/Camiguin	Named by its king. Maffei puts it in Mindanao; it is an island off the coast.
salsetagoa	Salsetāna portōria	Salsetāna	L10.65	Salcete, in Goa	India	15.2125	74.0732	region	inferred	https://en.wikipedia.org/wiki/Salcete	By the company of Bardez. Not the Salsetānæ īnsulæ of 11.17, which are at Mumbai.
rachol	Raciolum (Goa)	Raciolum Raciolānīs Raciolāna	L10.66	Rachol	India	15.3081	74.0053	town	stated	https://en.wikipedia.org/wiki/Rachol	The fort built by the Portuguese in Salcete. Not the Raciolum of 7.63, which is Raichur.
betele	Betele īnsula	Betelem Betele Betelānam	L11.2	Shiyal Bet	India			isles	stated	https://en.wikipedia.org/wiki/Siege_of_Diu_(1531)	The article: Siyâl Bet, in Barros "Ilha de Bet", taken shortly before the attack on Diu. No coordinates read.
goga	Goga	Gogā	L11.9	Ghogha	India	21.68	72.28	town	stated	https://en.wikipedia.org/wiki/Ghogha ; https://en.wikipedia.org/wiki/Siege_of_Diu_(1531)	
cialis	Ciālis	Ciālem Ciālēnsī	L11.10	Chaliyam	India	11.1559	75.8082	town	stated	https://en.wikipedia.org/wiki/Chaliyam	The article has the Portuguese fort of 1531. The Ciāles amnis of 9.59 is its river, the Chaliyar.
bandora	Bandora	Bandoram	L11.11	Bandra	India	19.0576	72.8297	town	inferred	https://en.wikipedia.org/wiki/Bandra	By the name and the nearness to Tanaha.
patane	Patane	Patane	L11.11	Patan (Prabhas Patan, at Somnath)?	India	20.8897	70.4067	town	inferred	https://en.wikipedia.org/wiki/Prabhas_Patan ; https://en.wikipedia.org/wiki/Siege_of_Diu_(1531)	By the name and the coast. The second article lists Somnath and "Patam" separately. Not the Patanī of 7.27.
mangalorguzarat	Mangalōr (Gujarat)	Mangalōr Mangalōre	L11.11	Mangrol	India	21.12	70.12	town	stated	https://en.wikipedia.org/wiki/Mangrol,_Gujarat ; https://en.wikipedia.org/wiki/Siege_of_Diu_(1531)	Maffei himself keeps it apart from the Mangalōr of the Malabar coast.
salsetae	Salsetānæ īnsulæ	Salsetānæ	L11.17	Salsette Island (Mumbai)	India	19.2	72.9	isles	inferred	https://en.wikipedia.org/wiki/Salsette_Island ; https://en.wikipedia.org/wiki/Gujarati%E2%80%93Portuguese_conflicts	By the company of Bazaīnum. Not the Salsetāna portōria of 10.65, which are in Goa.
citor	Citōr	Citōr Citōrem	L11.17	Chittorgarh	India	24.88	74.63	town	stated	https://en.wikipedia.org/wiki/Chittorgarh ; https://en.wikipedia.org/wiki/Rani_Karnavati	Capital of the kingdom Maffei calls Sanga.
mogores	Mogorum rēgnum	Mogorēs Mogoribus Mogorī Mogor Mogoricī Mogorem	L11.17	Mughal Empire	India and Afghanistan			region	stated	https://en.wikipedia.org/wiki/Mughal_Empire ; https://en.wikipedia.org/wiki/Humayun	Named by the people and their king.
doceris	Doceris	Docerem	L11.21	Mandsaur	India	24.072	75.069	town	inferred	https://en.wikipedia.org/wiki/Mandsaur ; https://en.wikipedia.org/wiki/Bahadur_Shah_of_Gujarat	The second article has Humayun rout Bahadur near Mandsaur after the fall of Chittor. Nominative not printed.
scalabis	Scalabis	Scalabitānus	L11.32	Santarém	Portugal	39.2339	-8.6861	town	inferred	https://en.wikipedia.org/wiki/Santar%C3%A9m,_Portugal	Named only in the adjective. That Scalabis is Santarém is general knowledge, not in the part of the article read.
borba	Borba	Borbā	L11.56	Borba	Portugal	38.8	-7.45	town	stated	https://en.wikipedia.org/wiki/Borba,_Portugal	
reixelum	Reixelum	Reixelānus Reixelum	L11.65	Rishahr	Iran	28.8961	50.8319	town	stated	https://en.wikipedia.org/wiki/Rishahr	Near Bushehr. The article tells the same siege.
philoteras	Philoteras seu Alcocer	Philoteras Alcocēris	L11.68	El Qoseir	Egypt	26.1039	34.2811	town	stated	https://en.wikipedia.org/wiki/El_Qoseir	The place is stated for Alcocer. The ancient name is Maffei's; the article has Myos Hormos.
suaquenum	Suāquenum seu Aspis	Suāquenum Aspidem	L11.68	Suakin	Sudan	19.1025	37.33	town	stated	https://en.wikipedia.org/wiki/Suakin	The ancient name is Maffei's.
abassia	Abassia	Abassiam Abassiæ Abassīnōrum Abassīnī	L1.41	Ethiopia (Abyssinia)	Ethiopia and Eritrea			region	stated	https://en.wikipedia.org/wiki/Ethiopian_Empire	First named in book 1, by its people, without a row; the country's name first in 11.69.
adel	Adel	Adelis	L11.69	Adal Sultanate	Ethiopia, Somalia and Djibouti			region	stated	https://en.wikipedia.org/wiki/Adal_Sultanate	
baroa	Baroa	Baroam	L11.70	Debarwa	Eritrea	15.1	38.8333	town	stated	https://en.wikipedia.org/wiki/Debarwa ; https://en.wikipedia.org/wiki/Crist%C3%B3v%C3%A3o_da_Gama	The second article has the Portuguese reach Debarwa on the same march.
ofala	Ofala mōns	Ofalam	L11.78	Wofla (Ofla)	Ethiopia	12.5	39.3333	mountains	inferred	https://en.wikipedia.org/wiki/Battle_of_Wofla ; https://en.wikipedia.org/wiki/Ofla	The article on the battle has the camp of the rainy season at Wofla, near Lake Ashenge.
```

**Decision:** 2026-12-24, Nathan: "Accept all". Applied.
