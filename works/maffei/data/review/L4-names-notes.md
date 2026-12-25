# Maffei book 4: people, places, notes and quantities of names (proposals)

*Drafted 2026-12-24. Nothing here is applied.* W = the English Wikipedia article named. Except where a line says otherwise, the pages cited were read through the
public API 2026-12-24 (mostly their openings; coordinates from the same source), or 2026-12-22 for `L4-names-places-draft.md`. What no page read shows is marked *unverified*.

**Six decisions.** If you take every recommendation, book 4 gets **12 footnotes** (11 on people, 1 on the text), `places.tsv` gets **37 rows**, and **16 names** get marks.

**What was checked.** On a scratch copy, the Apply blocks of books 4 and 5 (not the optional notes in the questions) were added; `propose` and `check` passed for both books. With only the notes and places in, the text was the
same but for the notes; with the quantities in, only the names listed here changed. The tests were not run, books 1–3 and 6–11 were not re-proposed.

**Order.** Apply the quantities (item 3) last, or change the words with them: a note's `word` must be the draft's. The words that item 3 would change are
*Mamudium* → *Mamūdium*, *Jazius* → *Jāzius*, *Nizamalucus* → *Nizāmalucus*, *Mamudiī* → *Mamūdiī*, *Timoja* → *Timōja*.

## 1. People

| Copy | Word | Note | Who | Source |
|---|---|---|---|---|
| L4.1#1 | *Mamudium* | *Gujarat rēx 1459–1511.* | Mahmud Begada, sultan of Gujarat | https://en.wikipedia.org/wiki/Mahmud_Begada |
| L4.3#1 | *Persa* | *Rēctē Kurdus: Amir Husain al-Kurdi.* | Amir Husain al-Kurdi, the Mamluk admiral, "a Kurdish Mamluk" | https://en.wikipedia.org/wiki/Amir_Husain_Al-Kurdi ; https://en.wikipedia.org/wiki/Battle_of_Diu |
| L4.3#1 | *Jazius* | *Vulgō Malik Ayyaz, obiit 1522.* | Malik Ayyaz ("Meliqueaz"), governor of Diu; the year of death from the second page | https://en.wikipedia.org/wiki/Malik_Ayyaz ; https://en.wikipedia.org/wiki/Battle_of_Diu |
| L4.5#1 | *Nizamalucus* | *Ahmadnagar rēx 1490–1508 vel 1509.* | Ahmad Nizam Shah: independent after his victory of 28 May 1490, "died in 1508 or 1509" | https://en.wikipedia.org/wiki/Ahmad_Nizam_Shah |
| L4.28#1 | *Joviō* | *Historicus Italus, 1483–1552.* | Paolo Giovio, "Latin: Paulus Jovius" | https://en.wikipedia.org/wiki/Paolo_Giovio |
| L4.30#1 | *Cotinium* | *Lūsītānus dux, nātus ante 1475, obiit 1510.* | Fernando Coutinho, marshal of Portugal ("a. 1475") | https://pt.wikipedia.org/wiki/Fernando_Coutinho_(marechal) |
| L4.35#1 | *Sequeria* | *Lūsītānus nauarchus, 1465–1530.* | Diogo Lopes de Sequeira | https://en.wikipedia.org/wiki/Diogo_Lopes_de_Sequeira |
| L4.37#1 | *Mamudiī* | *Malācæ rēx 1488–1511, obiit 1528.* | Mahmud Shah of Malacca | https://en.wikipedia.org/wiki/Mahmud_Shah_of_Malacca |
| L4.37#1 | *Texeriam* | *Lūsītānus nauarchus, circā 1465–1510.* | Jerónimo Teixeira, a captain of Sequeira's fleet ("1465?-1510") | https://pt.wikipedia.org/wiki/Jer%C3%B3nimo_Teixeira |
| L4.46#1 | *Timoja* | *Pīrāta Indus, obiit 1512.* | Timoji, "privateer and pirate", poisoned in 1512 | https://en.wikipedia.org/wiki/Timoji |
| L4.63#1 | *Cæruleōs* | *Canōnicī sæculārēs Sānctī Jōannis Evangelistæ, vulgō Lóios.* | the Secular Canons of St John the Evangelist, the *Cónegos Azuis* or *Lóios*, named from the colour of their habit | https://pt.wikipedia.org/wiki/Congrega%C3%A7%C3%A3o_dos_C%C3%B3negos_Seculares_de_S%C3%A3o_Jo%C3%A3o_Evangelista |

