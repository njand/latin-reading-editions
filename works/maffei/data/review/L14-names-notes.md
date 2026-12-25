# Maffei book 14: people, places, notes and quantities of names (proposals)

*Drafted 2026-12-24. Nothing here is applied.* W = the English Wikipedia article named, read 2026-12-24 through the public API or as a page (mostly the openings; coordinates from the same source). **Dalgado** = S. R. Dalgado, *Glossário Luso-Asiático* I (1919), read in the raw OCR of
https://archive.org/stream/glossriolusoas00dalguoft/glossriolusoas00dalguoft_djvu.txt , not on the page. **CE** = https://encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/ and the entry named. **Oman** = the English translation of the Portuguese documents on Hormuz at
https://sheikhdrsultan.ae/Portal/Publication/2020/POSV9_En/114 and 115. Except for the API texts and Dalgado, the pages were read through a tool that answers questions about them. "The tool" is `python -m pipeline latin macron`. What no page read shows is marked *unverified*.

**Five decisions.** If you take every recommendation, book 14 gets **14 footnotes** (11 on persons, 1 on a family, 1 on a people, 1 on *avelam*), `places.tsv` gets **10 rows** (and new forms in 3), and **7 names** get marks, with one slip put right.

**Order.** Apply the quantities (item 2) last, or change the words with them: a note's `word` must be the draft's. The words of item 1 that item 2 would change are *Berzeum* → *Berzēum* and *Mendozæ* → *Mendōzæ*.

## 1. People, a people, and a food

| Copy | Word | Note | Who or what | Source |
|---|---|---|---|---|
| L14.1#1 | *Angerus* | *Vulgō Anjirō, posteā Paulus (L14.3).* | Anjirō or Yajirō, Paulo de Santa Fé, the first recorded Japanese Christian; no dates on the page | https://en.wikipedia.org/wiki/Anjir%C5%8D |
| L14.3#1 | *Berzeum* | *Sacerdōs Societātis Jēsū, 1515–1553.* | Gaspar Berse or Barzaeus, of Goes | CE berse-gaspar-barzeo |
| L14.11#1 | *Turriānum* | *Sacerdōs Societātis Jēsū, 1510–1570.* | Cosme de Torres, of Valencia | https://en.wikipedia.org/wiki/Cosme_de_Torres |
| L14.11#1 | *Fernandum* | *Frāter Societātis Jēsū, circā 1526–1567.* | Juan Fernández, of Córdoba, lay brother ("1526?") | https://en.wikipedia.org/wiki/Juan_Fern%C3%A1ndez_(missionary) |
| L14.13#1 | *Rēgem* | *Shimazu Takahisa, 1514–1571.* | the daimyo of Satsuma | https://en.wikipedia.org/wiki/Shimazu_Takahisa ; https://en.wikipedia.org/wiki/Francis_Xavier |
| L14.14#1 | *imperātōrī* | *Go-Nara, Japoniæ imperātor 1526–1557.* | the emperor at Kyoto | https://en.wikipedia.org/wiki/Emperor_Go-Nara ; https://en.wikipedia.org/wiki/Francis_Xavier |
| L14.16#1 | *rēgulō* | *Matsura Takanobu, 1529–1599.* | the lord of Hirado | https://en.wikipedia.org/wiki/Matsura_Takanobu |
| L14.16#1 | *Rēgem* | *Ōuchi Yoshitaka, 1507–1551.* | the lord of Yamaguchi | https://en.wikipedia.org/wiki/%C5%8Cuchi_Yoshitaka |
| L14.18#1 | *avelam* | *Orȳza sēmicocta, tosta et contūsa; Indīs aval.* | flattened rice | Dalgado, *avel*; https://en.wikipedia.org/wiki/Flattened_rice |
| L14.25#1 | *Mendozæ* | *Lūsītānus, posteā Indiæ prætor, obiit 1578.* | João de Mendonça Furtado, governor in 1564 | https://pt.wikipedia.org/wiki/Jo%C3%A3o_de_Mendon%C3%A7a_Furtado |
| L14.38#1 | *Rēgis* | *Turan Shah V, Armūziæ rēx 1544–1564.* | the king of Hormuz | https://en.wikipedia.org/wiki/Kingdom_of_Hormuz |
| L14.61#1 | *Zeidēnsī* | *Vulgō sayyid.* | the sayyids, descendants of Muhammad | https://en.wikipedia.org/wiki/Sayyid |
| L14.64#1 | *Cerdōnis* | *Hæreticus Syrus, circā 138.* | Cerdo the Gnostic | https://en.wikipedia.org/wiki/Cerdo_(Gnostic) |
| L14.74#1 | *Badagās* | *Gēns Indiæ (Tamulicē vadugar, id est septentriōnālēs).* | the Telugu-speaking soldiers of Vijayanagar | Dalgado, *badagás*; https://en.wikipedia.org/wiki/Vaduga |

