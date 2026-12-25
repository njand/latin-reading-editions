# Maffei book 15: people, places, notes and quantities of names (proposals)

*Drafted 2026-12-24. Nothing here is applied.* W = the English Wikipedia article named, "pt" the Portuguese one, read 2026-12-24 (some through the public API, mostly the openings; the rest through a page reader that answers questions about the page). What no page read shows is marked *unverified*.

**Five decisions.** With every recommendation, book 15 gets **16 notes**, `places.tsv` gets **20 rows**, and **8 names** get marks.

**Order.** Apply the quantities (item 2) last. No note's `word` is changed by them.

## 1. People, and four matters of fact

| Copy | Word | Note | Who or what | Source |
|---|---|---|---|---|
| L15.14#1 | *III* | *Pontifex Maximus 1550–1555.* | Julius III, elected 22 February 1550 | https://en.wikipedia.org/wiki/Pope_Julius_III |
| L15.14#1 | *Britanniā* | *Annō 1554, sub Mariā rēgīnā (1553–1558).* | England’s return to Rome under Mary I, approved by the pope "by the end of 1554" | https://en.wikipedia.org/wiki/Mary_I_of_England |
| L15.15#1 | *Māldīvānus* | *Hasan IX, Māldīvārum rēx 1551–1552, obiit 1583.* | the sultan baptised as Dom Manoel | https://en.wikipedia.org/wiki/List_of_Maldivian_monarchs |
| L15.18#1 | *Navarrus* | *Sacerdōs, nātus circā 1522, obiit 1557.* | João de Azpilcueta Navarro, of Xavier’s family | https://pt.wikipedia.org/wiki/Jo%C3%A3o_de_Azpilcueta_Navarro |
| L15.18#1 | *Aprīlī* | *Rēctē exeunte Mārtiō.* | the fleet landed on 29 March 1549 | https://en.wikipedia.org/wiki/Manuel_da_N%C3%B3brega ; https://pt.wikipedia.org/wiki/Jo%C3%A3o_de_Azpilcueta_Navarro |
| L15.18#1 | *Nonnius* | *Lūsītānus sacerdōs, 1509–1554.* | Leonardo Nunes, lost in a shipwreck off Brazil | https://pt.wikipedia.org/wiki/Leonardo_Nunes |
| L15.18#1 | *Nobrega* | *Lūsītānus sacerdōs, 1517–1570.* | Manuel da Nóbrega, first provincial of Brazil | https://en.wikipedia.org/wiki/Manuel_da_N%C3%B3brega |
| L15.18#1 | *Sōsam* | *Lūsītānus, 1503–1579.* | Tomé de Sousa, governor 1549–1553; the text gives the office | https://en.wikipedia.org/wiki/Tom%C3%A9_de_Sousa |
| L15.40#1 | *Jācōbus* | *Congī rēx 1545–1561.* | Diogo I, grandson of Afonso I | https://en.wikipedia.org/wiki/Diogo_I_Nkumbi_a_Mpudi |
| L15.43#1 | *Noroniæ* | *Lūsītānus, Indiæ prætor, circā 1498–1573: alius ab eō, quī L3.26 memorātur.* | Afonso de Noronha, viceroy 1550–1554 | https://en.wikipedia.org/wiki/Afonso_de_Noronha |
| L15.53#1 | *Rēx* | *Otomo Sorin, 1530–1587.* | the lord of Bungo, baptised Francisco in August 1578 | https://en.wikipedia.org/wiki/%C5%8Ctomo_S%C5%8Drin |
| L15.53#1 | *XIII* | *Pontifex Maximus 1572–1585.* | Gregory XIII | https://en.wikipedia.org/wiki/Pope_Gregory_XIII |
| L15.54#1 | *Bernardum* | *Obiit annō 1557.* | Bernardo of Kagoshima | https://en.wikipedia.org/wiki/Bernardo_the_Japanese |
| L15.61#1 | *Nonnium* | *Lūsītānus sacerdōs, circā 1520–1571.* | Melchior (Belchior) Nunes Barreto | https://en.wikipedia.org/wiki/Melchior_Nunes_Barreto |
| L15.64#1 | *Præfectus* | *Álvaro de Ataíde da Gama, Vascī fīlius, 1517 – circā 1555.* | captain of Malacca 1552–1554, whom Maffei leaves unnamed | https://pt.wikipedia.org/wiki/%C3%81lvaro_de_Ata%C3%ADde_da_Gama |
| L15.73#1 | *IV* | *Aliī III.* | Xavier died on 3 December (W) or 2 December (the old Catholic Encyclopedia) | https://en.wikipedia.org/wiki/Francis_Xavier ; https://www.newadvent.org/cathen/06233b.htm |

