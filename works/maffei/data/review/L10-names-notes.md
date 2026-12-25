# Maffei book 10: people, places, notes and quantities of names (proposals)

*Drafted 2026-12-24. Nothing here is applied.* W = the English Wikipedia article named, "pt" the Portuguese one; the pages cited were read through the public API 2026-12-24 (mostly their openings; coordinates from the same source).
"The tool" is `python -m pipeline latin macron`. What no page read shows is marked *unverified*.

**Six decisions.** If you take every recommendation, book 10 gets **10 footnotes** (6 on people, 1 on a people, 1 on the text, 2 correcting Maffei), `places.tsv` gets **35 rows**, and **12 names** get marks.

**Order.** None of the notes stands on a word that item 3 changes. Two notes have *Ternātis* and *Geilōlī*: the first mark is book 5's proposal, the second item 3's; without them they lose the mark.

**Books 8 and 9.** `L8-names-notes.md` and `L9-names-notes.md` were written at the same time as this page and have been compared with it.

**What was checked.** On a scratch copy, the Apply blocks of books 10 and 11 were added; `propose` and `check` passed for both books. With only the notes and places in, the text was the same but for the notes; with the quantities in
(`propose` run on books 4–11), only the names listed changed. The tests were not run.

## 1. People, and a people

| Copy | Word | Note | Who | Source |
|---|---|---|---|---|
| L10.2#1 | *Naiteās* | *Gēns Indiæ (hodiē Nawayath).* | the Nawayath, "also called Nait, Naiti", Muslims of the west coast | https://en.wikipedia.org/wiki/Nawayath |
| L10.9#1 | *Sofar* | *Vulgō Khoja Zufar, circā 1500–1546.* | "Coge Sofar" in Portuguese; the main enemy in book 11 | https://en.wikipedia.org/wiki/Khoja_Zufar |
| L10.13#1 | *Catabrunus* | *Posteā Geilōlī rēx circā 1536–1551.* | Katarabumi, regent and then king of Jailolo | https://en.wikipedia.org/wiki/Sultanate_of_Jailolo |
| L10.39#1 | *Aerium* | *Ternātis rēx 1535–1570.* | Hairun Jamilu | https://en.wikipedia.org/wiki/Hairun |
| L10.45#1 | *Galvānī* | *Lūsītānus dux et historicus, circā 1490–1557.* | António Galvão, captain at Ternate 1536–1540 | https://en.wikipedia.org/wiki/Ant%C3%B3nio_Galv%C3%A3o |
| L10.47#1 | *Alphōnsī* | *Emmanuēlis rēgis fīlius, 1509–1540.* | the Cardinal-Infante Afonso | https://en.wikipedia.org/wiki/Cardinal-Infante_Afonso_of_Portugal |
| L10.64#1 | *Fernandus* | *Fernando Vaqueiro, obiit 1535.* | Franciscan, titular bishop of Aureopolis, sent to India about 1531–1532 | https://pt.wikipedia.org/wiki/Fernando_Vaqueiro |

- *Naiteās*: the page does not mention Rander. The identification rests on the name and on their being Muslims of that coast.
- *Sofar*: Maffei makes him a Chian of Italian origin; the page has him born at Otranto, in Italy, of an Albanian family. The page puts his birth "probably a few years before 1500".
- *Catabrunus*: the poisoned boy king of 10.43 and the usurpation are in the page (Firuz, "about 1536"). It has the Portuguese as the poisoners, with Katarabumi's knowledge.
- *Galvānī*: *dux et historicus* and not *nauarchus*, since he governed the Moluccas and wrote. His father Duarte has his own note (7.57, `L7-names-notes.md`).