- *Persa* (4.3): Maffei calls Hocenus a Persian, so the note corrects him, in the form of the settled *Rēctē Jācōbō*. The plain alternative is *Ægyptiæ classis præfectus.* on *Hocenus*, but Maffei says that himself.
- *Jazius*: the pages differ on his origin (Dalmatian in his own article). Maffei's *Sarmata* is left alone.
- *Mamudiī* (4.37) is another man than the Mamudius of 4.1, and the note keeps them apart. It also shows that he outlived the fall of Malacca, against 5.15.
- *Texeriam*: the page has him as captain of the *Santa Clara* in Sequeira's fleet. That he is the envoy of 4.37 rests on the name and the fleet.
- *Cæruleōs*: that the *frātrēs Cæruleī* are the Lóios is an inference from the page's *Cónegos Azuis*.

**Apply:** append to `data/decisions/maffei.notes.tsv`:
```
L4.1#1	Mamudium	Gujarat rēx 1459–1511.
L4.3#1	Persa	Rēctē Kurdus: Amir Husain al-Kurdi.
L4.3#1	Jazius	Vulgō Malik Ayyaz, obiit 1522.
L4.5#1	Nizamalucus	Ahmadnagar rēx 1490–1508 vel 1509.
L4.28#1	Joviō	Historicus Italus, 1483–1552.
L4.30#1	Cotinium	Lūsītānus dux, nātus ante 1475, obiit 1510.
L4.35#1	Sequeria	Lūsītānus nauarchus, 1465–1530.
L4.37#1	Mamudiī	Malācæ rēx 1488–1511, obiit 1528.
L4.37#1	Texeriam	Lūsītānus nauarchus, circā 1465–1510.
L4.46#1	Timoja	Pīrāta Indus, obiit 1512.
L4.63#1	Cæruleōs	Canōnicī sæculārēs Sānctī Jōannis Evangelistæ, vulgō Lóios.
```

**Decision:** (open)

## 2. The note already asked for: 4.55 *frusta*

The text has *in frusta dissectōs*, "cut in pieces"; Florence prints *in frustra dissectos* (`text/orig/L4.xml`). Cologne, Venice and Antwerp all have *frusta* in their OCR (`sources/maffei/mdz/`, pages 94, 203, 194), which supports the correction. The form is that of the slips in books 1–3.

**Apply:** append to `data/decisions/maffei.notes.tsv`:
```
L4.55#1	frusta	Ed. 1588: frustra.
```

**Decision:** (open)

## 3. Quantities of names no source marks

The rule is root `HUMAN.md` decided 18: (1) the source language's own length; (2) Latin tendencies; (3) modern stress on the Latin penult; else unmarked.
"The tool" (`python -m pipeline latin macron`) knows none of these forms. "Later" counts the copies in the drafts of books 5–11, which the same rows would change. No row touches books 1–3.

