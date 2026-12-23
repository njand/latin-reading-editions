# Maffei book 2: the identifying notes and places (proposals)

*Prepared 2026-12-23. All six items decided as recommended and applied the same day.*

**Six decisions.** If you take every recommendation, book 2 gets **17 footnotes** (15 on people, 2 on places) and
`places.tsv` gets **29 rows**.

| Item | What | Recommended |
|---|---|---|
| 1 | Fourteen people | accept |
| 2 | *Petrō Dīā* (L2.14): Maffei has the wrong first name | a note saying so |
| 3 | Six names the draft list had notes for | no note |
| 4 | Two islands Maffei misnames or misplaces | a note each |
| 5 | The Prophet's tomb, put at Mecca (L2.21) | no note |
| 6 | The 29 places | accept |

The scheme and formulas are book 1's (`L1-notes.md` item 1; `HUMAN.md` decided 6, 11, 12). A person has one note, at
his first mention in the work, so Gama, Dias, Barros, Prince Henry and King Manuel get none here.

**What was checked** (2026-12-23):
- **The rows land.** On a copy of the repo, the rows of items 1–5, alternatives included (item 2 B excepted; it sits on the same word as A), were added to
  `maffei.notes.tsv` and `propose maffei L2` was run. Every row was accepted, the TEI check passed, and with the notes
  taken out the draft was byte for byte the present one. The same script checked that every form in item 6 stands in the
  draft, that `first` is its first section, and that no id is already in `places.tsv`.
- **The sources of items 1, 2 and 4** were opened again and the dates compared.
- **The whole draft was read** for anything else a reader needs. Nothing was added to the draft list.
- **Macrons:** the Latin of the notes was looked up with `python -m pipeline latin macron`; modern names are unmarked.

## 1. Fourteen people

Each has a date from the page named. Four notes differ from the draft list, and one needs a word:
- *Flōrentīnus* (Vespucci): *Explōrātor*, not *Cosmographus*. The page calls him "explorer and navigator".
- *Morēnus*: *posteā prōcūrātor*, since the page has him a clerk in Cochin at first and factor only from 1506. *Obiit post 1557* is
  dropped: the page only mentions a charter of that year.
- *Ortizius*: *Hispānus theologus*, the usual formula, in place of a sentence on his birth.
- *Franciscānus*: *posteā episcopus Septēnsis*, not *theologus*: the page calls him a friar and bishop of Ceuta (from 1506), never
  a theologian (page read again 2026-12-23).
- *Osōrium* keeps both birth years. Most sources say 1506; the universities of Lisbon and Coimbra say 1515.