**Apply:** append to `data/decisions/maffei.notes.tsv`:
```
L10.2#1	Naiteās	Gēns Indiæ (hodiē Nawayath).
L10.9#1	Sofar	Vulgō Khoja Zufar, circā 1500–1546.
L10.13#1	Catabrunus	Posteā Geilōlī rēx circā 1536–1551.
L10.39#1	Aerium	Ternātis rēx 1535–1570.
L10.45#1	Galvānī	Lūsītānus dux et historicus, circā 1490–1557.
L10.47#1	Alphōnsī	Emmanuēlis rēgis fīlius, 1509–1540.
L10.64#1	Fernandus	Fernando Vaqueiro, obiit 1535.
```

**Decision:** (open)

## 2. The note already asked for, and two places where Maffei errs

- **2.1 *convehendum*** (10.27), the note you asked for (`L4-L11-questions.md` 2). The text keeps Florence's *-um*, which has *certam … partem* to agree with.
- **2.2 *septimō*** (10.50). Maffei puts the storming of Tidore on St Thomas's day, 21 December 1537. W "Dayal of Ternate" and W "Ternatean–Portuguese conflicts" have Galvão arrive in October 1536 and win on 21 December of that year, and the first puts Dayal's
  (*Aialus*'s) death in December 1536. The day agrees; the year is one too late.
- **2.3 *Orientem*** (10.60). Maffei puts the island Macazar forty-five leagues **east** of the Moluccas. Sulawesi lies to their west (W: Sulawesi at 121° E, Ternate at 127° E). It is the mirror of 5.35, where he has Halmahera west of them
  (`L5-names-notes.md` 7.2, *Rēctē Orientem*). Recommended if you take that one; it depends on *Macazar* being Sulawesi, which the name, the length and the products support.

Recommended: all three.

**Apply:** append to `data/decisions/maffei.notes.tsv`:
```
L10.27#1	convehendum	Sīc ed. 1588, prō convehendam.
L10.50#1	septimō	Rēctē sextō.
L10.60#1	Orientem	Rēctē Occidentem.
```

**Decision:** (open)

## 3. Quantities of names no source marks

The rule is root `HUMAN.md` decided 18: (1) the source language's own length; (2) Latin tendencies; (3) modern stress on the Latin penult; else unmarked. The tool knows none of these forms, except *vēlōsus* (Gaffiot, "fleecy": another word). No row touches books 1–3.

| Name | Copies in 10 | In 11 | Proposed | Step | Evidence | Confidence |
|---|---:|---:|---|---|---|---|
| *Azedecan* | 5 | 0 | *Azedecān* | 1 | W "Asad Khan (Bijapuri noble)"; *khān* long, as the settled *Idalcān* | high |
| *Mangalor* | 1 | 2 | *Mangalōr, -ōris* | 1 | W "Mangaluru": Kannada [mɐŋɡɐɭuːru], *ū* as Maffei's *o*. The Mangalor of book 11 is another town (Mangrol) with the same Latin name | high |
| *Velosus* | 1 | 0 | *Velōsus* | 2, 3 | *-ōsus*; Portuguese *Veloso*, by its spelling | high |
| *Geilolum*, *Geilolius* | 9 | 1 | *Geilōlum*, *Geilōlius* | 3 | W "Sultanate of Jailolo": *Jailolo*, "also spelt Gilolo", by its spelling; as *Ternātes* | medium |
| *Mindanaum* | 5 | 0 | *Mindanāum* | 3 | Spanish *Mindanao*, by its spelling; a long vowel before a vowel as in *Bornēum* | medium |
| *Camiguinus* | 1 | 0 | *Camiguīnus* | 2, 3 | *-īnus*; modern *Camiguin*, stressed on the end (unverified) | medium |
| *Cetiganum* | 1 | 0 | *Cetigānum* | 2 | *-ānum*, as *Ceilānum*, *Cambalānum* | low |
| *Siliganum* | 1 | 0 | *Siligānum* | 2 | the same | low |
| *Pimilaranus* | 1 | 0 | *Pimilarānus* | 2 | *-ānus* | low |
| *Vaigamanō* | 1 | 0 | *Vaigamānō* | 2 | *-ānus*, "of Waigama" | low |
| *Tamaranus* | 1 | 0 | *Tamarānus* | 2 | *-ānus* | low |
| *Momoja* | 6 | 0 | *Momōja* | 3 | only for consistency: *Timōja* in `L4-names-notes.md`, the same ending. If you refuse that one, refuse this | low |

**Already in another book's list**, with copies here: *Ternātes* (39 copies in books 10–11 with its adjective), *Tidōris*, *Amboīnum*, *Almansōris*, *Camarānum* (book 5); *Nizāmalucō*, *Bārdēsiāna* (book 4); *Boahātes*, *Fonsēca*, *Maquiēnum* (book 8); *Bombaīnum*, *Tānahēnsis* (book 9).

***Bacianius*, king of Bacan** (4 copies), goes with *Bacianum*. Book 8's list proposes *Baciān-* on the suffix (step 2), against the modern stress on the first syllable (W "Sultanate of Bacan": [ˈbat͡ʃan], step 3). By the order of the rule the suffix decides, and its row would give *Baciānius* here too.
Recommended: accept or refuse that row for all books together; nothing in this page's Apply block.

**Left unmarked.** Short in the source, or no evidence: *Surratum* (`L4-names-notes.md`), *Damanum* (W "Daman, India": [d̪əmən], short), *Rainelum*, *Agazinum*, *Naiteæ*, *Mustafa*, *Sofar*, *Aerius*, *Aroezius*, *Aialus*, *Tabaria*, *Rades*, *Cacil*, *Catabrunus*, *Vaiacus*, *Vaidua*, *Bojus*, *Zamafum*,
*Tabona*, *Tolocum*, *Turotum*, *Turutum*, *Calamata*, *Palatia*, *Gicum*, *Siriagum*, *Quibibius*, *Mincimbus*, *Papuæ*, *Ativa*, *Mantelum*, *Nucivelis*, *Bardor*, *Carnabecus*. Penult closed, a diphthong, or before a vowel: *Macazar* (W "Makassar"), *Butuanius*, *Vaigeus*, *Celebii*, *Pereria*, *Silveria*,
*Menesius*, *Azevedius*, *Vinagrius*, *Freita*, *Focatia*. *Raciolum* is question 1.

**Apply:** append to `data/rules/macrons.tsv`:
```
azedecan	azedecān	approved	names rule, accepted for book 10 (L10-names-notes.md)
mangalor	mangalōr	approved	names rule, accepted for book 10 (L10-names-notes.md)
geilol	geilōl	approved	names rule, accepted for book 10 (L10-names-notes.md)
mindana	mindanā	approved	names rule, accepted for book 10 (L10-names-notes.md)
camiguin	camiguīn	approved	names rule, accepted for book 10 (L10-names-notes.md)
cetigan	cetigān	approved	names rule, accepted for book 10 (L10-names-notes.md)
siligan	siligān	approved	names rule, accepted for book 10 (L10-names-notes.md)
pimilaran	pimilarān	approved	names rule, accepted for book 10 (L10-names-notes.md)
uaigaman	vaigamān	approved	names rule, accepted for book 10 (L10-names-notes.md)
tamaran	tamarān	approved	names rule, accepted for book 10 (L10-names-notes.md)
momoi	momōj	approved	names rule, accepted for book 10 (L10-names-notes.md)
```
and append or set in `data/decisions/maffei.forms.tsv`: `L10.37#1 velosus Velōsus`.

**Decision:** (open)

## 4. The places

Index only; no footnotes (`works/maffei/HUMAN.md` decided 11). "Inferred" is my identification, not the source's; "uncertain" is a guess or nothing. The forms are given as item 3 would mark them, from books 10 and 11.

| Latin | First | Today | Status |
|---|---|---|---|
| *Rainelum* | L10.1 | Rander | stated |
| *Damanum* | L10.5 | Daman | stated |
| *Agazinum* | L10.5 | Agashi | inferred |
| *Mangalōr* (Malabar coast) | L10.8 | Mangaluru (Mangalore) | stated |
| *Geilōlum* | L10.13 | Jailolo | stated |
| *Mauricæ īnsulæ seu Morum* | L10.14 | Moro: Morotai and the coast of northern Halmahera | stated |
| *Zamafum* | L10.15 | unidentified town of the Moro coast | uncertain |
| *Tabona* | L10.21 | Tobona, a village on Ternate | stated |
| *Turotum* | L10.24 | unidentified stronghold on Ternate | uncertain |
| *Bornēum īnsula* | L1.46 | Borneo | stated |
| *Bornēum urbs* | L10.25 | Brunei (the old capital) | inferred |
| *Momōja* | L10.37 | Mamuya, northern Halmahera? | uncertain |
| *Mindanāum* | L10.40 | Mindanao | stated |
| *Siriagum* | L10.40 | Surigao? | inferred |
| *Papuæ īnsulæ* | L10.41 | Raja Ampat Islands | inferred |
| *Vaigamānus* | L10.41 | Waigama | inferred |
| *Vaigeus* | L10.41 | Waigeo | inferred |
| *Quibibius* | L10.41 | Gebe? | uncertain |
| *Mincimbus* | L10.41 | unidentified Papuan island | uncertain |
| *Turutum* | L10.45 | unidentified fort near Ternate | uncertain |
| *Palatia* | L10.45 | unidentified fort near Ternate | uncertain |
| *Calamata* | L10.45 | unidentified fort near Ternate | uncertain |
| *Gicum* | L10.45 | unidentified fort near Ternate | uncertain |
| *Macazar* | L10.59 | Sulawesi (the Makassar country) | inferred |
| *Ativa*, *Mantelum*, *Nucivelis* (three rows) | L10.59 | towns on the coast of Ambon | uncertain |
| *Cetigānum* | L10.62 | unidentified island of the Celebii | uncertain |
| *Siligānum* | L10.62 | unidentified town of Mindanao | uncertain |
| *Butuanius rēx* | L10.63 | Butuan | inferred |
| *Pimilarānus rēx* | L10.63 | unidentified kingdom of Mindanao | uncertain |
| *Camiguīnus rēx* | L10.63 | Camiguin | inferred |
| *Salsetāna portōria* | L10.65 | Salcete, in Goa | inferred |
| *Raciolum* (Goa) | L10.66 | Rachol | stated |
| *Bardor* | L10.66 | unidentified temple near Rachol | uncertain |

- Named first in other books, so their rows belong there: *Surratum*, *Ciaulum*, *Bārdēsium*, *Narsinga* (4); *Ternātes*, *Tidōris*, *Amboīnum*, *Camarānum* (5); *Ponda*, *Raciolum* as Raichur (7); *Bacianum* (8.58), *Maquienum* (8.78), the *Celebes* (8.101), *Tolocum* (9.41), *Bombaīnum* (9.48), *Tanaha* (9.49).
- *Batochīna Maurica* (5.35, Halmahera) and *Mauricæ īnsulæ* are not the same: the first is the whole island, the second its northern coast and Morotai.

**Apply:** append to `data/places.tsv`:
```
rainelum	Rainelum	Rainelum Rainelānī	L10.1	Rander	India	21.2189	72.7962	town	stated	https://en.wikipedia.org/wiki/Rander ; https://en.wikipedia.org/wiki/Gujarati%E2%80%93Portuguese_conflicts	The second article has António da Silveira destroy Surat and Rander in 1530.
damanum	Damanum	Damanum Damanō Damanī	L10.5	Daman	India	20.4169	72.8383	town	stated	https://en.wikipedia.org/wiki/Daman,_India ; https://en.wikipedia.org/wiki/Gujarati%E2%80%93Portuguese_conflicts	
agazinum	Agazinum	Agazinum	L10.5	Agashi	India			town	inferred	https://en.wikipedia.org/wiki/Siege_of_Diu_(1531)	By the name: the article lists Agashi among the towns sacked on this coast in those years. No coordinates read.
mangalor	Mangalōr	Mangalōrem	L10.8	Mangaluru (Mangalore)	India	12.8717	74.8425	town	stated	https://en.wikipedia.org/wiki/Mangalore	On the Malabar side; the Mangalōr of 11.11 and 11.32 is Mangrol in Gujarat.
geilolum	Geilōlum	Geilōliī Geilōlius Geilōlium Geilōlī Geilōlum Geilōliō	L10.13	Jailolo	Indonesia			region	stated	https://en.wikipedia.org/wiki/Sultanate_of_Jailolo	Kingdom and town on the west side of Halmahera. No coordinates in the article read.
mauricae	Mauricæ īnsulæ seu Morum	Mauricæ Mauricās Mauricīs Morum Morō	L10.14	Moro: Morotai and the coast of northern Halmahera	Indonesia	2.3	128.4	isles	stated	https://en.wikipedia.org/wiki/North_Halmahera_Regency ; https://en.wikipedia.org/wiki/Morotai	The coordinates are Morotai's.
zamafum	Zamafum	Zamafum	L10.15	unidentified town of the Moro coast	Indonesia			town	uncertain		Where the Castilians withdrew in 1529.
tabona	Tabona	Tabonam Tabonā	L10.21	Tobona, a village on Ternate	Indonesia			town	stated	https://en.wikipedia.org/wiki/Dayal_of_Ternate	The article tells the same story. No coordinates read.
turotum	Turotum	Turotō	L10.24	unidentified stronghold on Ternate	Indonesia			town	uncertain		Nominative not printed.
borneum	Bornēum īnsula	Bornēum	L1.46	Borneo	Malaysia, Indonesia and Brunei	0	114	isles	stated	https://en.wikipedia.org/wiki/Borneo	First named in book 1, without a row.
borneumurbs	Bornēum urbs	Bornēum	L10.25	Brunei (the old capital)	Brunei	4.5	114.6667	town	inferred	https://en.wikipedia.org/wiki/Sultanate_of_Brunei_(1368%E2%80%931888) ; https://en.wikipedia.org/wiki/Brunei	The king's city, after which Maffei says the island is named. The coordinates are the country's.
momoja	Momōja	Momōja Momōjam Momōjānō Momōjānōs	L10.37	Mamuya, northern Halmahera?	Indonesia			town	uncertain		Maffei puts it in Morum. Mamuya is a guess from the name; no page read.
mindanaum	Mindanāum	Mindanāum Mindanāō	L10.40	Mindanao	Philippines	8	125	isles	stated	https://en.wikipedia.org/wiki/Mindanao	
siriagum	Siriagum	Siriagum	L10.40	Surigao?	Philippines			town	inferred	https://en.wikipedia.org/wiki/Surigao	By the name and the nearness to Mindanao. No coordinates read.
papuae	Papuæ īnsulæ	Papuarum Papuās	L10.41	Raja Ampat Islands	Indonesia	-0.2333	130.5079	isles	inferred	https://en.wikipedia.org/wiki/Raja_Ampat_Islands	By the names of the four kings; the article has Waigeo and Waigama among the old kingdoms.
vaigamanus	Vaigamānus	Vaigamānō	L10.41	Waigama	Indonesia			region	inferred	https://en.wikipedia.org/wiki/Raja_Ampat_Islands	Named by its king. No coordinates read.
vaigeus	Vaigeus	Vaigeō	L10.41	Waigeo	Indonesia	-0.2	130.8333	isles	inferred	https://en.wikipedia.org/wiki/Waigeo	Named by its king.
quibibius	Quibibius	Quibibiō	L10.41	Gebe?	Indonesia			isles	uncertain	https://en.wikipedia.org/wiki/Gebe	Gebe is a guess from the name.
mincimbus	Mincimbus	Mincimbō	L10.41	unidentified Papuan island	Indonesia			isles	uncertain		By elimination perhaps Misool or Salawati; nothing read supports it.
turutum	Turutum	Turutum	L10.45	unidentified fort near Ternate	Indonesia			town	uncertain		Perhaps the Turotum of 10.24.
palatia	Palatia	Palatiam	L10.45	unidentified fort near Ternate	Indonesia			town	uncertain		
calamata	Calamata	Calamatam	L10.45	unidentified fort near Ternate	Indonesia			town	uncertain		
gicum	Gicum	Gicum	L10.45	unidentified fort near Ternate	Indonesia			town	uncertain		Nominative doubtful (Gicum or Gicus).
macazar	Macazar	Macazare Macazar Macazarēs Macazarēnsī	L10.59	Sulawesi (the Makassar country)	Indonesia	-2	121	isles	inferred	https://en.wikipedia.org/wiki/Sulawesi ; https://en.wikipedia.org/wiki/Makassar	Maffei takes it for an island of its own, apart from the Celebii, and puts it east of the Moluccas. The coordinates are Sulawesi's.
ativa	Ativa	Ativam	L10.59	town on the coast of Ambon	Indonesia			town	uncertain		Hatiwe is a guess from the name.
mantelum	Mantelum	Mantelum	L10.59	town on the coast of Ambon	Indonesia			town	uncertain		Nominative doubtful.
nucivelis	Nucivelis	Nucivelem	L10.59	town on the coast of Ambon	Indonesia			town	uncertain		Nusaniwe is a guess from the name. Nominative not printed.
cetiganum	Cetigānum	Cetigānum	L10.62	unidentified island of the Celebii	Indonesia or Philippines			isles	uncertain		
siliganum	Siligānum	Siligānum	L10.62	unidentified town of Mindanao	Philippines			town	uncertain		
butuanius	Butuanius rēx	Butuanius	L10.63	Butuan	Philippines	8.948	125.543	town	inferred	https://en.wikipedia.org/wiki/Butuan	Named by its king.
pimilaranus	Pimilarānus rēx	Pimilarānus	L10.63	unidentified kingdom of Mindanao	Philippines			region	uncertain		Named by its king.
camiguinus	Camiguīnus rēx	Camiguīnus	L10.63	Camiguin	Philippines	9.17	124.72	isles	inferred	https://en.wikipedia.org/wiki/Camiguin	Named by its king. Maffei puts it in Mindanao; it is an island off the coast.
salsetagoa	Salsetāna portōria	Salsetāna	L10.65	Salcete, in Goa	India	15.2125	74.0732	region	inferred	https://en.wikipedia.org/wiki/Salcete	By the company of Bardez. Not the Salsetānæ īnsulæ of 11.17, which are at Mumbai.
rachol	Raciolum (Goa)	Raciolum Raciolānīs Raciolāna	L10.66	Rachol	India	15.3081	74.0053	town	stated	https://en.wikipedia.org/wiki/Rachol	The fort built by the Portuguese in Salcete. Not the Raciolum of 7.63, which is Raichur.
bardor	Bardor	Bardor	L10.66	unidentified temple near Rachol	India			town	uncertain		
```

**Decision:** (open)

## 5. No note

- *Noted or named in an earlier book:* Nonnius Acunia (3.36, noted); Nizamalucus and Zufolarinus (4); Almansor and Boleifes (5.34, notes proposed); Solimanus of 10.9, who is the Mitylenæan of 7.3 (note proposed there: *Vulgō Selman Reis, obiit 1528*).
- *Named first in books 8–9:* Boahates, King John III and Georgius Menesius have notes proposed there (8.59, 8.61, 9.34). Without one: Hector and Antonius Silveria (8.102, 9.24), Aroezius (8.60), Aialus and Tabaria (8.78). Read for them:
  Aialus = Dayal, king of Ternate 1529–1533, died 1536 (https://en.wikipedia.org/wiki/Dayal_of_Ternate); Tabaria = Tabariji, king 1533–1535, died 1545 (https://en.wikipedia.org/wiki/Tabariji_of_Ternate); Aroezius = Darwis, regent, executed 1530 (the page on Dayal);
  Recommended for book 8: `L8.78#1  Aialum  Ternātis rēx 1529–1533, obiit 1536.` and `L8.78#1  Tabariam  Ternātis rēx 1533–1535, obiit 1545.`
- *Azedecan* (10.65): Asad Khan, died 1549. Maffei says himself that he is the Zufolarinus of book 4, so the note belongs there (question 2).
- *Maffei explains them, and no page with dates was found:* Jacobus Silveria, Georgius Castrius, Gomezius Arius, the Castilian Fernandus, Consalvus Pereria, Vincentius Fonseca, Tristanus Ataidius, Velosus, Simon Vasæus, Franciscus Alvarus, Pintus, Sodreus, Vinagrius, Azevedius, Focatia, Franciscus Castrius, Jordanes Freita, Joannes Pereria.
  The pages on Jorge de Castro, Gonçalo Pereira and Tristão de Ataíde are about other men.
- *Maffei explains them:* Rades, Vaiacus, Vaidua, Tamaranus, Bojus, the queen of Ternate, Mustafa, Solimanus of 10.66, Carnabecus. The king of Aden is unnamed.
- *Known:* Propertius, Strabo, the Council of Trent.

**Decision:** (open)

## 6. Questions

1. **_Raciolum_ is two towns.** In 7.63–68 it is Raichur, the city between Bijapur and Narsinga. In 10.66–68 it is Rachol, in Goa: a fort the Portuguese build in the Salsetan toll district (W "Rachol"). `L7-names-notes.md` gives both one row and proposes *Rāciōlum* for all on the Kannada
   name of Raichur, which says nothing about Rachol. Recommended: two rows (item 4), book 7's row without *Rāciōlānīs Rāciōlāna*, and its marks as forms lines for book 7 only, not the stem `raciol`; Rachol stays unmarked.
2. **A note on Zufolarinus at 4.52.** W "Asad Khan (Bijapuri noble)" gives Azedecan's earlier name as Yusuf Lari. That is Maffei's *Zufo-larinus*, whom book 4's list leaves unidentified. Recommended: add to book 4 `L4.52#1  Zufolarīnus  Posteā Azedecān (10.65), obiit 1549.`
3. **_Jacobus_ and _Didacus Silveria_.** 10.1 names *Dīdacum Silveriam* for the Malabar coast; from 10.7 the same commander is *Jācōbus Silveria*, as in book 11. Both are Latin for Diogo (W "Gujarati–Portuguese conflicts": Diogo da Silveira). A reader will take them for two men.
   Recommended: a note on *Jācōbus* (`L10.7#1`), `Īdem ac Dīdacus L10.1.`, once you have accepted that Maffei means one man; it follows from the command alone.
4. **_Solimānus_** is four men in books 7–11: the admiral of 7.3 and 10.9, Azedecan's captain (10.66–71), the sultan (7.7, 11.21) and the pasha of Egypt (11.40). Recommended: nothing here, as the sentences keep them apart.
5. **What Maffei leaves out about Aerius and Tabaria (10.39).** W "Tabariji of Ternate" has Tabaria die at Malacca on 20 October 1545, on his way home to be restored. Maffei agrees that he died there, without the date. Nothing to do.
6. **Agreements checked.** For the elders of Tabona (10.22), the regent's execution (10.24) and the queen's withdrawal, W "Dayal of Ternate" tells the same story as Maffei.
7. **_Caphūram_** (10.25) is marked by the dictionary (Wiktionary *caphūra*). Book 6's list proposes *cāfūræ* on Arabic *kāfūr*. One word, two spellings and two markings. Recommended: leave *caphūram* unless you want the long first *a* in both.
8. **_Turotum_ (10.24) and _Turutum_ (10.45)** may be one stronghold. Recommended: leave both as printed.
9. **Open:** Zamafum, Momōja, the four forts of 10.45, Cetigānum, Siligānum, Pimilarānus, Quibibius, Mincimbus, Bardor, the three towns of Ambon.

**Decision:** (open)