| Name | Copies in 4 | Later | Proposed | Step | Evidence | Confidence |
|---|---:|---:|---|---|---|---|
| *Mamudius (two kings)* | 9 | 36 | *Mamūdius* | 1 | Arabic *maḥmūd* (Wiktionary محمود, read for the earlier draft) | high |
| *Hocenus* | 11 | 10 | *Hocēnus* | 1 | Arabic *ḥusayn* (Wiktionary حسين, same), *ay* as *ē*, like *Baharēnum* | medium |
| *Jazius* | 14 | 17 | *Jāzius* | 1 | W "Malik Ayyaz"; Persian *Ayāz* with a long second *a* (unverified) | medium |
| *Nizamalucus* | 4 | 5 | *Nizāmalucus* | 1 | Arabic *niẓām* (Wiktionary نظام, same); *mulk* short | high |
| *Guzarates* | 1 | 2 | *Guzarātēs* | 1 | W "Gujarat": *Gujarāt*, [ˈɡudʒəɾaːt] | high |
| *Mammaluci* | 5 | 5 | *Mammalūcī* | 1 | W "Mamluk": *mamlūk* | high |
| *Dabulum* | 4 | 8 | *Dābulum* | 1 | W "Dabhol": Marathi [d̪aːbʱoɭ], the first vowel long; see question 1 | medium |
| *Bardesium* | 2 | 1 | *Bārdēsium* | 1 | W "Bardez taluka": /ˈbaːɾdeːs/ | high |
| *Camalcan* | 9 | 0 | *Camālcān* | 1 | Arabic *kamāl* (Wiktionary كمال, same); *-cān* as the settled *Idalcān* | high |
| *Onor* | 3 | 0 | *Onōris, Onōre, Onōrem* | 3 | Portuguese *Onor*, by its spelling; as *Tanōris*, *Cranganōris* | medium |
| *Panginum* | 2 | 0 | *Pangīnum* | 2, 3 | *-īnum*; Portuguese *Pangim* (W "Panaji"), by its spelling | medium |
| *Ticuarina* | 1 | 0 | *Ticuarīna* | 2 | *-īna* | low |
| *Balalvanum* | 1 | 0 | *Balalvānum* | 2 | *-ānum*, as *Ceilānum*, *Cambalānum* | low |
| *Miracenus* | 1 | 0 | *Miracēnus* | 2 | *-ēnus*, as the accepted *Pacēnus* | low |
| *Timoja* | 6 | 0 | *Timōja* | 3 | Portuguese *Timoja*, by its spelling | low |
| *Machiadus* | 1 | 7 | *Machiādus* | 3 | Portuguese *Machado*, by its spelling | medium |

**Left unmarked.** Short in the source, or no evidence: *Baticala* (W "Bhatkal": [bʰɐʈkɐɭɐ], all short, against the Portuguese stress), *Surratum* (W "Surat": [suːɾət̪], short *a*; the first syllable is closed), *Madrafaxaō*, *Mandoa*,
*Sanga*, *Dulcinda*, *Gogala*, *Rumepolis*, *Nabandem*, *Taracolum*, *Utimutis*, *Patiacus*, *Bendara*, *Sabannī*, *Sionis*, *Acenōrum*, *Pedir-*, *Javā*. Penult closed, a diphthong, or before a vowel: *Ciaulum*, *Narsinga*, *Somatra*,
*Cotinius*, *Sequeria*, *Texeria*, *Pereria*, *Noronia*, *Amaralius*, *Frerius*. Marked by the dictionaries already: *Pēlūsium*, *Mariānus*, *Hierōnymus*. *Zufolarīnus* and the endings *-ānus*, *-ēnsis* are decided.

**Apply:** append to `data/rules/macrons.tsv`:
```
mamud	mamūd	approved	names rule, accepted for book 4 (L4-names-notes.md)
hocen	hocēn	approved	names rule, accepted for book 4 (L4-names-notes.md)
iazi	jāzi	approved	names rule, accepted for book 4 (L4-names-notes.md)
nizamaluc	nizāmaluc	approved	names rule, accepted for book 4 (L4-names-notes.md)
guzarat	guzarāt	approved	names rule, accepted for book 4 (L4-names-notes.md)
mammaluc	mammalūc	approved	names rule, accepted for book 4 (L4-names-notes.md)
dabul	dābul	approved	names rule, accepted for book 4 (L4-names-notes.md)
bardes	bārdēs	approved	names rule, accepted for book 4 (L4-names-notes.md)
camalcan	camālcān	approved	names rule, accepted for book 4 (L4-names-notes.md)
onor	onōr	approved	names rule, accepted for book 4 (L4-names-notes.md)
pangin	pangīn	approved	names rule, accepted for book 4 (L4-names-notes.md)
ticuarin	ticuarīn	approved	names rule, accepted for book 4 (L4-names-notes.md)
balaluan	balalvān	approved	names rule, accepted for book 4 (L4-names-notes.md)
miracen	miracēn	approved	names rule, accepted for book 4 (L4-names-notes.md)
timoi	timōj	approved	names rule, accepted for book 4 (L4-names-notes.md)
machiad	machiād	approved	names rule, accepted for book 4 (L4-names-notes.md)
```

