# Maffei book 3: the identifying notes and places (proposals)

*Prepared 2026-12-23. All five items accepted and applied the same day.*

**Five decisions.** If you take every recommendation, book 3 gets **12 footnotes** and `places.tsv` gets **29 rows**. The formulas are book 1's
(`L1-notes.md` item 1). A person has one note, at the first mention in the work, so Alexander VI, Ferdinand, Barros, Albuquerque and Pacheco get none.

**What was checked.** On a copy, the rows were added and `propose`, `check` and the tests passed; with the notes taken out the draft was byte for byte the
same. Every form in item 4 stands in the draft, and `first` is its first section. The dates are from the openings of the English Wikipedia
articles named, read 2026-12-23.

## 1. Ten people

| Copy | Word | Note | Who | Source |
|---|---|---|---|---|
| L3.2#1 | *Campsōne* | *Ægyptī rēx 1501–1516.* | Al-Ashraf Qansuh al-Ghuri, sultan of Egypt | https://en.wikipedia.org/wiki/Al-Ashraf_Qansuh_al-Ghuri |
| L3.6#1 | *Almeidam* | *Lūsītānus nauarchus, circā 1450–1510.* | Francisco de Almeida | https://en.wikipedia.org/wiki/Francisco_de_Almeida |
| L3.9#1 | *Laurentius* | *Lūsītānus nauarchus, circā 1480–1508.* | Lourenço de Almeida, his son | https://en.wikipedia.org/wiki/Lourenço_de_Almeida |
| L3.11#1 | *Gnaia* | *Nauarchus, obiit 1506.* | Pero de Anaia | https://en.wikipedia.org/wiki/Pero_de_Anaia |
| L3.16#1 | *Patritius* | *Vulgō Ludovico di Varthema, peregrīnātor, circā 1470–1517.* | Ludovico di Varthema, the traveller | https://en.wikipedia.org/wiki/Ludovico_di_Varthema |
| L3.19#1 | *Sabajus* | *Yusuf Adil Shah, 1450–1510.* | Yusuf Adil Shah, ruler of Bijapur | https://en.wikipedia.org/wiki/Yusuf_Adil_Shah |
| L3.21#1 | *Dōrotheus* | *Fertur vīxisse circā 255–362.* | Dorotheus of Tyre: “said to have lived about 255–362” | https://en.wikipedia.org/wiki/Dorotheus_of_Tyre |
| L3.22#1 | *Acunia* | *Lūsītānus nauarchus, circā 1460–1540.* | Tristão da Cunha | https://en.wikipedia.org/wiki/Tristão_da_Cunha |
| L3.36#1 | *Nonnium* | *Lūsītānus nauarchus, circā 1487–1539.* | Nuno da Cunha, his son | https://en.wikipedia.org/wiki/Nuno_da_Cunha |
| L3.39#1 | *Ismaēlis* | *Persārum rēx 1501–1524.* | Ismail I, shah of Persia | https://en.wikipedia.org/wiki/Ismail_I |

- *Patritius*: Maffei's Ludovicus Patritius Romanus, who wrote up his travels and slipped out of Calicut to warn the Portuguese, is known as Varthema.
  The identification is from general knowledge; the article confirms the book and his stay at Calicut and Cananor.
- *Dōrotheus*: the page's dates would make him over 100, so the note says *fertur*, "is said".
- *Sabajus*: Maffei gives his son the title *Idalcan*; the page gives the father the names Adil Khan and Hidalcão.

**Apply:** append to `data/decisions/maffei.notes.tsv`:
```
L3.2#1	Campsōne	Ægyptī rēx 1501–1516.
L3.6#1	Almeidam	Lūsītānus nauarchus, circā 1450–1510.
L3.9#1	Laurentius	Lūsītānus nauarchus, circā 1480–1508.
L3.11#1	Gnaia	Nauarchus, obiit 1506.
L3.16#1	Patritius	Vulgō Ludovico di Varthema, peregrīnātor, circā 1470–1517.
L3.19#1	Sabajus	Yusuf Adil Shah, 1450–1510.
L3.21#1	Dōrotheus	Fertur vīxisse circā 255–362.
L3.22#1	Acunia	Lūsītānus nauarchus, circā 1460–1540.
L3.36#1	Nonnium	Lūsītānus nauarchus, circā 1487–1539.
L3.39#1	Ismaēlis	Persārum rēx 1501–1524.
```

**Decision:** 2026-12-23, Nathan: "Accept as recommended". Applied.

## 2. Two notes on things

- **2.1 *Jācōbītārum*** (3.24), the Jacobites, whose heresy Maffei finds on Socotra: "Syrian Christians, named after Jacob Baradaeus, bishop of
  Edessa (died 578)". Source: https://en.wikipedia.org/wiki/Jacob_Baradaeus. (That the sect is named after him is from general knowledge.)
- **2.2 *lōcustæ*** (3.31), the miracle at Cananor: "A sea creature like a crab". The sea throws up lobsters, not locusts, and a reader will take the
  common meaning. The English article on the siege of Cannanore, following Castanheda, has "a tidal wave of lobsters" on 15 August.

Recommended: both.

