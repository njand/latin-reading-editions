# Books 12–16: names, notes and places, one set for all five books (proposals)

*Prepared 2026-12-24. Nothing here is applied.* The research, with its sources and evidence, is in the five pages `L12-names-notes.md` … `L16-names-notes.md` (book 16's as saved at 21:14, its notes reach 16.102). This page puts them together, settles what touches more than one book, and is **the one to decide on**.
**In numbers:** 93 notes, 35 stems and 42 single forms (together 97 words marked), 2 words brought to one form, 84 new places and 33 forms added to 18 places that have a row.
A script checked that every note's word stands in the draft, in that section and at that copy; that every new place's id is new and its row has 12 columns; and that its forms stand in the text as section 2 marks it (except the two of `cialis`, which wait for the separate correction to *Ciālēns-*). The set was **not** run through the pipeline.
The identifications rest mostly on English and Portuguese Wikipedia, often only the openings of articles, read 2026-12-24; no chronicle was read.

**Order.** Apply section 1 first. Section 2 then changes 7 of its words, which must change in `maffei.notes.tsv` too: `L13.3#1` *Pataniō* → *Patāniō*; `L14.3#1` *Berzeum* → *Berzēum*; `L14.25#1` *Mendozæ* → *Mendōzæ*; `L16.1#1` *Maduniō* → *Māduniō*; `L16.43#1` *Anchieta* → *Anchiēta*; `L16.46#1` *Tupinaquinīs* → *Tupinaquīnīs*; `L16.53#1` *Oviedus* → *Oviēdus*.

## 1. The notes (98)

23 in book 12, 7 in book 13, 15 in book 14, 17 in book 15, 36 in book 16. One note per person, at the first mention in the work, by the formulas of `L1-notes.md`; corrections of Maffei begin *Rēctē*. Changed from the five pages:
- **Left out:** *Arabicīs* (13.72, the cannon in the Lisbon museum): the article ties that gun to the siege of 1538, Maffei's to 1546. Book 16's page itself withdrew *Caprālis* (16.36): see section 5.
- **The notes you asked for:** *intergerīnōs* (13.58), *avelam* (14.18), *in prīmīs* (16.16, at the word *prīmīs*), *nūpserant* (16.74). The last two quote the other printings as they print, without macrons, like the note at 5.49. Venice 1589 and Antwerp 1605 were seen only in OCR for these.
- **Wording:** *Sacerdōs Societātis Jēsū* in one form (12.11 had *ē Societāte*); *Ōtomo Sōrin* with its long vowels, like *Ōuchi*; *nōminātur* in both notes that tell namesakes apart; 12.18 now says what the count was; 15.64 gives the dates in the usual words.
- **Second men of one name** have their own notes: Mascarenia (12.11; another in 9.1), Idalcan (12.51; 4.46), Nizamalucus (16.39; 4.5), Alphonsus Noronia (15.43; 3.26), and the two *Barrētī* (16.39 the governor, 16.53 the patriarch).

The least certain, if you want to look at a few:
1. *Mendozæ* (14.25): the ship's captain taken as the later governor, by the name and the year 1548 only.
2. *Pataniō* (13.3): the king taken as Islam Shah, by the name and the date; the note says *fortasse*. A shorter note would be *Rēx gentis Pathan.*
3. *Fernandō* (12.2): by the name and the office.
4. *Māldīvānus* (15.15): the source has him die in 1583 and live at Goa; Maffei has him alive, at Cochin.
5. *Jenxuanā* (16.98) as Zen: by the name and the doctrine.
6. *Rēgis* (14.38): the king of Hormuz, by the dates only.
7. *tyrannus* (12.35): Cankili; the source contradicts itself on the end of his reign.
8. *sorōris* (16.1): Maffei's "sister's sons" were the king's own sons, by the articles on Kotte.
9. *diēbus* (16.86): Maffei's "few days" were two years, March 1557 to March 1559.
10. *Præfectus* (15.64): the man is sure enough, but Maffei leaves him unnamed, perhaps on purpose, as Vasco da Gama's son.

If there are too many, the least needed are *Grāna* and *Laurentius* (16.43), *Eutychētis* (16.51), and *Leōnī* and *IV* (16.64).

**Checked again** 2026-12-24 by two readers who had not drafted them: every note but six stood as written. Reworded: 12.11, 12.51 *Idalcānem*, 13.3, 14.38, 14.64, 16.1 *Parēa*. *Mendozæ* (14.25) is no longer uncertain: two histories of the Jesuits name John de Mendoza as captain of that ship. **New since the first list:** *Mealēs* (12.51), *Mascareniās* (13.5), *Laureriī* (15.52), *Caprālis* (16.36), *īnsulam* (16.81), *frātribus* (16.96), which answer 1, 5, 7 and 8 of section 5. Their sources: manuspillai.com/2019/12/23 (Mealēs); search extracts of S. Mendiratta's article in JSAH 2023 (Laurerius); pt.wikipedia, Fernão Álvares Cabral; an article on the wreck of the Conceição at revistas.ufpr.br (Peros Banhos, likely). The note at 16.96 rests on general knowledge.

**Added after the second search** (you asked for it, 2026-12-24): *Supānōs* (12.37), *Sianī* (12.39), *Dodrā* (12.86), *Mattiacīs* (14.25), *Ciamajō* (16.89). Sources in sections 4 and 5.

**Apply:** append to `data/decisions/maffei.notes.tsv`:
```
L12.2#1	Michaēl	Lūsītānus sacerdōs, obiit 1546 vel 1547.
L12.2#1	Fernandō	Lūsītānus, nātus 1510, obiit post 1568.
L12.3#1	Paravæ	Gēns Indiæ (hodiē Paravar).
L12.10#1	Ignātius	Societātis Jēsū conditor, 1491–1556.
L12.10#1	Paulus	Pontifex Maximus 1534–1549.
L12.11#1	Mascareniæ	Lūsītānus, posteā Indiæ prōrēx, circā 1484–1555: alius ab eō, quī L9.1 nōminātur.
L12.11#1	Simōnem	Lūsītānus sacerdōs, 1510–1579.
L12.11#1	Xaverium	Sacerdōs Societātis Jēsū, 1506–1552.
L12.18#1	Castaneriānus	Lūsītānus comes, António de Ataíde, 1500–1563.
L12.33#1	Catharīnam	Lūsītāniæ rēgīna, 1507–1578.
L12.34#1	Macoæ	Gēns Indiæ (hodiē Mukkuvar).
L12.35#1	tyrannus	Cankili, Jaffna rēx ab annō 1519, obiit 1565.
L12.37#1	Supānōs	Gēns Macazaris (Suppa).
L12.39#1	Sianī	Rēgnum Macazaris (Siang).
L12.51#1	Idalcānem	Ibrahim Adil Shah, Bijapur rēx 1534–1558: alius ab eō, quī L4.46 nōminātur.
L12.51#1	Mealēs	Vulgō Miyan Ali, Idalcānis patruus, obiit 1567.
L12.67#1	Nubunanga	Vulgō Oda Nobunaga, 1534–1582.
L12.78#1	Amidam	Vulgō Amitabha, inter Buddhās numerātus.
L12.78#1	Xacam	Id est Buddha.
L12.85#1	Faxiba	Vulgō Toyotomi Hideyoshi, 1537–1598.
L12.86#1	Castriō	Lūsītānus, Indiæ prætor, 1500–1548.
L12.86#1	Crīminālem	Italus sacerdōs, 1520–1549.
L12.86#1	Dodrā	Hodiē Ayutthaya.
L13.3#1	Pataniō	Fortasse Islam Shah Suri, gentis Pathan rēx 1545–1554.
L13.5#1	Mascareniās	Lūsītānus, Diēnsis arcis præfectus: alius ab eīs, quī L9.1 et L12.11 nōminantur.
L13.8#1	Sepulvedæ	Lūsītānus nauarchus, obiit 1553.
L13.58#1	intergerīnōs	Id est intergerīvōs: parietēs inter ædēs commūnēs.
L13.85#1	Nonniō	Lūsītānus mathēmaticus, 1502–1578.
L13.85#1	Lūdovīcī	Emmanuēlis rēgis fīlius, 1506–1555.
L13.85#1	Cæsaris	Carolī V (L1.43), annō 1535.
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
L14.25#1	Mattiacīs	Tac. Germ. 29; id nōmen Zelandīs tribuit Lævīnus Lemnius.
L14.38#1	Rēgis	Turan Shah V, Armūziæ rēx circā 1544–1564.
L14.61#1	Zeidēnsī	Vulgō sayyid.
L14.64#1	Cerdōnis	Hæreticus Syrus, flōruit circā 138.
L14.74#1	Badagās	Gēns Indiæ (Tamulicē vadugar, id est septentriōnālēs).
L15.14#1	III	Pontifex Maximus 1550–1555.
L15.14#1	Britanniā	Annō 1554, sub Mariā rēgīnā (1553–1558).
L15.15#1	Māldīvānus	Hasan IX, Māldīvārum rēx 1551–1552, obiit 1583.
L15.18#1	Navarrus	Sacerdōs, nātus circā 1522, obiit 1557.
L15.18#1	Nonnius	Lūsītānus sacerdōs, 1509–1554.
L15.18#1	Nobrega	Lūsītānus sacerdōs, 1517–1570.
L15.18#1	Sōsam	Lūsītānus, 1503–1579.
L15.18#1	Aprīlī	Rēctē exeunte Mārtiō.
L15.40#1	Jācōbus	Congī rēx 1545–1561.
L15.43#1	Noroniæ	Lūsītānus, Indiæ prætor, circā 1498–1573: alius ab eō, quī L3.26 nōminātur.
L15.52#1	Laureriī	Vulgō António do Porto: alius ab eō, quī L3.26 nōminātur.
L15.53#1	Rēx	Ōtomo Sōrin, 1530–1587.
L15.53#1	XIII	Pontifex Maximus 1572–1585.
L15.54#1	Bernardum	Obiit annō 1557.
L15.61#1	Nonnium	Lūsītānus sacerdōs, circā 1520–1571.
L15.64#1	Præfectus	Álvaro de Ataíde da Gama, Vascī fīlius, nātus 1517, obiit circā 1555.
L15.73#1	IV	Aliī III.
L16.1#1	Columbānō	Vijayabahu VI, Kotte rēx, obiit 1521.
L16.1#1	sorōris	Rēctē ipsīus fīliī.
L16.1#1	Parēa	Vulgō Bhuvanaikabahu VII, Kotte rēx 1521–1550 vel 1551.
L16.1#1	Maduniō	Vulgō Mayadunne, Sitawaka rēx 1521–1581.
L16.2#1	nepōtem	Vulgō Dharmapala, Kotte rēx 1551–1597.
L16.5#1	Peribecum	Vulgō Piri Reis, obiit 1553.
L16.13#1	Hēnrīciō	Lūsītānus sacerdōs, 1520–1600.
L16.16#1	prīmīs	Edd. 1589, 1605: præsertim (prō in prīmīs).
L16.22#1	Marchesius	Lūsītānus mercātor; sinum, hodiē Maputo Bay, annō 1544 explōrāvit.
L16.36#1	Caprālis	Petrī Alvarī (L2.2) fīlius.
L16.39#1	Barrētus	Lūsītānus, Indiæ prætor, 1520–1573.
L16.39#1	Nizāmalucum	Hussain Nizam Shah, Ahmadnagar rēx 1554–1565.
L16.43#1	Acosta	Lūsītānus, Brasīliæ prætor, 1504–1579.
L16.43#1	Grāna	Lūsītānus sacerdōs, 1523–1609.
L16.43#1	Laurentius	Lūsītānus sacerdōs, 1525–1605.
L16.43#1	Anchieta	In Canāriīs nātus patre Cantabrō, 1534–1597.
L16.46#1	Carigiī	Gēns Brasīliæ (hodiē Carijó).
L16.46#1	Tupinaquinīs	Gēns Brasīliæ (hodiē Tupiniquim).
L16.51#1	Dioscorī	Alexandrīæ patriarcha 444–451, obiit 454.
L16.51#1	Eutychētis	Presbyter Cōnstantīnopolītānus, circā 375–454.
L16.52#1	IV	Pontifex Maximus 1555–1559.
L16.53#1	Barrētus	Lūsītānus sacerdōs, 1519–1562.
L16.53#1	Carnerius	Lūsītānus sacerdōs, 1516–1583.
L16.53#1	Oviedus	Hispānus sacerdōs, posteā patriarcha, 1518–1577.
L16.64#1	Leōnī	Leō Magnus, Pontifex Maximus 440–461.
L16.64#1	IV	Pontifex Maximus 1431–1447.
L16.74#1	nūpserant	Edd. 1589, 1605: matrimonio sese illigauerant.
L16.81#1	īnsulam	Peros Banhos, ut vidētur: nāvis Conceição, annō 1555.
L16.86#1	diēbus	Rēctē duōbus ferē annīs: 1557–1559.
L16.86#1	Adamās	Vulgō Menas, Abassīnōrum rēx 1559–1563.
L16.89#1	Ciamajō	Lacus fictīcius, ā Barriō prīmum memorātus.
L16.91#1	vōx	Id est nirvana.
L16.95#1	Silveria	Lūsītānus sacerdōs, nātus 1521 vel 1526, obiit 1561.
L16.96#1	frātribus	Jūdæī baptizātī, quī patriam fidem clam retinēre crēdēbantur.
L16.98#1	Jenxuanā	Id est Zen.
L16.102#1	Baciānum	Hairun, Bacan rēx 1557–1577: Jōannēs in baptismō dictus.
```

**Decision:** accept (Nathan, "Accept names page", 2026-12-24). Applied.

## 2. Quantities of names (names rule, root `HUMAN.md` decided 18)

35 stems and 42 single forms. Settled here:
- **Stems are spelled as the program compares them** (u for v, i for j): `uisapor` and `loiol`, where book 12's page had *visapor* and *lojol*, which would have matched nothing. No stem begins any other word of books 1–16. *Mesquit-* also marks *Mesquītam* in 9.44.
- **Single forms, not stems,** for *Manār-*, *Dīvāre*, *Mōtam*, *Patān-*, *Cōtt-*, *Solōr-*: a stem would catch *mānāre*, *dīvāricātīs*, *Patanīs* and *Patane*, or is a common word.
- **_Rhōterīgius_** has one stem for books 12, 15 and 16.
- **_Tolum_ and _Tolānus_** are one place. *Tolānus* has its suffix marked; *Tolō* (15.44) stays unmarked, since book 15's *Tōlō* rested on an unverified rule of stress.
- **_Ribērus_** (15.41, 42) is marked, *Riberius* (14.2) is not: its penult is the *i*, as in *Pereria*, *Ferreria*, *Silveria*, which are unmarked throughout.
- **_Pāne_** (12.43) was marked as "bread"; it is Pahang (5.5), so *Pane*.
- *Aspilcōtam* (12.11) and *Azpilcuēta* (15.18, 15.26, 16.45) are one family, printed two ways; both kept.
- **Not proposed again,** because they are corrected separately: *Comorīnī*, *Ciālēns-*, *Thōmæ*, *Cōrī*, *Paravān-*, *Eleonōr-*, *Persōna* (13.82), *Agnēte*, *Sīnēns-*, *Jācōbīt-*, *Baciānum* (16.102), *Colānum* (16.17), *Molūcārum*.

The least certain: *Mādunius* and *Cōtta* (from the Sinhala, read by us), *Berzēus*, *Gāgum*, *Illēōs*, *Remanacōr-*.

**Apply:** append to `data/rules/macrons.tsv`:
```
loiol	lojōl	approved	names rule, accepted for books 12–16 (L12-L16-names-notes.md)
aspilcot	aspilcōt	approved	names rule, accepted for books 12–16 (L12-L16-names-notes.md)
rhoterig	rhōterīg	approved	names rule, accepted for books 12–16 (L12-L16-names-notes.md)
cioran	ciorān	approved	names rule, accepted for books 12–16 (L12-L16-names-notes.md)
trauancor	travancōr	approved	names rule, accepted for books 12–16 (L12-L16-names-notes.md)
supan	supān	approved	names rule, accepted for books 12–16 (L12-L16-names-notes.md)
bilgan	bilgān	approved	names rule, accepted for books 12–16 (L12-L16-names-notes.md)
uisapor	visapōr	approved	names rule, accepted for books 12–16 (L12-L16-names-notes.md)
calapor	calapōr	approved	names rule, accepted for books 12–16 (L12-L16-names-notes.md)
amacan	amacān	approved	names rule, accepted for books 12–16 (L12-L16-names-notes.md)
zeimot	zeimōt	approved	names rule, accepted for books 12–16 (L12-L16-names-notes.md)
pexot	pexōt	approved	names rule, accepted for books 12–16 (L12-L16-names-notes.md)
lancilot	lancilōt	approved	names rule, accepted for books 12–16 (L12-L16-names-notes.md)
almerin	almerīn	approved	names rule, accepted for books 12–16 (L12-L16-names-notes.md)
tolan	tolān	approved	names rule, accepted for books 12–16 (L12-L16-names-notes.md)
coran	corān	approved	names rule, accepted for books 12–16 (L12-L16-names-notes.md)
berze	berzē	approved	names rule, accepted for books 12–16 (L12-L16-names-notes.md)
mendoz	mendōz	approved	names rule, accepted for books 12–16 (L12-L16-names-notes.md)
uieg	viēg	approved	names rule, accepted for books 12–16 (L12-L16-names-notes.md)
rabin	rabīn	approved	names rule, accepted for books 12–16 (L12-L16-names-notes.md)
remanacor	remanacōr	approved	names rule, accepted for books 12–16 (L12-L16-names-notes.md)
pernambuc	pernambūc	approved	names rule, accepted for books 12–16 (L12-L16-names-notes.md)
illeo	illēō	approved	names rule, accepted for books 12–16 (L12-L16-names-notes.md)
azpilcuet	azpilcuēt	approved	names rule, accepted for books 12–16 (L12-L16-names-notes.md)
gagum	gāgum	approved	names rule, accepted for books 12–16 (L12-L16-names-notes.md)
madun	mādun	approved	names rule, accepted for books 12–16 (L12-L16-names-notes.md)
ceitauac	ceitāvac	approved	names rule, accepted for books 12–16 (L12-L16-names-notes.md)
mogastan	mogastān	approved	names rule, accepted for books 12–16 (L12-L16-names-notes.md)
cindiscan	cindiscān	approved	names rule, accepted for books 12–16 (L12-L16-names-notes.md)
offiran	offīrān	approved	names rule, accepted for books 12–16 (L12-L16-names-notes.md)
tupinaquin	tupinaquīn	approved	names rule, accepted for books 12–16 (L12-L16-names-notes.md)
anchiet	anchiēt	approved	names rule, accepted for books 12–16 (L12-L16-names-notes.md)
ouied	oviēd	approved	names rule, accepted for books 12–16 (L12-L16-names-notes.md)
mesquit	mesquīt	approved	names rule, accepted for books 12–16 (L12-L16-names-notes.md)
riberu	ribēru	approved	names rule, accepted for books 12–16 (L12-L16-names-notes.md)
```
In `data/decisions/maffei.forms.tsv`, set or append. 36 of the rows are there already with the unmarked form, and would otherwise overrule the stems; 6 are new:
```
L12.2#1	diuare	Dīvāre	names rule (L12-L16-names-notes.md)
L12.2#1	rhoterigio	Rhōterīgiō	names rule (L12-L16-names-notes.md)
L12.2#1	ciorano	Ciorānō	names rule (L12-L16-names-notes.md)
L12.3#1	manarem	Manārem	names rule (L12-L16-names-notes.md)
L12.35#1	manare	Manāre	names rule (L12-L16-names-notes.md)
L12.35#1	manarenses	Manārēnsēs	names rule (L12-L16-names-notes.md)
L12.37#1	supanos	Supānōs	names rule (L12-L16-names-notes.md)
L12.43#1	pane	Pane	names rule (L12-L16-names-notes.md)
L12.52#1	bilgano	Bilgānō	names rule (L12-L16-names-notes.md)
L12.54#1	faria	Farīa	names rule (L12-L16-names-notes.md)
L12.59#1	amacano	Amacānō	names rule (L12-L16-names-notes.md)
L12.86#1	motam	Mōtam	names rule (L12-L16-names-notes.md)
L12.95#1	ciorano	Ciorānō	names rule (L12-L16-names-notes.md)
L12.96#1	almerini	Almerīnī	names rule (L12-L16-names-notes.md)
L13.3#1	patanio	Patāniō	names rule (L12-L16-names-notes.md)
L13.8#1	patanium	Patānium	names rule (L12-L16-names-notes.md)
L13.9#1	patanius	Patānius	names rule (L12-L16-names-notes.md)
L13.79#1	marganum	Margānum	names rule (L12-L16-names-notes.md)
L14.25#1	berzei	Berzēī	names rule (L12-L16-names-notes.md)
L14.57#1	corano	Corānō	names rule (L12-L16-names-notes.md)
L14.72#1	rabinos	Rabīnōs	names rule (L12-L16-names-notes.md)
L15.19#1	illeos	Illēōs	names rule (L12-L16-names-notes.md)
L16.1#1	cottam	Cōttam	names rule (L12-L16-names-notes.md)
L16.1#1	madunio	Māduniō	names rule (L12-L16-names-notes.md)
L16.2#1	cottanos	Cōttānōs	names rule (L12-L16-names-notes.md)
L16.2#1	madunius	Mādunius	names rule (L12-L16-names-notes.md)
L16.2#1	madunio	Māduniō	names rule (L12-L16-names-notes.md)
L16.2#2	madunius	Mādunius	names rule (L12-L16-names-notes.md)
L16.2#2	madunio	Māduniō	names rule (L12-L16-names-notes.md)
L16.3#1	madunio	Māduniō	names rule (L12-L16-names-notes.md)
L16.4#1	madunius	Mādunius	names rule (L12-L16-names-notes.md)
L16.4#1	madunii	Māduniī	names rule (L12-L16-names-notes.md)
L16.46#1	tupinaquinis	Tupinaquīnīs	names rule (L12-L16-names-notes.md)
L16.47#1	tupinaquinos	Tupinaquīnōs	names rule (L12-L16-names-notes.md)
L16.52#1	loiola	Lojōlā	names rule (L12-L16-names-notes.md)
L16.78#1	rhoterigio	Rhōterīgiō	names rule (L12-L16-names-notes.md)
L16.78#1	rhoterigii	Rhōterīgiī	names rule (L12-L16-names-notes.md)
L16.80#1	rhoterigio	Rhōterīgiō	names rule (L12-L16-names-notes.md)
L16.82#1	paschalius	Paschālius	names rule (L12-L16-names-notes.md)
L16.89#1	offiranas	Offīrānās	names rule (L12-L16-names-notes.md)
L16.102#1	soloris	Solōris	names rule (L12-L16-names-notes.md)
L16.102#1	solorani	Solōrānī	names rule (L12-L16-names-notes.md)
```

**Decision:** accept (Nathan, "Accept names page", 2026-12-24). Applied.

## 3. One place, one form (`works/maffei/HUMAN.md` decided 7)

*Reinelum* → *Rainelum* (13.7; Rander, 10.1, and *Rainelānī* 10.3); *Manomotāpam* → *Monomotāpam* (16.95; settled 3.11, 3.13).

Kept, because Maffei uses both or they are different words: *Lūtētia* and *Parīsiī*; *Japonia*, *Japō* and *Japoniī*; *Rhōterīgius* (Rodrigues) and *Rhōterīcus* (Rodrigo).

**Apply:** in `data/decisions/maffei.forms.tsv`, append (and change *Reinelum* in row L13.7 and *Manomotapam* in row L16.95 of `maffei.layout.tsv`):
```
L13.7#1	reinelum	Rainelum	one place, one form (L12-L16-names-notes.md)
L16.95#1	manomotapam	Monomotāpam	one place, one form (L12-L16-names-notes.md)
```

**Decision:** accept (Nathan, "Accept names page", 2026-12-24). Applied.

## 4. Places (90 rows)

66 stated by a source, 21 inferred, 3 uncertain. Index and maps only; no footnotes. Forms are as section 2 marks them.
- **Merged:** Bungo (books 12 and 15) is one row, `bungum`; *Tolānus* (12.98) and *Tolō* (15.44) are one row, `tolum`.
- **Left out,** as in books 4–11, because no source says where it was: *Calvārius mōns* (15.22), a hill the brothers named themselves in Brazil. The six others once left out are now in, after a second search. Also the Mandapeshwar caves (15.52), which Maffei does not name, so the index would have no word for them. Their rows stay in the five pages.
- *Frātris flūmen* (15.17) is now "uncertain": it rests on the name alone.
- *Patane* in 12.43 is Patani in Siam (7.27); *Patanem* in 13.78 is the town in Gujarat (11.11).

**Apply:** append to `data/places.tsv`:
```
conimbriga	Conimbriga	Conimbricēnsem Conimbrigam Conimbrigā Conimbrigæ Conimbrigēnsī Conimbrigēnse	L1.55	Coimbra	Portugal	40.2028	-8.4139	town	stated	https://en.wikipedia.org/wiki/Coimbra	First named in book 1 by its adjective (Conimbricēnsem, 1.55), without a row.
tunes	Tūnēs	Tūnētānum Tūnētānam	L1.74	Tunis	Tunisia	36.8064	10.1817	town	stated	https://en.wikipedia.org/wiki/Tunis ; https://en.wikipedia.org/wiki/Conquest_of_Tunis_(1535)	Named only in the adjective.
tridentum	Tridentum	Tridentīna Tridentīnī	L10.63	Trento	Italy	46.0667	11.1167	town	stated	https://en.wikipedia.org/wiki/Trento	First named in book 10 (Tridentīna Synodus, 10.63), without a row.
divare	Dīvāre īnsula	Dīvāre	L12.2	Divar	India	15.5254	73.9	isles	stated	https://en.wikipedia.org/wiki/Divar	
cioranum	Ciorānum īnsula	Ciorānō	L12.2	Chorão	India	15.5474	73.8794	isles	stated	https://en.wikipedia.org/wiki/Chor%C3%A3o_(island)	
remanacor	Remanacor	Remanacōris Remanacōrem	L12.3	Ramanathapuram (the shoals of Adam's Bridge)	India	9.3639	78.8395	town	inferred	https://en.wikipedia.org/wiki/Ramanathapuram ; https://en.wikipedia.org/wiki/Adam%27s_Bridge	By the name and the company of Mannar. Maffei's vada are the shoals between Rameswaram and Mannar; the coordinates are the town's.
manar	Manār īnsula	Manārem Manāre Manārēnsēs	L12.3	Mannar Island	Sri Lanka	9.05	79.8333	isles	stated	https://en.wikipedia.org/wiki/Mannar_Island ; https://en.wikipedia.org/wiki/Mannar_martyrs	
complutum	Complūtum	Complūtum	L12.9	Alcalá de Henares	Spain	40.4667	-3.3667	town	stated	https://en.wikipedia.org/wiki/Alcal%C3%A1_de_Henares	The university.
salmantica	Salmantica	Salmanticam	L12.9	Salamanca	Spain	40.965	-5.6642	town	stated	https://en.wikipedia.org/wiki/Salamanca	
lutetia	Lūtētia seu Parīsiī	Parīsiīs Parīsiēnsī Lūtētiæ	L12.9	Paris	France	48.8567	2.3522	town	stated	https://en.wikipedia.org/wiki/Paris	
monda	Monda fl.	Mondæ	L12.9	Mondego	Portugal	40.2132	-8.3448	river	stated	https://en.wikipedia.org/wiki/Mondego_River	The coordinates are the article's; the river runs through Coimbra.
camers	Camerīnum	Camerte Camers	L12.11	Camerino	Italy	43.1403	13.0689	town	inferred	https://en.wikipedia.org/wiki/Camerino	Named only in the byname of Paulus. That Camers is a man of Camerinum is general knowledge.
alpes	Alpēs	Alpibus	L12.16	Alps	Europe	46.58	8.62	mountains	stated	https://en.wikipedia.org/wiki/Alps	
pompelo	Pompelō	Pompelonis	L12.16	Pamplona	Spain	42.8167	-1.65	town	stated	https://en.wikipedia.org/wiki/Pamplona	
travancor	Travancor	Travancōris	L12.34	Travancore	India	8.4333	76.9167	region	stated	https://en.wikipedia.org/wiki/Travancore	
jafanapatanum	Jafanapatanum	Jafanapatanī	L12.35	Jaffna	Sri Lanka	9.6647	80.0167	region	stated	https://en.wikipedia.org/wiki/Jaffna_kingdom ; https://en.wikipedia.org/wiki/Jaffna	The kingdom; the coordinates are the city's.
tremelanum	Tremelānum dēlūbrum	Tremelānī	L12.49	Tirumala (the Venkateswara temple)	India	13.6833	79.3472	town	inferred	https://en.wikipedia.org/wiki/Venkateswara_Temple,_Tirumala	Named Tremelle in https://jainqq.org/explore/032533/245 , without an identification; Tirumala is the reading of https://dharmadispatch.in/5092d4b8-502b-4f09-946d-7e998e9cc80d .
vaccarum	Vaccārum īnsula	vaccīs	L12.49	Neduntheevu (Delft)	Sri Lanka	9.5167	79.6833	isles	stated	https://en.wikipedia.org/wiki/Neduntheevu ; https://veduta.aoficina.pt/17/garcia-de-orta-um-medico-portugues-do-renascimento/	Garcia de Orta says he was on the Ilha das Vacas with Sousa in 1543; the second source identifies it as Delft. https://jainqq.org/explore/032533/245 agrees: the fleet doubled Cape Comorin and passed Vedalai before it reached "Vaqas".
bilganum	Bilgānum	Bilgānō Bilgānum	L12.52	Belgaum (Belagavi)	India	15.85	74.5	town	stated	https://en.wikipedia.org/wiki/Belgaum ; https://en.wikipedia.org/wiki/Asad_Khan_(Bijapuri_noble)	Asad Khan's seat.
visapor	Visapor	Visapōre	L12.55	Bijapur (Vijayapura)	India	16.83	75.71	town	stated	https://en.wikipedia.org/wiki/Bijapur	
meacum	Meacum	Meacum Meacō	L12.58	Kyoto; and Honshu, which Maffei names from it	Japan	35.0116	135.7681	town	stated	https://en.wikipedia.org/wiki/Kyoto ; https://en.wikipedia.org/wiki/Honshu	The tool's Wiktionary gloss: "the medieval name of Kyoto".
ximum	Ximum īnsula	Ximum	L12.58	Kyushu	Japan	33	131	isles	inferred	https://en.wikipedia.org/wiki/Kyushu	By the nine kingdoms ("nine provinces") and the cities of Bungo.
xicocum	Xicocum īnsula	Xicocum	L12.58	Shikoku	Japan	33.75	133.5	isles	stated	https://en.wikipedia.org/wiki/Shikoku	
vosuquis	Vosuquis	Vosuquim	L12.58	Usuki	Japan	33.1261	131.8053	town	inferred	https://en.wikipedia.org/wiki/Usuki	By the name and the kingdom of Bungo. Nominative not printed.
funajum	Funajum	Funajum	L12.58	Funai, now Ōita	Japan	33.2333	131.6067	town	stated	https://en.wikipedia.org/wiki/Funai_Domain ; https://en.wikipedia.org/wiki/%C5%8Cita_(city)	
bungum	Bungum	Bungēnsis Bungum Bungī Bungō Bungēnsem	L12.58	Bungo Province (Ōita)	Japan			region	stated	https://en.wikipedia.org/wiki/Bungo_Province	No coordinates read.
tosa	Tosa	Tosā	L12.58	Tosa Province	Japan			region	stated	https://en.wikipedia.org/wiki/Tosa_Province	Maffei has a city of the same name as well. No coordinates read.
liampum	Liampum	Liampō	L12.59	Ningbo	China	29.8603	121.6245	town	stated	https://en.wikipedia.org/wiki/Ningbo ; https://en.wikipedia.org/wiki/Shuangyu	The Portuguese trading place was on an island off the coast (Shuangyu).
gotum	Gotum īnsula	Gotum	L12.59	Gotō Islands	Japan	32.9	129.05	isles	stated	https://en.wikipedia.org/wiki/Got%C5%8D_Islands	
amacanum	Amacānum	Amacānō	L12.59	Macau	China	22.19	113.54	town	inferred	https://en.wikipedia.org/wiki/Macau	By the name and the Portuguese trade.
figenojama	Figenojama mōns	Figenojama	L12.60	Mount Fuji	Japan	35.3608	138.7275	mountains	stated	https://en.wikipedia.org/wiki/Mount_Fuji	The tool's Wiktionary gloss: "Mount Fuji".
pontevetus	Pōns Vetus	Pontevetere	L12.86	Pontevedra	Spain	42.4333	-8.6333	town	stated	https://en.wikipedia.org/wiki/Pontevedra	
urbinum	Urbīnum	Urbīnātem	L12.86	Urbino	Italy	43.7264	12.6364	town	stated	https://en.wikipedia.org/wiki/Urbino	Named only in the adjective.
parma	Parma	Parmēnsem	L12.86	Parma	Italy	44.8015	10.328	town	stated	https://en.wikipedia.org/wiki/Parma	Named only in the adjective.
noroa	Noroa	Noroa	L12.95	Naroa, at the crossing to Divar	India			town	inferred	https://en.wikipedia.org/wiki/Divar	The article has "Naroa on the north side", joined to Divar by ferry. No coordinates read.
calapor	Calapor	Calapōre	L12.95	Santa Cruz (formerly Calapor)	India	15.4708	73.8431	town	stated	https://en.wikipedia.org/wiki/Santa_Cruz,_Goa	The village's name today is that of the church in the letter.
almerinum	Almerīnum	Almerīnī	L12.96	Almeirim	Portugal	39.2092	-8.6286	town	stated	https://pt.wikipedia.org/wiki/Almeirim_(Portugal)	
tolum	Tolum	Tolānus Tolō	L12.98	Tolo, a village on Halmahera	Indonesia			town	stated	https://en.wikipedia.org/wiki/Attack_on_Jailolo	The article names Tolo with Mamuya in the Christian country of Moro. Tolānus (12.98) is its lord. Not the Tolocum of 9.41. No coordinates read.
patanius	Patānius rēx	Patāniō Patānium Patānius	L13.3	Sur Empire (northern India)	India			region	inferred	https://en.wikipedia.org/wiki/Sur_Empire ; https://en.wikipedia.org/wiki/Pathans_in_India	Named by its king. By the name (Pathan) and the date.
barocum	Barocum	Barocum	L13.76	Bharuch	India	21.712	72.993	town	stated	https://en.wikipedia.org/wiki/Bharuch ; https://en.wikipedia.org/wiki/Gujarati%E2%80%93Portuguese_conflicts	Portuguese Baroche. The second article has its sack by Jorge de Meneses in 1547, which Maffei does not tell.
marganum	Margānum	Margānum	L13.79	Margao	India	15.2736	73.9581	town	stated	https://en.wikipedia.org/wiki/Margao	In Salcete, as Maffei says.
agacinumgoa	Agacīnum (Goa)	Agacīnō	L13.79	Agassaim	India	15.4264	73.8989	town	stated	https://en.wikipedia.org/wiki/Agassaim ; https://en.wikipedia.org/wiki/Gopakapattana	Beside the ruins of old Goa (Goa Velha). Not the Agacīnum of 5.31, in Java.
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
trichinamalum	Trichinamalum	Trichinamalō Trichinamaliō	L15.15	Trincomalee	Sri Lanka	8.5667	81.2333	town	inferred	https://en.wikipedia.org/wiki/Trincomalee	By the name. Maffei makes it an island beside Ceilānum; it is a harbour of Sri Lanka itself.
fratrisflumen	Frātris flūmen	Frātris	L15.17	Rio dos Frades (Bahia)?	Brazil	-16.6894	-39.1048	river	uncertain	https://en.wikipedia.org/wiki/Frades_River_(Bahia)	By the name ("Friar's River"); the page does not tell the story of the drowned friar.
itamaraca	Itamaraca	Itamaraca	L15.19	Itamaracá (the captaincy and its island)	Brazil	-7.7472	-34.8278	region	stated	https://en.wikipedia.org/wiki/Captaincy_of_Itamarac%C3%A1 ; https://en.wikipedia.org/wiki/Ilha_de_Itamarac%C3%A1	
pernambucum	Pernambūcum	Pernambūcum	L15.19	Pernambuco (the captaincy)	Brazil	-8.3333	-37.8	region	stated	https://en.wikipedia.org/wiki/Captaincy_of_Pernambuco ; https://en.wikipedia.org/wiki/Pernambuco	The point is that of the modern state.
illei	Illēī	Illēōs	L15.19	Ilhéus	Brazil	-14.7889	-39.0489	town	stated	https://en.wikipedia.org/wiki/Ilh%C3%A9us	Nominative not printed.
vincentii	Sānctī Vincentiī colōnia	Vincentiō Vincentiānæ Vincentiī	L15.19	São Vicente	Brazil	-23.9633	-46.3922	town	stated	https://en.wikipedia.org/wiki/S%C3%A3o_Vicente,_S%C3%A3o_Paulo ; https://en.wikipedia.org/wiki/Captaincy_of_S%C3%A3o_Vicente	
vetusvilla	Villa Vetus	Veterem Vetere	L15.20	Vila Velha, an older settlement at Salvador	Brazil			town	inferred	https://en.wikipedia.org/wiki/Salvador,_Bahia	By Maffei's two miles from the new city. No page read names the site.
salvatoris	Salvātōris urbs	Salvātōris	L15.20	Salvador (Bahia)	Brazil	-12.9747	-38.4767	town	stated	https://en.wikipedia.org/wiki/Salvador,_Bahia	Founded in 1549 by Tomé de Sousa.
thomaeinsula	Sānctī Thōmæ īnsula	Thōmæ	L15.41	São Tomé	São Tomé and Príncipe	0.22	6.61	isles	stated	https://en.wikipedia.org/wiki/S%C3%A3o_Tom%C3%A9_(island)	
pinda	Pinda	Pindam	L15.41	Mpinda, the port of Soyo	Angola	-6.1333	12.3667	town	stated	https://en.wikipedia.org/wiki/Soyo	The point is that of Soyo, whose port Mpinda was. The Sonum of 1.24 is Soyo itself.
tiracolum	Tiracolum	Tiracolum	L15.43	Thikkodi	India (Kerala)	11.4952	75.6239	town	inferred	https://en.wikipedia.org/wiki/Thikkodi	By the name and the nearness to Coulētum (Koyilandy). The page gives no old name.
canarinifanum	Canarīnī fānum	Canarīnī	L15.52	Kanheri Caves	India (Maharashtra)	19.2083	72.9064	town	inferred	https://en.wikipedia.org/wiki/Kanheri_Caves	By the name, the cisterns and the hundred or so caves (the article: 109), near Thane and Bassein.
elephantis	Elephantis fānum	Elephantis	L15.52	Elephanta Caves	India (Mumbai harbour)	18.9633	72.9314	town	stated	https://en.wikipedia.org/wiki/Elephanta_Caves	
sanctianum	Sanctiānum īnsula	Sanctiānum Sanctiānō	L15.55	Shangchuan Island	China	21.6653	112.7956	isles	stated	https://en.wikipedia.org/wiki/Shangchuan_Island	Where Xavier died.
cinceum	Cinceus portus	Cinceī	L15.56	Zhangzhou (Portuguese Chincheo)	China	24.513	117.647	town	inferred	https://en.wikipedia.org/wiki/Chinchew ; https://en.wikipedia.org/wiki/Zhangzhou	The first article: Chincheo is Zhangzhou in Spanish and Portuguese writers of the 16th and 17th centuries, Quanzhou only later. Nominative not printed.
cotta	Cōtta	Cōttam Cōttānōs	L16.1	Kotte (Sri Jayawardenepura Kotte)	Sri Lanka	6.9108	79.8879	town	stated	https://en.wikipedia.org/wiki/Sri_Jayawardenepura_Kotte ; https://en.wikipedia.org/wiki/Kingdom_of_Kotte	The king's city, near Colombo.
ceitavaca	Ceitāvaca	Ceitāvacam	L16.4	Avissawella (Sitawaka)	Sri Lanka	6.9531	80.2183	town	stated	https://en.wikipedia.org/wiki/Avissawella ; https://en.wikipedia.org/wiki/Kingdom_of_Sitawaka	Madunius's capital; Maffei puts it nine leagues inland from Colombo.
mogastan	Mogastān	Mogastānem	L16.7	Mogostan, the mainland about Minab	Iran	27.135	57.0781	region	inferred	https://en.wikipedia.org/wiki/Kingdom_of_Hormuz ; https://en.wikipedia.org/wiki/Minab	The first article puts old Hormuz in the province of Mogostan (Mughistan) near Minab; the second has families from Hormuz take refuge in Minab in 1552, as Maffei tells. Maffei calls it a town. Nominative not printed.
bazora	Bazora	Bazoram Bazorā	L16.9	Basra	Iraq	30.515	47.81	town	stated	https://en.wikipedia.org/wiki/Basra ; https://en.wikipedia.org/wiki/Seydi_Ali_Reis	
punicale	Punicale	Punicale	L16.13	Punnaikayal	India	8.6322	78.1119	town	stated	https://en.wikipedia.org/wiki/Punnaikayal	The article: called Punicale by the Portuguese.
calecare	Calecare	Calecarem	L16.14	Kilakarai	India	9.2314	78.7844	town	inferred	https://en.wikipedia.org/wiki/Kilakarai ; https://en.wikipedia.org/wiki/Paravar	By the name and the coast: the Paravar live from Kilakarai to Cape Comorin. Nominative not printed.
cafrarium	Cāfrārium lītus	Cāfrārium	L16.17	coast of south-eastern Africa	South Africa and Mozambique			region	inferred	https://en.wikipedia.org/wiki/Kaffraria ; https://pt.wikipedia.org/wiki/S%C3%A3o_Jo%C3%A3o_(gale%C3%A3o_1551)	The coast of the Cāfrēs (1.45). Sousa's ship was wrecked near Port Edward (-31.05, 30.2167), and Maffei's latitude of 31° agrees.
spiritus	Sānctī Spīritūs fl.	Spīritū Spīritūs	L16.22	river at Maputo Bay	Mozambique	-25.9833	32.7	river	inferred	https://en.wikipedia.org/wiki/Maputo_Bay ; https://en.wikipedia.org/wiki/Louren%C3%A7o_Marques_(explorer) ; https://pt.wikipedia.org/wiki/Hist%C3%B3ria_Tr%C3%A1gico-Mar%C3%ADtima	The last source has the survivors cross "the river of Lourenço Marques" at the end of December. Which of the bay's rivers is not settled; the coordinates are the bay's.
piratininga	Piratininga	Piratininga Piratiningæ Piratiningānī	L16.43	São Paulo	Brazil	-23.55	-46.6333	town	stated	https://en.wikipedia.org/wiki/S%C3%A3o_Paulo ; https://en.wikipedia.org/wiki/Joseph_of_Anchieta	The Jesuit college of São Paulo of Piratininga.
paragajus	Paragajus fl.	Paragajum	L16.46	Paraguay River	Brazil and Paraguay			river	stated	https://en.wikipedia.org/wiki/Paraguay_River	The article read gives no coordinates.
carigia	Carigia terra	Carigiā Carigiī Carigiōrum Carigiīs Carigiōs	L16.46	coast from Cananéia to the Lagoa dos Patos	Brazil			region	inferred	https://en.wikipedia.org/wiki/Carij%C3%B3 ; https://pt.wikipedia.org/wiki/Carij%C3%B3s	The Carijós' country. The article puts others of them about Asunción. The form Carigiā first in 16.47.
neapolis	Neāpolis	Neāpolītānō	L16.53	Naples	Italy	40.8358	14.2486	town	stated	https://en.wikipedia.org/wiki/Naples	Named only by its college.
nicaea	Nīcæa	Nīcēnī Nīcēnus	L16.53	Nicaea (İznik)	Turkey	40.429	29.7195	town	stated	https://en.wikipedia.org/wiki/Nicaea ; https://en.wikipedia.org/wiki/Melchior_Carneiro	Only the title of Carneiro's see.
hierapolis	Hierāpolis	Hierāpolītānī	L16.53	Hierapolis in Phrygia (Pamukkale)	Turkey			town	stated	https://en.wikipedia.org/wiki/Andr%C3%A9s_de_Oviedo ; https://en.wikipedia.org/wiki/Hierapolis	Only the title of Oviedo's see; the first article: "titular archbishop of Hierapolis in Phrygia".
cosmi	Cosmī	Cosmī	L16.88	Pathein (Bassein)	Myanmar	16.7842	94.7333	town	stated	https://en.wikipedia.org/wiki/Pathein	The article: the Portuguese call it Cosmim.
offir	Offīr	Offīrānās	L16.89	Ophir, a land of the Bible; site unknown				region	uncertain	https://en.wikipedia.org/wiki/Ophir	Named by its gold mines.
solor	Solor	Solōris Solōrānī	L16.102	Solor	Indonesia	-8.4883	122.9739	isles	stated	https://en.wikipedia.org/wiki/Solor	Maffei's latitude, 8° 45′ south, agrees.
supani	Supānī	Supānōs Supānus	L12.37	Suppa, near Parepare (Sulawesi)	Indonesia	-3.974	119.6098	region	stated	https://id.wikipedia.org/wiki/Kerajaan_Siang ; https://id.wikipedia.org/wiki/Suppa,_Pinrang	The first page: António de Paiva, Maffei's merchant, called at Suppa, Siang and Gowa in 1544.
sianum	Sianum	Sianī Sianum Sianius Sianiō	L12.39	Siang, near Pangkajene (Sulawesi)	Indonesia	-4.8106	119.5427	region	stated	https://id.wikipedia.org/wiki/Kerajaan_Siang ; https://en.wikipedia.org/wiki/Early_history_of_Gowa_and_Talloq ; https://id.wikipedia.org/wiki/Bungoro,_Pangkajene_dan_Kepulauan	Paiva's own letter names the king of Siang. The point is that of the district (Bungoro) where the old centre lay. Not Siam (Sion, 4.37 and 12.86).
tensa	Tensa	Tensam	L12.85	Tenka: the home provinces about Kyoto	Japan			region	inferred	https://www.perlego.com/book/1684492/the-japanese-and-the-jesuits-alessandro-valignano-in-sixteenth-century-japan-pdf	Moran (search extract): Tenka had come to mean only the country near Kyoto, and Nobunaga was "lord of the Tenka". The spelling with -s- (Portuguese Tença?) was not seen.
dodra	Dodra	Dodrā	L12.86	Ayutthaya	Thailand	14.3478	100.5606	town	stated	https://toyo-bunko.repo.nii.ac.jp/record/3202/files/memoirs60_02.pdf ; https://en.wikipedia.org/wiki/Phra_Nakhon_Si_Ayutthaya_(city)	The first source (search extract) quotes Galvão, whom Maffei names here: "Dodra (Ayutthaya)". The Hudia of 7.26 is the same city.
ciembem	Ciembem īnsula	Ciembem	L15.43	island of Bardela, near Cochin; site unknown	India (Kerala)			isles	uncertain	https://en.wikipedia.org/wiki/Jorge_Cabral ; https://pt.wikipedia.org/wiki/Jorge_Cabral	The articles tell the same siege of October 1550, on the island of Bardela; historians cannot place it. Neither has the name Ciembem. Named again in 16.4.
ciamajus	Ciamajus lacus	Ciamajō	L16.89	Lake Chiamay, which never existed				lake	stated	https://en.wikipedia.org/wiki/Lake_Chimay	Barros first names it; maps showed it until the 18th century as the source of the rivers of Burma and Siam. The name is Chiang Mai's. No point on the map.
```
To the `forms` of rows that are there, add (id, forms):
```
panensis	Pane
patani	Patane
japonia	Japonia Japōnem Japōnis Japōne
betele	Mortuōrum
patane	Patanem
bardesium	Bārdēsiānōs
salsetagoa	Salsetānōs Salsetānum Salsetānam
catifa	Catīfānō Catīfānum
mascatum	Mascatō
narsinga	Bisnagēnsī
tanor	Tanōr Tanōre Tanōrium Tanōriī
securus	Sēcūrum
cialis	Ciālēnsis Ciālēnsem
columbanum	Columbō Columbum
monomotapa	Monomotāpam
mazua	Mazuæ
pegusia	Pegusiānī Pegusiāna Pegusiōrum Pegusiī
ponda	Pondæ Pondā
```
To the sources of `betele` add https://pt.wikipedia.org/wiki/Conflitos_Luso-Guzerates : after the slaughter of 1531 the island was called "Ilha dos Mortos" (*Mortuōrum īnsula*, 13.61).

**Decision:** accept (Nathan, "Accept names page", 2026-12-24). Applied.

## 5. The open names, after a second search

**Found:**
1. **Mealēs** (12.51): Miyan Ali, the Bijapur claimant, noted. (Found in the earlier check.)
2. ***Vaccārum īnsula*** (12.49): Delft, in Palk Strait. Garcia de Orta was there with Sousa in 1543 (https://veduta.aoficina.pt/17/garcia-de-orta-um-medico-portugues-do-renascimento/). The account I had read as "near Cape Comorin" in fact has the fleet pass the cape first.
3. ***Zelandiā seu Mattiacīs*** (14.25): Lævinus Lemnius of Zierikzee applied Tacitus's *Mattiaci* (*Germania* 29) to the Zeelanders, and one Meyer called Middelburg *Mattiacum* (quoted in Ortelius's text on Zeeland, https://orteliusmaps.com/book/ort_text78.html). Now noted.
4. ***Dodra, Sianum, Supānī, Tensa, Ciamajus lacus***: see section 4.
5. **_Mogastān_, _Cinceus portus_, _Hierāpolis_**: no longer uncertain (section 4).

**Still open:**
1. **The year Japan was found** (12.86): Maffei has 1542, and Galvão does too. Most give 1543; some 1542. The question is a real one among historians, so no note.
2. **The king of Colombo in 1518** (7.30): the articles contradict each other. Vijayabahu VI is given from 1509 or 1513, but others have Parakramabahu VIII until 1518. No note there; the note at 16.1 stands.
3. ***Ciembem*** (15.43): the event is found (the siege of Bardela, 1550), but historians cannot place the island.
4. ***Frātris flūmen*** (15.17): still by the name only; no source found tells of the drowned friar.
5. ***Laureriī*** (15.52), ***Caprālis*** (16.36), ***Mascareniās*** (13.5): noted since the first list.

**Decision:** accept (Nathan, 2026-12-24). Nothing to apply; the names listed as still open stay open.