**Decision:** (open)

## 4. The places

Index only; no footnotes (`works/maffei/HUMAN.md` decided 11). "Inferred" is my identification, not the source's; "uncertain" is a guess or nothing. The forms are given as item 3 would mark them, from books 4 and 5.
*Somatra*, *Java* and *Decania* are named in books 1–3 but had no row.

| Latin | First | Today | Status |
|---|---|---|---|
| *Cambaja* | L4.1 | Gujarat (the Gujarat Sultanate) | stated |
| *Mandoa* | L4.1 | Mandu (the Malwa Sultanate) | inferred |
| *Gedrōsiī* | L4.1 | Makran coast | inferred |
| *Sanga* | L4.1 | unidentified kingdom north of Gujarat | uncertain |
| *Dulcinda* | L4.1 | unidentified kingdom north of Gujarat (Sindh?) | uncertain |
| *Decania* | L3.19 | Deccan | stated |
| *Cilicia* | L4.2 | Cilicia | stated |
| *Rhodus* | L4.2 | Rhodes | stated |
| *Pēlūsium* | L4.2 | Pelusium | stated |
| *Dīum* | L4.3 | Diu | stated |
| *Gogala seu Rumepolis* | L4.4 | Ghoghla, opposite Diu? | uncertain |
| *Bȳzantium* | L4.4 | Istanbul (Constantinople) | stated |
| *Ciaulum* | L4.5 | Chaul | stated |
| *Nabandes* | L4.15 | unidentified mainland town facing Hormuz | uncertain |
| *Dābulum* | L4.19 | Dabhol | stated |
| *Capua* | L4.27 | Capua | stated |
| *Nabantia seu Tomarium* | L4.28 | Tomar (the Convent of Christ) | stated |
| *Baticala* | L4.29 | Bhatkal | stated |
| *Surratum* | L4.35 | Surat | inferred |
| *Somatra* | L1.46 | Sumatra | stated |
| *Sicilia* | L4.35 | Sicily | stated |
| *Ætna* | L4.36 | Mount Etna | stated |
| *Balalvānum mōns* | L4.36 | unidentified volcano of Sumatra | uncertain |
| *Pedir* | L4.37 | Pidie (Pedir) | stated |
| *Acenī* | L4.37 | Pasai, or Aceh? | uncertain |
| *Sion* | L4.37 | Siam (the Ayutthaya Kingdom) | stated |
| *Java* | L1.46 | Java | stated |
| *Ticuarīna īnsula* | L4.45 | Tiswadi (the island of Goa) | inferred |
| *Onor* | L4.46 | Honavar | stated |
| *Pangīnum* | L4.47 | Panjim (Panaji) | stated |
| *Bārdēsium* | L4.47 | Bardez (the mainland opposite Panjim) | inferred |
| *Narsinga* | L4.48 | Vijayanagara Empire | stated |
| *Taracolum* | L4.59 | unidentified town of Bijapur | uncertain |
| *Palmula* | L4.62 | Palmela | inferred |
| *Compostella* | L4.62 | Santiago de Compostela | stated |
| *Callaica terra* | L4.62 | Galicia | stated |
| *Duæ arborēs* | L4.53 | unidentified place near Goa | uncertain |