| Copy | Word | Note | In English | Source |
|---|---|---|---|---|
| L2.2#1 | *Caprālis* | *Lūsītānus nauarchus, circā 1467–1520.* | Pedro Álvares Cabral: Portuguese captain, about 1467–1520 | https://en.wikipedia.org/wiki/Pedro_%C3%81lvares_Cabral |
| L2.2#1 | *Franciscānus* | *Lūsītānus, posteā episcopus Septēnsis, circā 1465–1532.* | Henrique de Coimbra: Portuguese, later bishop of Ceuta, about 1465–1532 | https://en.wikipedia.org/wiki/Henrique_de_Coimbra |
| L2.4#1 | *Flōrentīnus* | *Explōrātor, 1454–1512.* | Amerigo Vespucci: explorer, 1454–1512 | https://en.wikipedia.org/wiki/Amerigo_Vespucci |
| L2.20#1 | *Callæcum* | *Nauarchus, circā 1460–1509.* | João da Nova: captain, about 1460–1509 (Maffei gives *Callæcum*, Galician) | https://en.wikipedia.org/wiki/Jo%C3%A3o_da_Nova |
| L2.28#1 | *Sodrēus* | *Lūsītānus nauarchus, circā 1465–1503.* | Vicente Sodré: Portuguese captain, about 1465–1503 | https://en.wikipedia.org/wiki/Vicente_Sodr%C3%A9 |
| L2.34#1 | *Ataidiō* | *Lūsītānus nauarchus, circā 1450–1504.* | Pêro de Ataíde: Portuguese captain, about 1450–1504 | https://en.wikipedia.org/wiki/P%C3%AAro_de_Ata%C3%ADde |
| L2.35#1 | *Morēnus* | *Lūsītānus, posteā prōcūrātor Cocīnī, nātus circā 1463.* | Lourenço Moreno: Portuguese, later factor of Cochin, born about 1463 | https://eve.fcsh.unl.pt/en/node/4926 |
| L2.38#1 | *Albuquercius* | *Lūsītānus nauarchus, obiit 1504.* | Francisco de Albuquerque: Portuguese captain, died 1504 | https://en.wikipedia.org/wiki/5th_Portuguese_India_Armada_(Albuquerque,_1503) |
| L2.39#1 | *Albuquercius* | *Lūsītānus nauarchus, circā 1453–1515.* | Afonso de Albuquerque: Portuguese captain, about 1453–1515 | https://en.wikipedia.org/wiki/Afonso_de_Albuquerque |
| L2.42#1 | *Gœsium* | *Lūsītānus historicus, 1502–1574.* | Damião de Góis: Portuguese historian, 1502–1574 | https://en.wikipedia.org/wiki/Dami%C3%A3o_de_G%C3%B3is |
| L2.42#1 | *Osōrium* | *Lūsītānus historicus, nātus 1506 vel 1515, obiit 1580.* | Jerónimo Osório: Portuguese historian, born 1506 or 1515, died 1580 | https://en.wikipedia.org/wiki/Jer%C3%B3nimo_Os%C3%B3rio ; 1515: a search excerpt of https://www.wikiwand.com/en/Jer%C3%B3nimo_Os%C3%B3rio |
| L2.43#1 | *Patiēcō* | *Lūsītānus nauarchus, circā 1460–1533.* | Duarte Pacheco Pereira: Portuguese captain, about 1460–1533 | https://en.wikipedia.org/wiki/Duarte_Pacheco_Pereira |
| L2.50#1 | *Alvarengam* | *Lūsītānus nauarchus, circā 1460–1520.* | Lopo Soares de Albergaria (or Alvarenga): Portuguese captain, about 1460–1520 | https://en.wikipedia.org/wiki/Lopo_Soares_de_Albergaria |
| L2.52#1 | *Ortizius* | *Hispānus theologus, circā 1457–1519.* | Diogo Ortiz de Vilhegas: Spanish theologian, about 1457–1519 | https://en.wikipedia.org/wiki/Diogo_Ortiz_de_Vilhegas |

**Apply:** append to `works/maffei/data/decisions/maffei.notes.tsv`:
```
L2.2#1	Caprālis	Lūsītānus nauarchus, circā 1467–1520.
L2.2#1	Franciscānus	Lūsītānus, posteā episcopus Septēnsis, circā 1465–1532.
L2.4#1	Flōrentīnus	Explōrātor, 1454–1512.
L2.20#1	Callæcum	Nauarchus, circā 1460–1509.
L2.28#1	Sodrēus	Lūsītānus nauarchus, circā 1465–1503.
L2.34#1	Ataidiō	Lūsītānus nauarchus, circā 1450–1504.
L2.35#1	Morēnus	Lūsītānus, posteā prōcūrātor Cocīnī, nātus circā 1463.
L2.38#1	Albuquercius	Lūsītānus nauarchus, obiit 1504.
L2.39#1	Albuquercius	Lūsītānus nauarchus, circā 1453–1515.
L2.42#1	Gœsium	Lūsītānus historicus, 1502–1574.
L2.42#1	Osōrium	Lūsītānus historicus, nātus 1506 vel 1515, obiit 1580.
L2.43#1	Patiēcō	Lūsītānus nauarchus, circā 1460–1533.
L2.50#1	Alvarengam	Lūsītānus nauarchus, circā 1460–1520.
L2.52#1	Ortizius	Hispānus theologus, circā 1457–1519.
```