- *Māldīvānus*: by the story (a king of the Maldives, baptised, deposed, living under the Portuguese). The page has him live in Goa, where Maffei has Cochin, and die in 1583; Maffei still calls him alive (*exsul adhuc*), so he wrote this earlier or had not heard. If the date seems too much against the text, stop at *1551–1552*.
- *Jācōbus*: the page calls him Diogo and puts two short reigns (Francisco, and Pedro, whom he overthrew) between him and Alphonsus. *Successor* is loose, not wrong enough for a *Rēctē*.
- *Noroniæ*: the Alphonsus Noronia of 3.26 (the captain of Socotra) has the same name; form of the note as 7.69.
- *Rēx* (15.53): Maffei's baptism in the 28th year after Xavier left (1551) agrees with August 1578.
- *Præfectus* (15.64): Maffei withholds the name, perhaps on purpose, as he was Vasco da Gama's son. The page has him captain of Malacca 1552–1554. The reader of 15.65 will want to know; if you prefer to respect the silence, drop this row.
- *Britanniā*: *per eōs ipsōs diēs* is loose, since Julius became pope in 1550.
- *IV* (15.73): the two sources read disagree, so *Aliī*, not *Rēctē*. Maffei's *dē ipsīus ætāte nīl trāditur* is answered by a note on Xavier at 12.11 (7 April 1506, both sources), which is book 12's.

**Apply:** append to `data/decisions/maffei.notes.tsv`:
```
L15.14#1	III	Pontifex Maximus 1550–1555.
L15.14#1	Britanniā	Annō 1554, sub Mariā rēgīnā (1553–1558).
L15.15#1	Māldīvānus	Hasan IX, Māldīvārum rēx 1551–1552, obiit 1583.
L15.18#1	Navarrus	Sacerdōs, nātus circā 1522, obiit 1557.
L15.18#1	Aprīlī	Rēctē exeunte Mārtiō.
L15.18#1	Nonnius	Lūsītānus sacerdōs, 1509–1554.
L15.18#1	Nobrega	Lūsītānus sacerdōs, 1517–1570.
L15.18#1	Sōsam	Lūsītānus, 1503–1579.
L15.40#1	Jācōbus	Congī rēx 1545–1561.
L15.43#1	Noroniæ	Lūsītānus, Indiæ prætor, circā 1498–1573: alius ab eō, quī L3.26 memorātur.
L15.53#1	Rēx	Otomo Sorin, 1530–1587.
L15.53#1	XIII	Pontifex Maximus 1572–1585.
L15.54#1	Bernardum	Obiit annō 1557.
L15.61#1	Nonnium	Lūsītānus sacerdōs, circā 1520–1571.
L15.64#1	Præfectus	Álvaro de Ataíde da Gama, Vascī fīlius, 1517 – circā 1555.
L15.73#1	IV	Aliī III.
```

**Decision:** (open)

## 2. Quantities of names no source marks

The rule is root `HUMAN.md` decided 18. The tool knows none of these forms.