**Apply:** append to `data/places.tsv`:
```
cambaja	Cambaja	Cambajæ Cambaja Cambaicæ Cambajānum Cambaicum Cambajam	L4.1	Gujarat (the Gujarat Sultanate)	India	23.22	72.655	region	stated	https://en.wikipedia.org/wiki/Gujarat ; https://en.wikipedia.org/wiki/Battle_of_Diu	The Portuguese called Gujarat Cambaia. The coordinates are the modern state's.
mandoa	Mandoa	Mandoam	L4.1	Mandu (the Malwa Sultanate)	India	22.3353	75.4158	region	inferred	https://en.wikipedia.org/wiki/Mandu,_Madhya_Pradesh ; https://en.wikipedia.org/wiki/Malwa_Sultanate	By the name and by lying east of Gujarat.
gedrosia	Gedrōsiī	Gedrōsiōs	L4.1	Makran coast	Pakistan and Iran	25.3054	60.6411	region	inferred	https://en.wikipedia.org/wiki/Makran	Named by the people, "Nautacōs seu Gedrōsiōs", west of Gujarat. That Gedrosia is Makran is general knowledge, not read.
sanga	Sanga	Sangæ	L4.1	unidentified kingdom north of Gujarat	India or Pakistan			region	uncertain		Not identified.
dulcinda	Dulcinda	Dulcindæ	L4.1	unidentified kingdom north of Gujarat (Sindh?)	Pakistan?			region	uncertain		Sindh is a guess from the name and the position.
decania	Decania	Decaniō Decania Decanī Decanium Decanæ	L3.19	Deccan	India	15	77	region	stated	https://en.wikipedia.org/wiki/Deccan_Plateau	First named by its people (Decaniī).
cilicia	Cilicia	Ciliciam Ciliciā	L4.2	Cilicia	Turkey	36.985	35.12	region	stated	https://en.wikipedia.org/wiki/Cilicia	
rhodus	Rhodus	Rhodiæ Rhodiō	L4.2	Rhodes	Greece	36.17	27.92	isles	stated	https://en.wikipedia.org/wiki/Rhodes	Named only in Rhodia mīlitia and Rhodium mare.
pelusium	Pēlūsium	Pēlūsium	L4.2	Pelusium	Egypt	31.0417	32.545	town	stated	https://en.wikipedia.org/wiki/Pelusium	
dium	Dīum	Dīum Diēnsibus Dīō Dīī Diēnsēs Diēnsis	L4.3	Diu	India	20.7158	70.9858	isles	stated	https://en.wikipedia.org/wiki/Diu,_India ; https://en.wikipedia.org/wiki/Battle_of_Diu	Island and town.
gogala	Gogala seu Rumepolis	Gogala Rumepolis	L4.4	Ghoghla, opposite Diu?	India			town	uncertain		A town founded by Jazius across the channel from Diu. Ghoghla is a guess from the name.
byzantium	Bȳzantium	Bȳzantiō	L4.4	Istanbul (Constantinople)	Turkey	41.0125	28.98	town	stated	https://en.wikipedia.org/wiki/Constantinople	
ciaulum	Ciaulum	Ciaulum Ciaulō	L4.5	Chaul	India	18.5461	72.9272	town	stated	https://en.wikipedia.org/wiki/Chaul ; https://en.wikipedia.org/wiki/Battle_of_Chaul	
nabandes	Nabandes	Nabandem	L4.15	unidentified mainland town facing Hormuz	Iran			town	uncertain		Nominative not printed.
dabulum	Dābulum	Dābulum Dābulī Dābulō	L4.19	Dabhol	India	17.5868	73.1752	town	stated	https://en.wikipedia.org/wiki/Dabhol ; https://en.wikipedia.org/wiki/Battle_of_Diu	
capua	Capua	Capuam	L4.27	Capua	Italy			town	stated	https://en.wikipedia.org/wiki/Capua	Only as a comparison. The article read gives no coordinates.
tomarium	Nabantia seu Tomarium	Nabantiam Tomarium	L4.28	Tomar (the Convent of Christ)	Portugal	39.6047	-8.4175	town	stated	https://en.wikipedia.org/wiki/Convent_of_Christ_(Tomar)	
baticala	Baticala	Baticalæ Baticalā	L4.29	Bhatkal	India	13.967	74.567	town	stated	https://en.wikipedia.org/wiki/Bhatkal ; https://en.wikipedia.org/wiki/Battle_of_Diu	
surratum	Surratum	Surratum	L4.35	Surat	India	21.205	72.84	town	inferred	https://en.wikipedia.org/wiki/Surat	By the name, on the coast of Cambaja.
somatra	Somatra	Somatram Somatrā Somatræ Somatra	L1.46	Sumatra	Indonesia	0	102	isles	stated	https://en.wikipedia.org/wiki/Sumatra	First named in book 1, without a row.
sicilia	Sicilia	Siciliam Siciliēnsis	L4.35	Sicily	Italy	37.5	14	isles	stated	https://en.wikipedia.org/wiki/Sicily	Only as a comparison.
aetna	Ætna	Ætnæ	L4.36	Mount Etna	Italy	37.755	14.995	mountains	stated	https://en.wikipedia.org/wiki/Mount_Etna	Only as a comparison.
balalvanum	Balalvānum mōns	Balalvānum	L4.36	unidentified volcano of Sumatra	Indonesia			mountains	uncertain		
pedir	Pedir	Pedirēnsī	L4.37	Pidie (Pedir)	Indonesia	4.6667	96	region	stated	https://en.wikipedia.org/wiki/Pidie_Regency ; https://en.wikipedia.org/wiki/Capture_of_Malacca_(1511)	Named only by its king.
aceni	Acenī	Acenōrum	L4.37	Pasai, or Aceh?	Indonesia			region	uncertain	https://en.wikipedia.org/wiki/Capture_of_Malacca_(1511)	The article has Sequeira received at Pedir and Pasai. See the questions in L4-names-notes.md.
sion	Sion	Sionis Sioniī	L4.37	Siam (the Ayutthaya Kingdom)	Thailand			region	stated	https://en.wikipedia.org/wiki/Ayutthaya_Kingdom	Once Sion seu Sabannus.
java	Java	Javā Javæ Javam	L1.46	Java	Indonesia	-7.4917	110.0044	isles	stated	https://en.wikipedia.org/wiki/Java	In 1.46 and 5.29 two islands, a greater and a lesser. Which the lesser is, is not settled.
ticuarina	Ticuarīna īnsula	Ticuarīnō	L4.45	Tiswadi (the island of Goa)	India	15.4986	73.8293	isles	inferred	https://en.wikipedia.org/wiki/Tiswadi_taluka	By the sense: the island on which Goa stands.
onor	Onor	Onōris Onōre Onōrem	L4.46	Honavar	India	14.28	74.4439	town	stated	https://en.wikipedia.org/wiki/Honnavar ; https://pt.wikipedia.org/wiki/Conquista_portuguesa_de_Goa	
panginum	Pangīnum	Pangīnum Pangīnō	L4.47	Panjim (Panaji)	India	15.4989	73.8278	town	stated	https://en.wikipedia.org/wiki/Panaji ; https://pt.wikipedia.org/wiki/Conquista_portuguesa_de_Goa	A fort in Maffei.
bardesium	Bārdēsium	Bārdēsium Bārdēsiō	L4.47	Bardez (the mainland opposite Panjim)	India	15.5894	73.8183	region	inferred	https://en.wikipedia.org/wiki/Bardez_taluka	A fort in Maffei; which one is not settled. The coordinates are the district's.
narsinga	Narsinga	Narsingæ Narsingānō	L4.48	Vijayanagara Empire	India	15.3333	76.46	region	stated	https://en.wikipedia.org/wiki/Vijayanagara_Empire ; https://en.wikipedia.org/wiki/Vijayanagara	The coordinates are the capital's.
taracolum	Taracolum	Taracolum	L4.59	unidentified town of Bijapur	India			town	uncertain		Attacked by the king of Narsinga in 1510.
palmula	Palmula	Palmulānō	L4.62	Palmela	Portugal	38.5667	-8.9	town	inferred	https://en.wikipedia.org/wiki/Palmela	By the name. Named only in the adjective.
compostella	Compostella	Compostellānō	L4.62	Santiago de Compostela	Spain	42.8778	-8.5444	town	stated	https://en.wikipedia.org/wiki/Santiago_de_Compostela	Named only in the adjective.
callaica	Callaica terra	Callaicæ	L4.62	Galicia	Spain	42.8	-7.9	region	stated	https://en.wikipedia.org/wiki/Galicia_(Spain)	
duaearbores	Duæ arborēs	arborēs	L4.53	unidentified place near Goa	India			town	uncertain		
```