**Apply:** append to `data/decisions/maffei.notes.tsv`:
```
L3.24#1	Jācōbītārum	Chrīstiānī Syrī, ā Jācōbō Baradæō, Edessæ episcopō (obiit 578), dictī.
L3.31#1	lōcustæ	Animal marīnum cancrō simile.
```

**Decision:** 2026-12-23, Nathan: "Accept as recommended". Applied.

## 3. No note

No page with dates was found for Nuno Vaz Pereira (*Nonnius Vascus*), Lourenço de Brito, Manuel Paçanha (*Passanius*), Afonso de Noronha of Socotra (the
page of that name is another man), António do Loureiro or the renegade António Fernandes. Atar (Khwaja Ata) and the boy king Zeifadinus are
explained by Maffei himself. *Candacēs* and *Mahomēs Anconinus* are clear enough in their sentences. Recommended: no note on any.

**Decision:** 2026-12-23, Nathan: "Accept as recommended". Applied.

## 4. The places

Index only; no footnotes (decided 11). "Inferred" is my identification, not the source's.

| Latin | First | Today | Status |
|---|---|---|---|
| *Armūzia* | L3.1 | Hormuz Island | stated |
| *Malāca* | L3.1 | Malacca (Melaka) | stated |
| *Sincapurānum fretum* | L3.1 | Singapore Strait | stated |
| *Cairum seu Babylōn* | L3.3 | Old Cairo (Babylon Fortress) | inferred |
| *Sīna mōns* | L3.4 | Mount Sinai | stated |
| *Monomotāpæ rēgnum* | L3.11 | Mutapa kingdom | stated |
| *Genua* | L3.19 | Genoa | stated |
| *Molūcæ* | L3.20 | Moluccas (Maluku Islands) | stated |
| *Māldīvæ* | L3.20 | Maldives | stated |
| *Piscāria ōra* | L3.20 | Pearl Fishery Coast | stated |
| *Dēlī rēgnum* | L3.21 | Delhi, or Mount Deli (Ezhimala)? | inferred |
| *Tyrus* | L3.21 | Tyre | stated |
| *Calles* | L3.21 | Galle | inferred |
| *Oja* | L3.23 | Oja (Hoja), between Malindi and Lamu; site not settled | inferred |
| *Lamēnsis urbs* | L3.23 | Lamu | stated |
| *Fartacum rēgnum* | L3.25 | Mahra (Cape Fartak) | inferred |
| *Beninum* | L3.25 | port and fort on Socotra (Suq) | inferred |
| *Siagrum prōmunturium* | L3.39 | Ras al-Hadd | stated |
| *Calajātum* | L3.39 | Qalhat | stated |
| *Curiātum* | L3.40 | Quriyat (Qurayyat) | stated |
| *Mascatum* | L3.41 | Muscat | stated |
| *Xoar* | L3.43 | Sohar | stated |
| *Orfazānum* | L3.43 | Khor Fakkan | stated |
| *Carmānia* | L3.47 | Kerman coast | stated |
| *Turumbācum* | L3.54 | wells on Hormuz Island; site not settled | inferred |
| *Quexomen īnsula* | L3.56 | Qeshm | stated |
| *Larecium rēgnum* | L3.56 | Larak Island, or Lar? | inferred |
| *Lara* | L3.56 | Lar | stated |
| *Baharēnum īnsula* | L3.56 | Bahrain | stated |