| Name | Copies | Proposed | Step | Evidence | Confidence |
|---|---:|---|---|---|---|
| *Cialēnsis (Chaliyam)* | 3 | *Ciālēns-* | 1 | as the accepted *Ciālem*, *Ciālēnsī* (11.10), W "Chaliyar"; *Cialēnsī* also in book 12 | high |
| *Pernambucum* | 1 | *Pernambūc-* | 3 | W "Pernambuco": [peʁnɐ̃ˈbuku] | high |
| *Illeōs (Ilhéus)* | 1 | *Illēō-* | 3 | W "Ilhéus": [iˈʎɛws] | medium |
| *Rhoterigius* | 2 | *Rhōterīgi-* | 2 | from the king's name *Rhōterīcus*, as marked throughout; also in books 12 and 16 (13 copies) | medium |
| *Riberus (Ribeiro)* | 2 | *Ribēr-* | 3 | Portuguese *Ribeiro*, by its spelling; book 14 has *Riberium*, which the same row marks | medium |
| *Azpilcueta* | 2 | *Azpilcuēt-* | 3 | Basque and Spanish *Azpilcueta*, by its spelling; also in book 16 | medium |
| *Gagus (Gago)* | 2 | *Gāgum* | 3 | Portuguese *Gago*, by its spelling | medium |
| *Tolum* (Tolo) | 1 | *Tōlō* | 3 | Malay stress on the penult (unverified), as *Ternātes*; not *Tolocum*, another place | low |

**Left unmarked.** *Xiralupus* (if from *lupus*, short), *Trichinamalum* (W "Trincomalee": Tamil *Tirukkōṇamalai*, Sinhala *Trikuṇāmaḷaya*, which disagree), *Itamaraca* (W: stressed on the last), *Nobrega* and *Alcaceva* (Portuguese *Nóbrega*, *Alcáçova*: stressed before the penult), *Pireus*, *Tiracolum* (no evidence),
*Soveralius*, *Amangutius*. Penult closed, a diphthong or before a vowel: *Alencastrius*, *Pinda*, *Ciembem*, *Beira*, *Bungum*, *Cinceus*, *Silvius*, *Mendius*, *Lupius*. As in earlier books: *Noronia*, *Pereria*, *Ferreria*, *Laurerius*, *Baticala*, *Caimalēs*. Marked by suffix already: *Turriānus*, *Sanctiānum*, *Canarīnī*.

**Apply:** append to `data/rules/macrons.tsv`:
```
cialens	ciālēns	approved	names rule, accepted for book 15 (L15-names-notes.md)
pernambuc	pernambūc	approved	names rule, accepted for book 15 (L15-names-notes.md)
illeo	illēō	approved	names rule, accepted for book 15 (L15-names-notes.md)
rhoterigi	rhōterīgi	approved	names rule, accepted for book 15 (L15-names-notes.md)
riber	ribēr	approved	names rule, accepted for book 15 (L15-names-notes.md)
azpilcuet	azpilcuēt	approved	names rule, accepted for book 15 (L15-names-notes.md)
gagum	gāgum	approved	names rule, accepted for book 15 (L15-names-notes.md)
```
and append to `data/decisions/maffei.forms.tsv`: `L15.44#1 tolo Tōlō`. Not tried on a copy: the rows for `cialens`, `rhoterigi`, `riber` and `azpilcuet` also reach books 12, 14 and 16, and existing `ctx` rows of `maffei.forms.tsv` may have to be changed with them.

**Decision:** (open)

## 3. The places

Index only; no footnotes. "Inferred" is my identification, "uncertain" a guess or nothing. Forms as item 2 would mark them.