- **_avelam_ (the note you asked for).** Dalgado has the word as *Avel, avela, ávila*: rice half cooked (*mal cozido*), roasted and pounded, from the Dravidian *aval*, "much used as food in our fleets"; W "Flattened rice" gives Tamil and Malayalam *aval*. So it is the Portuguese sailors' Indian word, not a Japanese one, and Maffei's *sēmitosta* and
  *vulgus appellat* agree. The OCR of the entry is poor (the definition reads "mal cozido o torrado e …"; *pilado* is supplied from the quotations in the same entry, "depois de mal cozido se enxuga ao lume" and then beaten in a mortar). Not to be confused with *avelã da Índia*, the areca nut, the next entry in Dalgado.
  No source for this very journey with the word in it was found. Shorter form, if you prefer: *Orȳza tosta et contūsa.*
- *Berzeum*: CE has him die on 18 October 1553; another page, seen only in a search summary, has 6 October. The year is the same.
- *Turriānum*: the page calls him a Jesuit; that he was a priest is *unverified*.
- *imperātōrī*: W "Francis Xavier" says he "failed to meet with Emperor Go-Nara". Maffei's *Rēgī vel imperātōrī* leaves it open whether the shogun is meant; the page does not name one.
- *Rēgem* (14.13): the page has the welcome of 29 September 1549 and the ban on conversions the next year, as 14.13 and 14.15. The names of these three lords carry no title in the note, since Maffei's own word (*Rēx*, *rēgulus*) stands beside it.
- *rēgulō*: the page has him welcome Xavier to Hirado in 1550. He was lord from 1541 or 1543 (the page gives both).
- *Mendozæ*: the page has João de Mendonça reach India in 1548 as captain-designate of Chaul; Maffei's captain sails in 1548 (14.25). The page does not mention Barzaeus or the ship, so the identification is mine, and the least certain of these notes.
- *Rēgis*: by the dates only. The first mention is 14.38; the story of his near conversion is 14.54–58, if you would rather have the note there (`L14.54#1 Rēx`).
- *Badagās*: Dalgado says the word is Tamil (the OCR of the form is broken, perhaps *vaḍagar*; W "Vaduga" has *Vadugar*, from the Tamil for "north"), Kannada *badaga*, meaning "inhabitant of the North", and was the old name of the people of Bisnaga, whose language is Telugu. They are not the Badagas of the Nilgiri hills (W "Badagas"), so *hodiē Badaga* would be wrong.

**In books 12–13.** Xaverius (12.11), Paulus Camers (12.11), Joannes Beira and **Antonius Criminalis** (12.86) are named in book 12, so nothing is proposed here. For Criminalis CE (criminali-antonio-ven) has: born at Sissa near Parma 7 February 1520, killed at Vedalai in May or June 1549. If book 12's list does not have him: `L12.86#1 Crīminālem  Sacerdōs Societātis Jēsū, 1520–1549.`

**Apply:** append to `data/decisions/maffei.notes.tsv`:
```
L14.1#1	Angerus	Vulgō Anjirō, posteā Paulus (L14.3).
L14.3#1	Berzeum	Sacerdōs Societātis Jēsū, 1515–1553.
L14.11#1	Turriānum	Sacerdōs Societātis Jēsū, 1510–1570.
L14.11#1	Fernandum	Frāter Societātis Jēsū, circā 1526–1567.
L14.13#1	Rēgem	Shimazu Takahisa, 1514–1571.
L14.14#1	imperātōrī	Go-Nara, Japoniæ imperātor 1526–1557.
L14.16#1	rēgulō	Matsura Takanobu, 1529–1599.
L14.16#1	Rēgem	Ōuchi Yoshitaka, 1507–1551.
L14.18#1	avelam	Orȳza sēmicocta, tosta et contūsa; Indīs aval.
L14.25#1	Mendozæ	Lūsītānus, posteā Indiæ prætor, obiit 1578.
L14.38#1	Rēgis	Turan Shah V, Armūziæ rēx 1544–1564.
L14.61#1	Zeidēnsī	Vulgō sayyid.
L14.64#1	Cerdōnis	Hæreticus Syrus, circā 138.
L14.74#1	Badagās	Gēns Indiæ (Tamulicē vadugar, id est septentriōnālēs).
```