**Decision:** (open)

## 5. No note

- *Maffei explains them:* Amaralius (4.2), Pelagius Sosa, Frerius Catus, Andreas Portuensis, Laurerius (book 3), Utimutis, Patiacus, the *Bendara*, Antonius Noronia, Camalcan, Miracenus, Zufolarinus, Machiadus, Joannes Marianus.
- *Amaralius*: the Portuguese page gives a birth about 1450/1455 and a death after 1523 or about 1525, but also his execution at the siege of Rhodes in 1522 (`L4-names-places-draft.md`). The dates cannot be trusted as they stand.
- *Named in books 1–3:* Campson, Laurentius and Franciscus Almeida, Maimames, Albuquerque, Zeifadinus, Atar, Sabajus, Idalcan, Emmanuel Passanius, Naubeadora.
- *Peoples:* *Guzaratēs*, *Mammalucī* and *Rumēs* are explained in the text. The kings of Narsinga, Siam and Pedir are unnamed.

**Decision:** (open)

## 6. Questions

1. **_Dābulum_ or _Dabūlum_.** The Marathi name has a long first *a*, and the rule puts the source language first. Portuguese *Dabul*, stressed at the end, would give *Dabūlum*, as the earlier draft had. Recommended: *Dābulum*.
2. **Idalcan (4.46).** He is named in passing at 3.19 as the son of Sabajus, without a note, and becomes a main figure only here. By the rule he gets none. A note here would help the reader: `Ismail Adil Shah, Bijapur rēx 1510–1534.`
   (W "Ismail Adil Shah", died 1534; W "Yusuf Adil Shah", died 5 December 1510). That date has the father alive when Goa first fell in February 1510, whereas the Portuguese page on the conquest agrees with Maffei that he had just died. Recommended: add it, on *Idalcānem* (`L4.46#1`).