| Latin | First | Today | Status |
|---|---|---|---|
| *Trichinamalum* | L15.15 | Trincomalee | inferred |
| *Frātris flūmen* | L15.17 | Rio dos Frades (Bahia)? | inferred |
| *Itamaraca* | L15.19 | Itamaracá (the captaincy and its island) | stated |
| *Pernambūcum* | L15.19 | Pernambuco (the captaincy) | stated |
| *Illēī* | L15.19 | Ilhéus | stated |
| *Sānctī Vincentiī colōnia* | L15.19 | São Vicente | stated |
| *Vīlla Vetus* | L15.20 | Vila Velha, an older settlement at Salvador | inferred |
| *Salvātōris urbs* | L15.20 | Salvador (Bahia) | stated |
| *Calvārius mōns* | L15.22 | hill just outside the first Salvador; site not settled | uncertain |
| *Sānctī Thōmæ īnsula* | L15.41 | São Tomé | stated |
| *Pinda* | L15.41 | Mpinda, the port of Soyo | stated |
| *Tiracolum* | L15.43 | Thikkodi | inferred |
| *Ciembem īnsula* | L15.43 | unidentified island near Cochin | uncertain |
| *Tōlum* | L15.44 | Tolo, a village on Halmahera | stated |
| *Canarīnī fānum* | L15.52 | Kanheri Caves | inferred |
| *Elephantis fānum* | L15.52 | Elephanta Caves | stated |
| *Templum incertō titulō* | L15.52 | Mandapeshwar Caves | inferred |
| *Bungum* | L15.53 | Bungo Province (Ōita) | stated |
| *Sanctiānum īnsula* | L15.55 | Shangchuan Island | stated |
| *Cinceus portus* | L15.56 | Zhangzhou (Portuguese Chincheo)? | uncertain |

- **Forms to add to existing rows:** `tanor` *Tanōr Tanōre Tanōrium Tanōriī* (its headword should now be *Tanōr*, as the macron rule has it); `securus` *Sēcūrum*; `cialis` *Ciālēnsis Ciālēnsem* (if item 2 is taken). 15.1 is the town, W "Tanur, Malappuram", on the coast of the same kingdom: the same row will do.
- **Named first in other books:** *Conimbriga* (1.55, by its adjective; the city 12.9) and *Amangutium* (14.16), *Navarra* (12.11), none with a row yet; *Coulētum*, *Panāne*, *Catīfa*, *Bazaīnum*, *Tānaha*, *Ciaulum*, *Baticala*, *Geilōlum*, *Acenum* have rows. *Sānctī Thōmæ colōnia* (15.61) is *Meliāpōr*.