**Apply:** append to `data/places.tsv`:
```
armuzia	Armūzia	Armūziam Armūziæ Armūziā Geru	L3.1	Hormuz Island	Iran	27.0675	56.46	isles	stated	https://en.wikipedia.org/wiki/Hormuz_Island	Maffei's city Armūzia on the island Geru.
malaca	Malāca	Malācam	L3.1	Malacca (Melaka)	Malaysia	2.2	102.25	town	stated	https://en.wikipedia.org/wiki/Malacca	
sincapura	Sincapurānum fretum	Sincapurānō	L3.1	Singapore Strait	Singapore	1.22	103.92	strait	stated	https://en.wikipedia.org/wiki/Singapore_Strait	
cairum	Cairum seu Babylōn	Cairō Babylōne	L3.3	Old Cairo (Babylon Fortress)	Egypt	30.0061	31.2297	town	inferred	https://en.wikipedia.org/wiki/Babylon_Fortress	Maffei gives the two names as one town, across the Nile from the ruins of Memphis.
sina	Sīna mōns	Sīna	L3.4	Mount Sinai	Egypt	28.5394	33.9754	mountains	stated	https://en.wikipedia.org/wiki/Mount_Sinai	
monomotapa	Monomotāpæ rēgnum	Monomotāpæ	L3.11	Mutapa kingdom	Zimbabwe and Mozambique			region	stated	https://en.wikipedia.org/wiki/Mutapa_Empire	Named by its king.
genua	Genua	Genuā	L3.19	Genoa	Italy	44.4072	8.9339	town	stated	https://en.wikipedia.org/wiki/Genoa	
molucae	Molūcæ	Molūcīs	L3.20	Moluccas (Maluku Islands)	Indonesia	-3	129	isles	stated	https://en.wikipedia.org/wiki/Maluku_Islands	
maldivae	Māldīvæ	Māldīvās Māldīvānā	L3.20	Maldives	Maldives	4.18	73.51	isles	stated	https://en.wikipedia.org/wiki/Maldives	
piscaria	Piscāria ōra	Piscāriæ	L3.20	Pearl Fishery Coast	India			coast	stated	https://en.wikipedia.org/wiki/Pearl_Fishery_Coast	The coast of India facing Ceylon.
deli	Dēlī rēgnum	Dēlī	L3.21	Delhi, or Mount Deli (Ezhimala)?	India			region	inferred	https://en.wikipedia.org/wiki/Delhi_Sultanate ; https://en.wikipedia.org/wiki/Ezhimala_(hill,_Kannur)	Which is meant is not settled.
tyrus	Tyrus	Tyrī	L3.21	Tyre	Lebanon	33.2708	35.1961	town	stated	https://en.wikipedia.org/wiki/Tyre,_Lebanon	Named only in the title of its bishop.
calles	Calles	Calles	L3.21	Galle	Sri Lanka	6.0328	80.2156	town	inferred	https://en.wikipedia.org/wiki/Galle	
oja	Oja	Ojā Ojēnsis	L3.23	Oja (Hoja), between Malindi and Lamu; site not settled	Kenya			town	inferred	https://en.wikipedia.org/wiki/Battle_of_Barawa	
lamus	Lamēnsis urbs	Lamēnsis	L3.23	Lamu	Kenya	-2.2694	40.9022	town	stated	https://en.wikipedia.org/wiki/Lamu	Named only by its ruler.
fartacum	Fartacum rēgnum	Fartacum Fartacas Fartacēs	L3.25	Mahra (Cape Fartak)	Yemen	15.8	51.7333	region	inferred	https://en.wikipedia.org/wiki/Mahra_Sultanate	Named by its king and people.
beninum	Beninum	Beninum	L3.25	port and fort on Socotra (Suq)	Yemen			town	inferred	https://en.wikipedia.org/wiki/Socotra	The article has the Portuguese landing at Suq in 1507; that Maffei's Beninum is Suq is an inference.
siagrum	Siagrum prōmunturium	Siagrum Rosalgatum	L3.39	Ras al-Hadd	Oman	22.517	59.767	cape	stated	https://en.wikipedia.org/wiki/Ras_al_Hadd	Also Rosalgatum.
calajatum	Calajātum	Calajātum	L3.39	Qalhat	Oman	22.7	59.3667	town	stated	https://en.wikipedia.org/wiki/Qalhat	
curiatum	Curiātum	Curiātum	L3.40	Quriyat (Qurayyat)	Oman	23.32	58.908	town	stated	https://en.wikipedia.org/wiki/Qurayyat,_Oman	
mascatum	Mascatum	Mascatum	L3.41	Muscat	Oman	23.5889	58.4083	town	stated	https://en.wikipedia.org/wiki/Muscat	
xoar	Xoar	Xoārem	L3.43	Sohar	Oman			town	stated	https://en.wikipedia.org/wiki/Sohar	The article read gives no coordinates.
orfazanum	Orfazānum	Orfazānum	L3.43	Khor Fakkan	United Arab Emirates	25.3333	56.35	town	stated	https://en.wikipedia.org/wiki/Khor_Fakkan	
carmania	Carmānia	Carmānicum Carmāniæ	L3.47	Kerman coast	Iran			region	stated	https://en.wikipedia.org/wiki/Kerman_province	
turumbacum	Turumbācum	Turumbācum	L3.54	wells on Hormuz Island; site not settled	Iran			town	inferred		Four miles from the city.
quexome	Quexomen īnsula	Quexomen	L3.56	Qeshm	Iran	26.7675	55.7725	isles	stated	https://en.wikipedia.org/wiki/Qeshm_Island	
larecius	Larecium rēgnum	Lareciī	L3.56	Larak Island, or Lar?	Iran			region	inferred	https://en.wikipedia.org/wiki/Larak_Island	
lara	Lara	Larā	L3.56	Lar	Iran	27.6619	54.3231	town	stated	https://en.wikipedia.org/wiki/Lar,_Iran	
baharenum	Baharēnum īnsula	Baharēnō	L3.56	Bahrain	Bahrain	26.0764	50.5535	isles	stated	https://en.wikipedia.org/wiki/Bahrain	
```

**Decision:** 2026-12-23, Nathan: "Accept as recommended". Applied.

## 5. *Suezium* → *Suēzium* in settled book 1

You accepted *Suēzium* for book 3 (`L3-names-quantities.md` 1). That page did not say that book 1 has the word once too (1.47, *ad urbem Hērōum
Suezium*), as do the place list and book 1's map.

**Apply:** in `text/L1.xml`, `Suezium` → `Suēzium`; in `data/places.tsv`, the row `suezium`, column `latin` and its forms; in `maps/places-L1.tsv` and
`maps/map_L1.py`, the label `Suezium` → `Suēzium`, then the map rendered again.

**Decision:** 2026-12-23, Nathan: "Accept as recommended". Applied.