3. **Pasai or Aceh: _Acenōrum_ (4.37).** W "Capture of Malacca (1511)" has Sequeira well received by the kings of Pedir and Pasai. At 5.3 Maffei has Albuquerque *renew* friendship *cum Pedirēnsī et Pacēnō rēgulīs*. So *cum Acenorum Rege* looks like a
   lost *P* (*Pacenorum*), the printer's or Maffei's own; *Pacēnōrum* is a form he uses in book 7. But Cologne, Venice and Antwerp have *Acenorum* too (their OCR), and no chronicle
   was read. Recommended: keep the text and add a note on *Acenōrum* (`L4.37#1`), `Fortasse Pacēnōrum: cf. L5.3.`
4. **_Rēgī Madrafaxaō, Mamudiī parentī_ (4.3).** By its sound Madrafaxa is Muzaffar Shah (books 8 and 11 have a port *Madrafaba*, by its sound a Muzaffarabad; both unverified). But Muzaffar Shah II was Mahmud's **son** and successor (1511–1526,
   W "Muzaffar Shah II"), and Mahmud's father was Muhammad Shah II (W "Mahmud Begada"). Ayyaz served Mahmud. If the identification is right, Maffei has turned father and son round. Recommended: no note until a chronicle is read.
5. **_Chersonēsum auream_ of Sumatra (4.36).** In 1.46 Maffei gives the name to the Malay Peninsula and keeps Sumatra apart; here he gives it to Sumatra, "once believed a peninsula". He reports an old opinion, so I would not call it a slip. Recommended: no note.
6. **One man or two: _Nonnius Vasæus Pereria_ (4.22) and _Nonnius Vascus_ (3.18, settled).** Probably both are Nuno Vaz Pereira, captain of the *Espírito Santo* at Diu (W "Battle of Diu"). *Vasæus* is Maffei's usual Latin for Vaz. Recommended: leave both as printed.
7. **Likely, but not secure enough for a note:** Pelagius Sosa = Paio de Sousa, killed at Dabul (W "Battle of Diu"); Rhotericus Soarius (4.25) = Rui Soares, captain of the *Santa Maria da Ajuda* there.
8. **Open:** Sabannus as another name for the king of Siam; Miracenus; Joannes Marianus; the places marked "uncertain" in item 4.

**Decision:** (open)