**Apply:** append to `data/places.tsv`:
```
trichinamalum	Trichinamalum	Trichinamalō Trichinamaliō	L15.15	Trincomalee	Sri Lanka	8.5667	81.2333	town	inferred	https://en.wikipedia.org/wiki/Trincomalee	By the name. Maffei makes it an island beside Ceilānum; it is a harbour of Sri Lanka itself.
fratrisflumen	Frātris flūmen	Frātris	L15.17	Rio dos Frades (Bahia)?	Brazil	-16.6894	-39.1048	river	inferred	https://en.wikipedia.org/wiki/Frades_River_(Bahia)	By the name ("Friar's River"); the page does not tell the story of the drowned friar.
itamaraca	Itamaraca	Itamaraca	L15.19	Itamaracá (the captaincy and its island)	Brazil	-7.7472	-34.8278	region	stated	https://en.wikipedia.org/wiki/Captaincy_of_Itamarac%C3%A1 ; https://en.wikipedia.org/wiki/Ilha_de_Itamarac%C3%A1	
pernambucum	Pernambūcum	Pernambūcum	L15.19	Pernambuco (the captaincy)	Brazil	-8.3333	-37.8	region	stated	https://en.wikipedia.org/wiki/Captaincy_of_Pernambuco ; https://en.wikipedia.org/wiki/Pernambuco	The point is that of the modern state.
illei	Illēī	Illēōs	L15.19	Ilhéus	Brazil	-14.7889	-39.0489	town	stated	https://en.wikipedia.org/wiki/Ilh%C3%A9us	Nominative not printed.
vincentii	Sānctī Vincentiī colōnia	Vincentiō Vincentiānæ	L15.19	São Vicente	Brazil	-23.9633	-46.3922	town	stated	https://en.wikipedia.org/wiki/S%C3%A3o_Vicente,_S%C3%A3o_Paulo ; https://en.wikipedia.org/wiki/Captaincy_of_S%C3%A3o_Vicente	
vetusvilla	Vīlla Vetus	Veterem Vetere	L15.20	Vila Velha, an older settlement at Salvador	Brazil			town	inferred	https://en.wikipedia.org/wiki/Salvador,_Bahia	By Maffei's two miles from the new city. No page read names the site.
salvatoris	Salvātōris urbs	Salvātōris	L15.20	Salvador (Bahia)	Brazil	-12.9747	-38.4767	town	stated	https://en.wikipedia.org/wiki/Salvador,_Bahia	Founded in 1549 by Tomé de Sousa.
calvarius	Calvārius mōns	Calvārium Calvāriī	L15.22	hill just outside the first Salvador; site not settled	Brazil			mountains	uncertain		
thomaeinsula	Sānctī Thōmæ īnsula	Thōmæ	L15.41	São Tomé	São Tomé and Príncipe	0.22	6.61	isles	stated	https://en.wikipedia.org/wiki/S%C3%A3o_Tom%C3%A9_(island)	
pinda	Pinda	Pindam	L15.41	Mpinda, the port of Soyo	Angola	-6.1333	12.3667	town	stated	https://en.wikipedia.org/wiki/Soyo	The point is that of Soyo, whose port Mpinda was. The Sonum of 1.24 is Soyo itself.
tiracolum	Tiracolum	Tiracolum	L15.43	Thikkodi	India (Kerala)	11.4952	75.6239	town	inferred	https://en.wikipedia.org/wiki/Thikkodi	By the name and the nearness to Coulētum (Koyilandy). The page gives no old name.
ciembem	Ciembem īnsula	Ciembem	L15.43	unidentified island near Cochin	India (Kerala)			isles	uncertain		Named again in 16.4.
tolum	Tōlum	Tōlō	L15.44	Tolo, a village on Halmahera	Indonesia			town	stated	https://en.wikipedia.org/wiki/Attack_on_Jailolo	The article names Tolo with Mamuya in the Christian country of Moro. No coordinates read. Tolanus in 12.98 is its lord; if book 12 takes a row, use that one.
canarinifanum	Canarīnī fānum	Canarīnī	L15.52	Kanheri Caves	India (Maharashtra)	19.2083	72.9064	town	inferred	https://en.wikipedia.org/wiki/Kanheri_Caves	By the name, the cisterns and the hundred or so caves (the article: 109), near Thane and Bassein.
elephantis	Elephantis fānum	Elephantis	L15.52	Elephanta Caves	India (Mumbai harbour)	18.9633	72.9314	town	stated	https://en.wikipedia.org/wiki/Elephanta_Caves	
mandapeshwar	Templum incertō titulō		L15.52	Mandapeshwar Caves	India (Mumbai)	19.2451	72.8537	town	inferred	https://en.wikipedia.org/wiki/Mandapeshwar_Caves	Unnamed in Maffei. The article: a church built above the caves in 1544.
bungum	Bungum	Bungum Bungī Bungō Bungēnsem	L15.53	Bungo Province (Ōita)	Japan			region	stated	https://en.wikipedia.org/wiki/Bungo_Province	First named in 12.58 (Bungēnsis); if book 12 takes a row, use that one.
sanctianum	Sanctiānum īnsula	Sanctiānum Sanctiānō	L15.55	Shangchuan Island	China	21.6653	112.7956	isles	stated	https://en.wikipedia.org/wiki/Shangchuan_Island	Where Xavier died.
cinceum	Cinceus portus	Cinceī	L15.56	Zhangzhou (Portuguese Chincheo)?	China	24.513	117.647	town	uncertain	https://en.wikipedia.org/wiki/Zhangzhou	By the name only; Quanzhou is also possible. Nominative not printed.
```

**Decision:** (open)

## 4. No note