**Decision:** (open)

## 2. The places

Index only; no footnotes (`works/maffei/HUMAN.md` decided 11). "Inferred" is my identification, not the source's; "uncertain" is a guess or nothing.

| Latin | First | Today | Status |
|---|---|---|---|
| *Cangoxima* | L14.1 | Kagoshima | stated |
| *Saxuma* | L14.1 | Satsuma Province | stated |
| *Firandum* | L14.15 | Hirado | stated |
| *Figēnse rēgnum* | L14.15 | Hizen Province | inferred |
| *Amangutium* | L14.16 | Yamaguchi | stated |
| *Zelandia* | L14.25 | Zeeland | stated |
| *Gousa* | L14.25 | Goes | stated |
| *Lovanium* | L14.25 | Leuven | stated |
| *Monajānum* | L14.38 | Manujan | stated |
| *Colōnia* | L14.49 | Cologne | inferred |

- **Named first in other books:** *Meacum*, *Bungus* (12.58), *Remanacor* (12.3), *Conimbriga* (12.9); *Mosambīcum*, *Guinēa*, *Armūzia*, *Mascatum*, *Malāca*, *Molūcæ*, *Somatra*, *Olisīpō*, *Bonæ Speī prōm.*, *Corī prōm.* (*Comorīnī*), the *Sīnæ*. *Dīvī Thōmæ colōnia* (14.3) is *Meliāpōr*.
- **For book 12's list.** Kyoto 35.0116, 135.7681 (https://en.wikipedia.org/wiki/Kyoto); Coimbra 40.2028, -8.4139 (https://en.wikipedia.org/wiki/Coimbra); Bungo Province, now most of Ōita Prefecture (https://en.wikipedia.org/wiki/Bungo_Province), no coordinates. *Remanacor*: CE puts Criminalis's death, which Maffei puts at Remanacor, at "Vêdâlai (Ramnâd, Madras)";
  W "Vedalai" puts that village in the Ramanathapuram district at 9.26, 79.11 "as written" (perhaps degrees and minutes). The *fānum nōbilissimum* on the same shore (14.74) is then probably the temple of Rameswaram (9.2881, 79.3173, https://en.wikipedia.org/wiki/Ramanathaswamy_Temple), which no page read says of this story.
- *Mattiacī* (14.25) get no row: see question 2. The four towns of 14.67 are unnamed: question 4.

**Apply:** append to `data/places.tsv`:
```
cangoxima	Cangoxima	Cangoximā Cangoximam Cangoximæ Cangoximānī	L14.1	Kagoshima	Japan	31.5969	130.5572	town	stated	https://en.wikipedia.org/wiki/Kagoshima ; https://en.wikipedia.org/wiki/Francis_Xavier	The second article has Xavier land there on 15 August 1549, as 14.11.
saxuma	Saxuma	Saxumam	L14.1	Satsuma Province	Japan			region	stated	https://en.wikipedia.org/wiki/Satsuma_Province ; https://en.wikipedia.org/wiki/Anjir%C5%8D	Now the western half of Kagoshima Prefecture. No coordinates on the page.
firandum	Firandum	Firandum Firandī Firandō	L14.15	Hirado	Japan	33.3681	129.5536	town	stated	https://en.wikipedia.org/wiki/Hirado,_Nagasaki ; https://en.wikipedia.org/wiki/Matsura_Takanobu	
figense	Figēnse rēgnum	Figēnsis	L14.15	Hizen Province	Japan			region	inferred	https://en.wikipedia.org/wiki/Hizen_Province	By the name, and because the province took in the present Nagasaki Prefecture, where Hirado is. No coordinates on the page.
amangutium	Amangutium	Amangutium Amangutiī Amangutiō Amangutiānōrum	L14.16	Yamaguchi	Japan	34.1781	131.4739	town	stated	https://en.wikipedia.org/wiki/Yamaguchi_(city) ; https://en.wikipedia.org/wiki/%C5%8Cuchi_Yoshitaka	
zelandia	Zelandia	Zelandiā	L14.25	Zeeland	Netherlands	51.5667	3.75	region	stated	https://en.wikipedia.org/wiki/Zeeland	Maffei: Zelandia seu Mattiacī.
gousa	Gousa	Gousā	L14.25	Goes	Netherlands	51.5	3.8833	town	stated	https://en.wikipedia.org/wiki/Goes ; https://encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/berse-gaspar-barzeo	Birthplace of Berzeus.
lovanium	Lovanium	Lovanium	L14.25	Leuven	Belgium	50.8833	4.7	town	stated	https://en.wikipedia.org/wiki/Leuven	
monajanum	Monajānum	Monajānum	L14.38	Manujan	Iran	27.4031	57.4917	town	stated	https://sheikhdrsultan.ae/Portal/Publication/2020/POSV9_En/114 ; https://en.wikipedia.org/wiki/Manujan	The first source has the same siege ("Monajão") and identifies the place in its note.
colonia	Colōnia	Colōniā	L14.49	Cologne	Germany	50.9364	6.9528	town	inferred	https://en.wikipedia.org/wiki/Cologne	Maffei: Germānus, in urbe Colōniā.
```
and add forms to three rows: `catifa`: `Catīfānō Catīfānum`; `mascatum`: `Mascatō`; `narsinga`: `Bisnagēnsī Narsingæ`, as far as they are not there.

**Decision:** (open)

## 3. Quantities of names no source marks

The rule is root `HUMAN.md` decided 18: (1) the source language's own length; (2) Latin tendencies; (3) modern stress on the Latin penult; else unmarked. The tool knows *Coranus* (Gaffiot *Cŏrānus*), *Lovanium* and *Meacum* (no marks on the stem), *Colōnia*, *Mattiacī*, *Cypriānus*, *Conimbriga*, and none of the rest.

| Name | Copies | Proposed | Step | Evidence | Confidence |
|---|---:|---|---|---|---|
| *Coranum* | 5 | *Corānum* | dictionary | the tool: Gaffiot *Cŏrānus* | high |
| *Paravanus* | 3 | *Paravānus* | 2 | *-ānus*; already *Paravān-* in 12.97 and 16.13 | high |
| *Berzeus* | 2 | *Berzēus* | 2 | the other Latin form is *Barzaeus* (https://www.biblicalcyclopedia.com/B/barzaeus-gaspar.html, title seen in a search); *æ* / *ē* | medium |
| *Mendoza* | 2 | *Mendōza* | 3 | Spanish *Mendoza*, by its spelling; as the approved *Dēza*. The *z* closes the syllable in any case | medium |
| *Viega* | 1 | *Viēga* | 3 | Portuguese *Viegas*, by its spelling | medium |
| *Rabinos* | 1 | *Rabīnōs* | 2 | *-īnus*; not a proper name, but no dictionary has it | medium |
| *Remanacor* | 2 | *Remanacōr-* | 2 | as the approved *Cananōr-*, *Cranganōr-*, *Tanōr-*; also 12.3, so book 12's list decides | medium |

**A slip.** 14.2 has *Corī* (*ad Corī prōmunturium*) where books 1, 3, 4, 5, 9, 10, 12 and 16 have *Cōrī*.

**Left unmarked.** Short in the source: *Cangoxima* (W [kaɡoɕima]), *Saxuma* (W [satsɯma]), *Amangutium*, *Figen-*, *Meacum* (W *Kyōto* does not give the old name), *Angerus* (the long *ō* of *Anjirō* is lost in the ending), *Bisnagēnsis*, *Badagæ* (Dalgado's Tamil and Kannada forms show no long vowel, as far as the OCR can be read).
*avelam*, a cited native word (Dalgado: accent on the first syllable, *ável*). Penult closed, a diphthong, or before a vowel: *Firandum*, *Bungus*, *Gousa*, *Zelandia*, *Beira*, *Riberius*, *Nonnius*, *Gomesius*, *Penna*, *Zeidēnsis*, *Caciziī*, *Bonziī*. *Monajānum* is already approved, and W "Manujan" (*Manūjān*) confirms its *ā*.

**Apply:** append to `data/rules/macrons.tsv`:
```
coran	corān	approved	Gaffiot Corānus, accepted for book 14 (L14-names-notes.md)
parauan	paravān	approved	names rule, accepted for book 14 (L14-names-notes.md)
berze	berzē	approved	names rule, accepted for book 14 (L14-names-notes.md)
mendoz	mendōz	approved	names rule, accepted for book 14 (L14-names-notes.md)
uieg	viēg	approved	names rule, accepted for book 14 (L14-names-notes.md)
rabin	rabīn	approved	names rule, accepted for book 14 (L14-names-notes.md)
remanacor	remanacōr	approved	names rule, accepted for book 14 (L14-names-notes.md)
```
and set these rows of `data/decisions/maffei.forms.tsv`, which hold the unmarked stems: `L14.2#1 cori Cōrī`; `L14.25#1 berzei Berzēī`; `L14.57#1 corano Corānō`; `L14.72#1 rabinos Rabīnōs`. Checked by script: in the texts of books 1–16 these stems begin no other word.

**Decision:** (open)

## 4. No note

- *Noted earlier:* Thomas king of Persia (11.65); the bishop of Goa (14.2–30: Albuquercius, 11.56). The *prætor* of 14.30 is Garcia de Sá (*Sala*, 7.42), governor from June 1548 to his death on 13 June 1549 (https://en.wikipedia.org/wiki/Garcia_de_S%C3%A1).
- *Maffei says enough, and no page with dates was found:* Riberius, Nonnius, Viega, Cyprianus, Gomesius, Penna, Lucas Sala and Elisabetha, Joannes of Cologne, Paulus the yogi, Joannes Fernandus Correa. Pantaleon Sala is Pantaleão de Sá, a kinsman of the governor Garcia de Sá (Oman 114, which has the 400 Portuguese and 5,000 Moors of 14.38).
- *Unnamed by Maffei:* the leader of the fleet against Catifa (14.51), António or Antão de Noronha, July 1551 (https://en.wikipedia.org/wiki/Siege_of_Qatif_(1551)).
- *Explained in the text or earlier:* *Coranum* as the mosque (14.53), *Caciziī* (14.55), *Jōguēs* (14.69), *Bonziī* (12.72), *Paravæ* (12.3).

**Decision:** (open)

## 5. Questions

1. **The three lords and the emperor.** Maffei calls the daimyos *Rēgēs* and gives no names. Recommended: the four notes, since the reader cannot find them otherwise. If you want fewer, drop *rēgulō*.
2. **_Zelandiā seu Mattiacīs_ (14.25).** W "Mattiaci" puts the ancient people around Wiesbaden, on the right bank of the Rhine, and does not mention Zeeland. That humanists used the name for the Zeelanders is my recollection, *unverified*. Recommended: no note; if one, `Rēctē gēns Germāniæ ad Rhēnum.`
3. **Mendoza** (14.25, 28). See item 1: is the captain of the ship the later governor? Recommended: take the note only if the date and the name satisfy you; otherwise leave it out.
4. **The four towns of Arabia Felix, *Ammōnītæ* (14.67).** Not identified; Maffei himself has only *quīdam opīnantur*. Open; no row.
5. **The place and day of Criminalis's death (14.73–78).** Maffei gives neither date nor village beyond Remanacor. CE: Vedalai, May or June 1549, "probably" by a Muslim, where Maffei has the Badagas. Another paper seen only in a search summary puts it at Punnaikayal. Recommended: the dates in book 12's note, no more.
6. **The losses at Monajanum (14.38).** Maffei: about 50 dead of the sickness and about 100 wounded. Oman 115 (a letter written in the first person, evidently by Berzeus): some 45 dead in the siege, about 100 wounded, and about 100 of the sick dead at Hormuz. Recommended: nothing.
7. **The fleet of 14.51.** Maffei: about 2,000 men; W "Siege of Qatif (1551)": 1,200 and 3,000 auxiliaries of Hormuz. Recommended: nothing.
8. **One name in two forms.** *Camertī*, *Camertem* here, *Camerte* and *Camers* in book 12, all regular from *Camers*; *Narsingānum seu Bisnagēnse rēgnum*, Maffei's own alternatives. Recommended: keep.
9. **Agreements checked:** Xavier's sailing in April 1549, the landing on 15 August, the welcome and then the ban at Kagoshima, the failure to see the emperor, the siege with 400 Portuguese and 5,000 Persians, the capture of Catifa: the pages read have the same, or nearly.

**Decision:** (open)