**Decision:** 2026-12-23, Nathan: "Accept as recommended". Applied.

## 2. L2.14 *Petrō Dīā*: the wrong first name

The captain who came home alone was Diogo Dias, brother of the Bartolomeu Dias drowned in L2.13. The page on Cabral's
fleet (https://en.wikipedia.org/wiki/2nd_Portuguese_India_Armada_(Cabral,_1500), footnote 1) says Barros and Góis
"mistakenly list Diogo Dias, Bartolomeu's brother, as 'Pêro Dias'". Maffei follows them. His Latin for *Diogo* is
*Jācōbus* (*Jācōbus Cānus*, *Jācōbus Ortizius*).

- **A.** *Rēctē Jācōbō: Barptolemæī Diaziī frāter.* ("Correctly Diogo: brother of Bartolomeu Dias.") The shape of
  book 1's *Rēctē tertiī: Angliæ rēx …*.
- **B.** *Rēctē Diogo Dias: Lūsītānus nauarchus.* (the draft list's wording)
- **C.** No note.

**Recommended: A.** It keeps to Maffei's own Latin names and shows that the two men, whom he spells *Diazius* and *Dia*,
are brothers.

**Apply** (if A): append to `works/maffei/data/decisions/maffei.notes.tsv`:
```
L2.14#1	Dīā	Rēctē Jācōbō: Barptolemæī Diaziī frāter.
```
**Apply** (if B):
```
L2.14#1	Dīā	Rēctē Diogo Dias: Lūsītānus nauarchus.
```

**Decision:** 2026-12-23, Nathan: "Accept as recommended". A, applied.

## 3. Six names better left without a note

The draft list had a note for each. Each only repeats what Maffei says in the sentence, and gives no new date. Book 1
left such names alone (the captains Sosa, Alanquerius and Nonnius; the Zamorin).

| Copy | Name | What Maffei says | The draft note adds |
|---|---|---|---|
| L2.3 | *Lūdovīcus Piræus* | one of the captains; turned back to Lisbon | nothing |
| L2.3 | *Gaspar Lemius* | sent home with the news of Brazil | nothing |
| L2.16 | *Trimumpāra* | king of Cochin | an Indian name, Unni Goda Varma; the pages disagree on his reign |
| L2.20 | *Cōnsalvus Cœlius* | sailed to Brazil with six ships | nothing |
| L2.34 | *Blasius* | Sodré's brother, drowned with him | the year, already in Sodré's note |
| L2.52 | *Emmanuēl Vasconcellius* | left with three ships to guard Cochin | the year 1505 |

**Recommended:** no note on any. The closest call is *Trimumpāra*, the hero of the book.

**Apply** (only for the ones you want): append to `works/maffei/data/decisions/maffei.notes.tsv`:
```
L2.3#1	Piræus	Lūsītānus nauarchus.
L2.3#1	Lemiō	Lūsītānus nauarchus.
L2.16#1	Trimumpāram	Unni Goda Varma, Cocīnī rēx.
L2.20#1	Cœlius	Lūsītānus nauarchus.
L2.34#1	Blasiō	Lūsītānus nauarchus, obiit 1503.
L2.52#1	Vasconcelliō	Lūsītānus, arcī Cocīnī præfectus annō 1505.
```

**Decision:** 2026-12-23, Nathan: "Accept as recommended". No note on any.

## 4. Two islands Maffei misnames or misplaces

- **L2.20 *Conceptiōne*:** *Hodiē Ascension Island, in Ōceanō Atlanticō.* ("Today Ascension Island, in the Atlantic.")
  Maffei says João da Nova's island was named from the Virgin's Conception. Barros and Góis say so too, but the Cantino
  map of 1502 already calls it Ascension, and the page takes the chroniclers' name for an error
  (https://en.wikipedia.org/wiki/Jo%C3%A3o_da_Nova).
- **L2.34 *Cūriam mūriam*:** *Hodiē Khuriya Muriya, ad ōram Arabiæ.* ("Today Khuriya Muriya, off the coast of Arabia.")
  Maffei puts the island where the Sodrés were wrecked "not far from" Cape Guardafui, in Africa. The islands are 40 km off
  Oman (https://en.wikipedia.org/wiki/Khuriya_Muriya_Islands), some 800 km from the cape by the coordinates.

**Recommended: both.** They are the cases decided 11 keeps a place footnote for. The first is the clearer. Against the
second: book 1 left Djenné, which Maffei puts on the wrong river, without a note.

**Apply:** append to `works/maffei/data/decisions/maffei.notes.tsv`:
```
L2.20#1	Conceptiōne	Hodiē Ascension Island, in Ōceanō Atlanticō.
L2.34#1	mūriam	Hodiē Khuriya Muriya, ad ōram Arabiæ.
```

**Decision:** 2026-12-23, Nathan: "Accept as recommended". Both applied.

## 5. L2.21 *Mecam ad pseudoprophētæ sepulcrum*: the tomb is at Medina

Maffei's pilgrims are going "to Mecca, to the false prophet's tomb". The tomb is in Medina
(https://en.wikipedia.org/wiki/Prophet%27s_Mosque).

- **A.** No note. Mecca is rightly named and the pilgrims were bound for it; the slip is one of fact, like those book 1
  left to the author. The row *meca* in `places.tsv` records it.
- **B.** *Rēctē Medīnæ, in Arabiā.* ("Correctly at Medina, in Arabia.")

**Recommended: A.**

**Apply** (if B): append to `works/maffei/data/decisions/maffei.notes.tsv`:
```
L2.21#1	sepulcrum	Rēctē Medīnæ, in Arabiā.
```

**Decision:** 2026-12-23, Nathan: "Accept as recommended". A, no note.

## 6. The places: 29 new rows

They have the same columns as book 1's rows. Seventeen other places in book 2 are already in the file and are not
repeated. The identifications and coordinates are the draft list's; its notes are shortened here.

- **Inferred (5):** *argenteus*, *mangas*, *calamina*, *erythraeae*, *chirivaipinum*.
- **No coordinates (3):** *mangas*, *calamina*, *chirivaipinum*. The river *Mangas* at Cochin and the town
  *Chirivaipinum* are not identified; their rows say so.
- **Labels** abbreviate *fl.* as the file does now. They will be written out with the others when the map is settled.

**For the map** (nothing changed there):
- *Overview:* Brazil, Porto Seguro, the Plata, Ascension, Saint Helena, the Primeiras, Brava, Mecca, the Bab
  al-Mandab, Socotra, Khuriya Muriya, the Coromandel coast, Meliapor, the Bay of Bengal, perhaps Edessa.
- *The Malabar coast:* Pandarana, Tanor, Cranganor, Vaipinum, Repelinum, Cambalanum, Colanum. Four of these lie
  within about 35 km of Cochin, so the war of L2.32–L2.50 needs an inset.
- *Index only:* Peru, Viseu, Belém (beside Lisbon), the Konkan coast (Anjediva marks it), and the three without
  coordinates.

**Apply:** append to `works/maffei/data/places.tsv`:
```
bethleem	Bethleem	Bethleem Bethleemiticī Bethleemiticā	L2.1	Belém (the Jerónimos Monastery)	Portugal (Lisbon)	38.6978	-9.2061	town	stated	https://en.wikipedia.org/wiki/Jer%C3%B3nimos_Monastery	Map point: the monastery, begun 1501 on the site of the Hermitage of Restelo.
securus	Sēcūrus portus	Sēcūrō	L2.3	Porto Seguro	Brazil (Bahia)	-16.4333	-39.0833	bay	stated	https://en.wikipedia.org/wiki/Pedro_%C3%81lvares_Cabral	Maffei: Sēcūrō nōmen impositum. Coordinates are the modern town's; whether Cabral anchored there is unverified.
brasilia	Brasīlia	Brasīliæ Brasīlia Brasīlicīs Brasīliā Brasīliam	L2.3	Brazil	South America	-10	-52	region	stated	https://en.wikipedia.org/wiki/Brazil	Maffei gives the first name too, rēgiō sānctæ Crucis. Coordinates: the country's point.
peruana	Peruāna prōvincia	Peruānā	L2.4	Peru	South America	-10	-76	region	stated	https://en.wikipedia.org/wiki/Peru	Named only as the land beyond the mountains west of Brazil. Coordinates: the country's point.
argenteus	Argenteus fl.	Argenteum	L2.4	Río de la Plata	Argentina and Uruguay	-35.1	-55.7	river	inferred	https://en.wikipedia.org/wiki/R%C3%ADo_de_la_Plata	Inferred by the name (River of Silver) and the width: about 220 km at the mouth, Maffei's forty leagues. No page read gives Argenteus.
primae	Prīmæ īnsulæ	Prīmās	L2.14	Primeiras Islands	Mozambique	-17.0896	39.1209	isles	stated	https://en.wikipedia.org/wiki/Primeiras_and_Segundas_Archipelago ; https://en.wikipedia.org/wiki/2nd_Portuguese_India_Armada_(Cabral,_1500)	Coordinates: Wikidata Q7243391, the whole archipelago.
concanium	Concanium lītus	Concaniō Canarīnō	L2.14	Konkan and Kanara coast	India	15.6	73.8	coast	stated	https://en.wikipedia.org/wiki/Konkan ; https://en.wikipedia.org/wiki/Kanara	Maffei: Concaniō seu Canarīnō Indiæ lītorī, two names for the coast off Anjediva. Map point: Konkan. Nominatives doubtful.
mangas	Mangas fl.	Mangatis	L2.17	unidentified river at Cochin (an outlet of the Periyar?)	India (Kochi)			river	inferred		No page read names a river Mangate; the Periyar is a guess, unverified. Nominative doubtful (Mangas, Mangatis?). No coordinates.
colanum	Colānum	Colānī Colānum Colānō	L2.18	Kollam (Quilon)	India (Kerala)	8.8851	76.5914	town	stated	https://en.wikipedia.org/wiki/Kollam	
conceptio	Conceptiōnis īnsula	Conceptiōne	L2.20	Ascension Island	South Atlantic	-7.9333	-14.3667	isles	stated	https://en.wikipedia.org/wiki/Jo%C3%A3o_da_Nova ; https://en.wikipedia.org/wiki/3rd_Portuguese_India_Armada_(Nova,_1501)	Two chronicles, and Maffei after them, name it from the Conception; the Cantino map (1502) has Ascension. Also a footnote (L2-notes.md 4).
helena	Sānctæ Helenæ īnsula	Helenæ	L2.20	Saint Helena	South Atlantic	-15.965	-5.715	isles	stated	https://en.wikipedia.org/wiki/Saint_Helena ; https://en.wikipedia.org/wiki/Jo%C3%A3o_da_Nova	Map only (no note: Maffei explains the name).
meca	Meca	Mecam	L2.21	Mecca	Saudi Arabia	21.4225	39.8233	town	stated	https://en.wikipedia.org/wiki/Mecca	Maffei puts the Prophet's tomb here; it is at Medina (https://en.wikipedia.org/wiki/Prophet%27s_Mosque).
cranganor	Cranganor	Cranganōrem Cranganōre Cranganōris Cranganōrī	L2.21	Kodungallur (Cranganore)	India (Kerala)	10.2338	76.1946	town	stated	https://en.wikipedia.org/wiki/Kodungallur	
socotora	Socotora	Socotoram	L2.22	Socotra	Yemen	12.51	53.92	isles	stated	https://en.wikipedia.org/wiki/Socotra	
coromandel	Cōromandel	Cōromandelis Cōromandelem Cōromandeliō	L2.22	Coromandel Coast	India (Tamil Nadu and Andhra Pradesh)	13.3667	80.3333	coast	stated	https://en.wikipedia.org/wiki/Coromandel_Coast	Nominative doubtful. Maffei: a kingdom (rēgnum) and a coast (tractus).
meliapor	Meliāpōr	Meliāpōr Meliāpōre	L2.23	Mylapore (Chennai)	India (Tamil Nadu)	13.0368	80.2676	town	stated	https://en.wikipedia.org/wiki/Mylapore	Maffei: the Portuguese renamed it from St Thomas (São Tomé de Meliapor).
calamina	Calamīna	Calamīnā	L2.26	Calamina, the place of St Thomas's death in one tradition (Mylapore or St Thomas Mount?)	India			town	inferred	https://www.newadvent.org/cathen/13382b.htm	No trace of the place survives; Maffei reports it as others' view. No coordinates.
edessa	Edessa	Edessam	L2.26	Edessa (Şanlıurfa)	Turkey	37.15	38.7825	town	stated	https://en.wikipedia.org/wiki/Edessa	Maffei: Edessam Mesopotamiæ.
gangeticus	Gangeticus sinus	Gangeticī	L2.26	Bay of Bengal	Indian Ocean	15	88	bay	stated	https://en.wikipedia.org/wiki/Bay_of_Bengal	
erythraeae	Faucēs Erythrææ	Erythræās	L2.34	Bab al-Mandab Strait	Yemen, Djibouti and Eritrea	12.5833	43.3333	strait	inferred	https://en.wikipedia.org/wiki/Bab_al-Mandab_Strait	Inferred from the sense: the mouth of the Red Sea, where Sodré went to stop the Arab ships.
curiamuria	Cūria mūria īnsula	Cūriam mūriam	L2.34	Khuriya Muriya (Kuria Muria) Islands	Oman (Dhofar)	17.5	56.0	isles	stated	https://en.wikipedia.org/wiki/Khuriya_Muriya_Islands ; https://en.wikipedia.org/wiki/Vicente_Sodr%C3%A9	Maffei puts it near Cape Guardafui; the islands are off Oman, some 800 km away (our arithmetic). Also a footnote (L2-notes.md 4).
repelinum	Repelīnum	Repelīnī Repelīnum Repelīnēnsis	L2.35	Edappally (Repelim)	India (Kochi)	10.0254	76.3096	town	stated	https://en.wikipedia.org/wiki/5th_Portuguese_India_Armada_(Albuquerque,_1503) ; https://en.wikipedia.org/wiki/Edappally	Nominative doubtful (Repelīnum or Repelīnus). Repelīnī vada: the ford where Naramuīnus fell.
vaipinum	Vaipinum	Vaipinum Vaipinēnsis	L2.37	Vypin Island	India (Kochi)	10.1024	76.2044	isles	stated	https://en.wikipedia.org/wiki/Kingdom_of_Cochin ; https://franpritchett.com/00generallinks/kerr/vol02chap06sect07.html	Coordinates: Wikidata Q3139226.
chirivaipinum	Chirivaipinum	Chirivaipinum	L2.38	unidentified town near Cochin (Castanheda's Charanaipin; perhaps Cherai on Vypin)	India (Kochi)			town	inferred	https://franpritchett.com/00generallinks/kerr/vol02chap06sect07.html	Cherai is our guess, unverified. No coordinates.
cambalanum	Cambalānum	Cambalānum	L2.38	Kumbalam	India (Kochi)	9.90	76.31	town	stated	https://en.wikipedia.org/wiki/5th_Portuguese_India_Armada_(Albuquerque,_1503) ; https://en.wikipedia.org/wiki/Kumbalam,_Ernakulam	The armada page: Kumbalam (Cambalão).
brava	Brāva	Brāvæ	L2.41	Barawa (Brava)	Somalia	1.1133	44.0303	town	stated	https://en.wikipedia.org/wiki/Barawa ; https://en.wikipedia.org/wiki/5th_Portuguese_India_Armada_(Albuquerque,_1503)	
tanor	Tanor	Tanōris	L2.51	Tanur (the kingdom of Tanur)	India (Kerala)	10.97	75.87	region	stated	https://en.wikipedia.org/wiki/Kingdom_of_Tanur	
pandarana	Pandarāna	Pandarānæ	L2.51	Koyilandy (Panthalayani Kollam)	India (Kerala)	11.439	75.695	town	stated	https://en.wikipedia.org/wiki/Koyilandy ; https://en.wikipedia.org/wiki/6th_Portuguese_India_Armada_(Albergaria,_1504)	Portuguese Pandarani. Nominative doubtful (Pandarāna or Pandarānē).
visensis	Visēnsis urbs	Visēnsis	L2.52	Viseu	Portugal	40.6667	-7.9167	town	stated	https://en.wikipedia.org/wiki/Viseu ; https://en.wikipedia.org/wiki/Diogo_Ortiz_de_Vilhegas	Named only in the title of its bishop, Ortizius. Index only.
```

**Decision:** 2026-12-23, Nathan: "Accept as recommended". Applied.

## Settled without you

**Misprints: no *Ed. 1588* notes.** The draft was compared with the printed text word by word. Its corrections are slips of
one letter or of spacing, which decided 12 corrects silently: *logue*, *integrara*, *digerendasmerces*,
*quinquemillibus*, *namis*, and *naue squàmprimum* for *naues quàmprimum* (L2.17). In the last, *naue* happens to be a
word too, but only because the *s* slid to the next one. *Sybillæ* and *cæcidit* are spellings.

**No note** (book 1's reasons):
- *Known to every reader:* Noah, St Thomas, the Magi, John the Baptist, St Bartholomew.
- *Maffei explains them:* Michael the yogi, Naubeadarinus, Naramuinus, Cojesalles, Sagamus, Pirimal, the Sibyl, the
  boy-king of Quilon's guardians, the *miticālia*.
- *No source found:* Rhotericus the Dominican (L2.41), searched again without result.
- *Peoples:* the *Īnsubrēs* (Milanese) and *Illyricī* of L2.33 are ordinary classical names. The *Hierōnymiāna familia*
  (L2.1) is plain from *monachī*.
- *Brazilian plants and animals* (L2.6–L2.10): no glosses (decided 6), and Maffei describes each.

**The draft list's discrepancies a–m:**

| | What | Outcome |
|---|---|---|
| a | *Petrō Dīā* | item 2 |
| b, c | *Conceptiōne*, *Cūriam mūriam* | item 4 |
| d | The "Armenian" patriarch (L2.27) | No note. The bishops came from the Church of the East; the Portuguese called them Armenians (https://en.wikipedia.org/wiki/Thomas_of_Cana, citing Kollaparambil 1992). It is the usage of Maffei's sources. |
| e | Coelho's six ships (L2.20) | Later pass. Six ships fits his voyage of 1503, not 1501. |
| f | Naramuinus a sister's son (L2.35) | Nothing. One page says "son". |
| g | Four friars escaped with Henrique (L2.15) | Nothing. The pages have three or five of eight killed. |
| h | Albuquerque home at the end of July 1504 (L2.43) | Later pass. The fleet's page has 16 September. |
| i | The losses at Pandarana (L2.51) | Nothing. Close to the page's figures. |
| j | Trimumpara's reign | item 3 |
| k | *Sybillæ* | Settled as *Sibyllæ* (decided 24). |
| l | Henry's chapel at Belém (L2.1) | Nothing. No error shown. |
| m | The tomb at Mecca | item 5 |

## Unverified

- **The sources of items 1–5** are English Wikipedia, except for Moreno and the 1515 birth year of Osório. They are good enough for dates, as in book 1.
- **The primary chronicles** (Barros, Góis) were not opened; what they say is quoted from those pages.
- **Item 6's sources and coordinates** were not reopened, apart from João da Nova's page, Sodré's, the Khuriya Muriya
  Islands' and those on the 2nd and 5th fleets. Whether Cabral anchored at modern Porto Seguro is unverified.
- **Francisco de Albuquerque's death:** *obiit 1504* rests on his ships leaving India in February 1504 and never being
  heard of again.