- *Noted, or named in an earlier book:* the governor Garzias (7.42), Nonnius Acunia (3.36), Georgius Capralis (9.10), Castrius, Philip II and John III (Ded.), Alphonsus of Congo (1.29), the tyrant of Geilolum (10.13, *Catabrunus*), the bishop of Goa (11.56).
- *First named in books 12–14, which should note them:* Queen Catharina (12.33; 1507–1578), Ignatius (12.10; 1491–1556), Xaverius (12.11; 1506–1552), Paulus Camers (12.11), Antonius Criminalis and Joannes Beira (12.86), Gaspar (14.3; 1515–1553, https://www.encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/berse-gaspar-barzeo),
  Cosmus Turrianus (14.11; 1510–1570, W "Cosme de Torres"), Joannes Fernandus (14.11; circa 1526–1567, W "Juan Fernández (missionary)"), the king of Amangutium (14.16, if it is the same: question 3).
- *Explained in the text, and no page with dates found or read:* the king of Tanor, Xiralupus, Vincentius, Soarius, Cosmus Annius, Franciscus Lima, Alvarus, Gaspar Nonnius, Alphonsus Alencastrius (pt "Afonso de Lencastre" is a later man), the prince of Trichinamalum, Jacobaeus, Rhoterigius, the four of Congo, Bernardinus Sosa, Laurerius,
  Matthaeus, Didacus Pereria (pt "Diogo Pereira", merchant, no dates), Consalvus Rhoterigius, Henricus, Mendius, Lupius, Andreas Fernandus, Gagus, Alcaceva, Silvius, Ferreria, Antonius a Sancta Fide.
- *Antonius Pireus* (15.18): pt "António Pires (jesuíta)" has him reach Brazil in 1550 and die in 1565 aged 75, against Maffei's 1549 and unlikely for a novice of 1548. No note until a better source is read.
- *Left to the reader:* the biblical names, St Sebastian and Diocletian (15.4), Theseus (15.39), Paul the hermit and Antony (15.75).

**Decision:** (open)

## 5. Questions

1. **Antonius Laurerius (15.52).** The same name and order as the Franciscan of Socotra (3.26, 4.35, 5.22), forty years earlier. Either another man or Maffei's confusion; the friar who turned Mandapeshwar into a church is usually called António do Porto (unverified). Recommended: no note until a source is read.
2. **The end of the tyrant of Geilolum (15.48).** Maffei has the fort taken, and the king poison himself on capture. W "Sultanate of Jailolo": the town fell in March 1551, the king lost his title, withdrew to the forest and died by poison in 1552. The note at 10.13 ends his reign at 1551, which fits both. Recommended: nothing.
3. **The king of Amangutium (15.80).** *Rēgis et fīliōrum interitū* fits Ouchi Yoshitaka, 1507–1551 (W "Ōuchi Yoshitaka": forced to kill himself in September 1551), not his successor Yoshinaga, 1532–1557. He is then the *Rēx* of 14.16. If book 14 does not note him, add `L15.80#1	Rēgem	Ouchi Yoshitaka, 1507–1551.`
4. **The legates to Gregory XIII (15.53).** Named nowhere by Maffei. W "Tenshō embassy": left Japan in 1582, Lisbon in August 1584, Philip in November 1584, the pope on 23 March 1585. *Fermē trienniī* agrees. Recommended: nothing, or on *lēgātōs*: `Annīs 1582–1590.`
5. **_Frātris flūmen_ (15.17)** and **_Cinceī portus_ (15.56)** rest on the names alone.
6. **The brother from Goa (15.75)** whom Maffei heard at Rome, and the companion of 15.76: not named, not identified. Open.
7. **One name in two forms.** *Trichinamalum* and *Trichinamalius* (the prince); *Aspilcota* (12.11, Xavier) and *Azpilcueta* (15.18), one family name. Recommended: keep as printed.
8. **Agreements checked:** the first governor and the foundation of Salvador in 1549, Garzias's death in 1549, Noronia's arrival in 1550, Xavier's visit to Bungum in 1551, Gaspar's death on 18 October 1553, Bernard's journey to Rome and death in Portugal.

**Decision:** (open)
