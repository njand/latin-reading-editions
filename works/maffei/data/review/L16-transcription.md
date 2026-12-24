# Book 16: the printed text, for approval (gate 1)

*Prepared 2026-12-23. All items accepted and applied the same day: `text/orig/L16.xml` is the approved text. As prepared: The draft, `data/review/L16-orig.xml`, is built from the read lines as they stand, with the section cuts of item 4,
and passes the TEI check. It does not have the corrections of item 1. A trial build with them also passes.*

**Five decisions.** Item 1 is six corrections to the read lines, item 2 the marking of three native words, item 3 two places where all the later printings have other words,
item 4 the sections, item 5 the text itself. "Accept as recommended" covers all five.

**What was read.** Florence 1588, pp. 312–333 (archive.org images 321–342, the "Rome copy"): 22 pages, 1,074 printed
lines, 60 margin letters, one printed paragraph, 175 lines with „ in the margin, no marginal notes, two words marked as foreign.
The readers recorded 635 notes and doubts, most of them routine. For this summary I read the whole book for sense, compared its
words and its stops by script with the OCR of Cologne 1589, Venice 1589 and Antwerp 1605, and went through all 22 pages by eye once in the
**Granada copy**. I then looked at about 50 enlarged crops of the doubtful places, nearly all of them in both copies.

Places are given as page and row of the read file (the page is the image number less 9). All Apply lines are for `works/maffei/data/witnesses/read/L16/`; each was checked to match exactly once, in the line named. On acceptance the matching
notes in the `.doubts.tsv` files should be updated too.

## For your decision

### 1. Six corrections to the read lines

**Recommended: accept all six.**

| Place | Read line | Granada copy | Rome copy | Other printings (OCR) |
|---|---|---|---|---|
| p. 319.53 | *arenis è / vestigio* | *ê*, a clear circumflex | the same shape | not compared (accents) |
| p. 325.7 | *Dominus. cum* | a clear comma | a dot with a trace of a tail | comma in all three |
| p. 328.25 | *aditus et* | *aditus, &*: a small, clear comma | a wide gap, nothing in it | comma in Cologne and Antwerp, nothing in Venice |
| p. 330.20 | no margin letter | **E**, clear, in the right margin beside *sagitta, pileoque* | only a grey smudge at that height | – |
| p. 332.38 | *spem, Cosmo* | a clear semicolon | a comma, with nothing above it | semicolon in Cologne and Venice, comma in Antwerp |
| p. 332.48 | *nonus mentium* | *nouus*: the letter is open at the top and curved at the foot, like the *u* after it | blurred, but the same shape | *nouus* in all three |

- ***ê vestigio*:** a misprint for *è*, kept as printed, like *ê vicinis* 107.42 in book 5 and *ê Lusitanis* 196.12 in book 10. The reader saw the shape and took it for a grave with a speck.
- ***nouus*:** the thin join at the foot of the *u* did not print, which makes it look like an *n*. It is not a turned letter, so there is no misprint to record.
- **The letter E** was in the forme but took no ink in the Rome copy. With it p. 330 runs D, E, F as it should.
- ***spem;* is the least certain.** Granada and two printings have the semicolon, but Rome shows no dot at all. Either the dot did not print in Rome, or the stop was changed during printing.

**Apply:**
- `n0328.tsv` line 53: `defodit arenis è` → `defodit arenis ê`
- `n0334.tsv` line 7: `Dominus. cum` → `Dominus, cum`
- `n0337.tsv` line 25: `aditus et` → `aditus, et`
- `n0339.tsv`, a new row before line 20: `letter`, `E` (the rows after it move down one, in the doubts file too; the other Apply lines are not on this page)
- `n0341.tsv` line 38: `spem, Cosmo` → `spem; Cosmo`
- `n0341.tsv` line 48: `nonus` → `nouus`

**Decision:** 2026-12-23, Nathan: "Accept all three" (books 15, 16, the dedication). Applied the same day.

### 2. Native words: *Scuum* and *Nibam* beside *Naxac*

On p. 331.13–17 Maffei names the three places where the people of Pegu say souls go: *Naxac, is tormentorum est locus; et Scuum, deliciis … persimilem: et Nibam, quæ vox … interitum notat … in Nibam admitti*.
The readers marked *Naxac* as foreign (`und`) and left the other two plain, because *-um* and *-am* could be Latin accusatives.

**Recommended: mark all three.** They are three names in one list, and Maffei calls *Nibam* a *vox*, a word he is quoting. Nothing in the book shows a Latin declension of either:
*Nibam* comes only in this form, *Scuum* only once. (*Nibam* is probably the Portuguese spelling of the Burmese word for nirvana; that is from general knowledge, unverified.) The alternative is to leave them plain, as possible Latin accusatives.

No change to the others:
- ***Abuna* 328.34, keep marked, `und`.** Maffei says the word is what they call (*vocant*) the Egyptian bishops, but does not name the language.
- ***manciuam vnam* 315.38, keep plain.** It has a Latin ending and a Latin adjective.
- ***cialatones* 315.43, keep plain.** *quos vocant cialatones* has a Latin plural ending, like *caturibus* in earlier books.

**Apply:**
- `n0340.tsv` line 13: `et Scuum,` → `et {und:Scuum},`
- `n0340.tsv` line 14: `et Nibam,` → `et {und:Nibam},`
- `n0340.tsv` line 17: `in Nibam admitti` → `in {und:Nibam} admitti`

**Decision:** 2026-12-23, Nathan: "Accept all three" (books 15, 16, the dedication). Applied the same day.

### 3. Two places where all three later printings have other words: no change

These are changes of wording, like *Præturam* in book 5 (`HUMAN.md` decided 23), and the first since then. Both copies of Florence agree with the read line.

| Place | Florence 1588 (both copies) | Cologne 1589, Venice 1589, Antwerp 1605 (OCR) |
|---|---|---|
| p. 316.8 | *tum duo in primis horrenda fuere naufragia* | *tum duo præsertim horrenda* |
| p. 327.47 | *quorum plerique in iis terris nupserant* | *matrimonio sese illigauerant* |

- **Cologne's page images were looked at on 2026-12-23** (canvases 319 and 331): it prints *tũ duo præsertim horrenda* and *in ijs terris matrimonio sese illigauerant*. Venice and Antwerp are cited from OCR.
- Neither is a printer's slip. *Nubere* is properly said of a woman, and here the subject is Portuguese men, so the second corrects the Latin. The first avoids repeating *in primis*, which stands three lines above (316.5).
- Someone who cared about the Latin made them, and Venice has both, as it has *Præturam*. An author's correction is possible, but nothing I have seen shows it. I have seen these readings only in the OCR, not on the page images, so I cannot say whether Venice has them in the type or on a pasted slip.

**Recommended: the printed text keeps Florence's words.** Phase 2 decides whether the reading text takes the later ones or keeps Florence's with a note, together with *magistratum exercenti* 104.5. The two should be added to
`data/calibration/collation-1588-1589.md` (which now says that *Præturam* is the only such change Venice shares) and to `editions.md`, after a look at the page images of Cologne (canvases 319 and 331) and Venice (596 and 616). I did not write there.

**Apply:** nothing changes in the read lines.

**Decision:** 2026-12-23, Nathan: "Accept all three" (books 15, 16, the dedication). Applied the same day.

### 4. The 104 sections

Florence prints book 16 as one paragraph, so every cut after the first is ours. There was no list of cuts for this book; the one
below is my proposal. The sections run from 60 to 258 words, 109 on average. Every one begins with a capital after a full stop. **Recommended: accept the
104 as listed below.** Once approved, the numbers are fixed. The doubtful ones:

- **314.34 *Eius ope*, keep whole** (258 words, the longest): the Turks shut in, and Fernando de Noronha's victory. There is no capital after a stop inside it. It could be cut at a small letter, 314.39 *neque iis dum*.
- **330.9 *Per hunc modum*, keep whole** (168 words): it could be cut at 330.15 *Melchior, Nicenus*, which leaves 58 words before it.
- **322.7 *Sub hæc*, keep** (60 words, the shortest): the search for gold and Azpilcueta's death, between the battle and the Carijós.
- **313.35 *Ille, triremibus*, 324.48 *Tradidit*, 328.48 *Simul, auri*, 329.3 *Per eosdem* and 331.52 *Per eosdem*** have 62 to 65 words: each is a step of its own.
- **Ignatius's letter to King Claudius** begins inside L16.55, at 324.13 *Domine mi*, after a colon, and ends with the date, inside L16.72. The cuts L16.56–L16.72 divide it by its argument. A cut at *Domine mi* would leave a first piece of about 60 words, and one of about 20 for the greeting.
- **333.39 *Iam in id*, keep whole** (116 words): the inquiry into Xavier's miracles and King John's death, the end of the work. It could be cut at 333.45 *Hæc meditantem*, which leaves about 55 words for the king's death.

**Apply:** `L16-sections.tsv` holds the list (page, row, first words, what); the draft has all 104 cuts. Some rows give only
part of the opening word, because the line ends there (324.15 *Serenissimus Portu-*, 324.48 *Tradi-*, 325.46 *Meri-*, 327.23 *Nos ve-*, 332.5 *Hu-*).
The first line of the book already has its paragraph mark (`par`), so nothing is to be added there.

**Decision:** 2026-12-23, Nathan: "Accept all three" (books 15, 16, the dedication). Applied the same day.

### 5. The printed text

**Recommended: approve it, with items 1–4 as decided** (*approved for now*). Then the corrections go into the read lines, the 22
page files and the cuts are gathered into `read/L16.read.tsv`, and `python -m pipeline orig maffei L16` writes `text/orig/L16.xml`.

**Decision:** 2026-12-23, Nathan: "Accept all three" (books 15, 16, the dedication). Applied the same day.

## The sections

| Section | Starts | First words | What |
|---|---|---|---|
| L16.0 | p. 312 | *HISTORIARVM INDICARVM* | The book's title, with *LIB. SEXTVSDECIMVS.* as printed |
| L16.1 | p. 312.7 | *INTER hosce* | (printed paragraph) Ceylon: the king of Kotte murdered by his nephews, who share the kingdom |
| L16.2 | p. 312.19 | *Queri Madunius,* | Mayadunne turns on his brother; the king is shot by a Portuguese |
| L16.3 | p. 312.33 | *Tum proceres* | The grandson enthroned; Afonso de Noronha sails with 3,000 men, for a treasure too |
| L16.4 | p. 313.8 | *Hac mente* | The treasure dug out of Colombo; Sitawaka burned; an island taken off the Malabar coast |
| L16.5 | p. 313.23 | *Circa idem* | Suleiman sends Piri Bey against Hormuz |
| L16.6 | p. 313.35 | *Ille, triremibus* | Muscat surrenders and is betrayed |
| L16.7 | p. 313.42 | *Eius rei* | Panic at Hormuz; the two Jesuits there |
| L16.8 | p. 313.52 | *At Peribecus* | Piri Bey plunders the empty city and batters the fort |
| L16.9 | p. 314.11 | *Ea edita* | He gives up the siege, plunders Qeshm and goes to Basra |
| L16.10 | p. 314.21 | *At Goam* | Antão de Noronha sent to Hormuz; Piri Bey slips away with two galleys |
| L16.11 | p. 314.34 | *Eius ope* | The Turks shut in; Fernando de Noronha takes or drives off their galleys |
| L16.12 | p. 315.6 | *Fernandum interim,* | The stranded ships refloated; the end of Piri Bey |
| L16.13 | p. 315.15 | *Per idem* | The Paravas in danger: Punicale taken, pressed to give up Christianity |
| L16.14 | p. 315.29 | *Interim Cocini* | Gil Fernandes de Carvalho arms ships at his own cost and wins |
| L16.15 | p. 315.46 | *Sub idipsum* | The Malabar boys tortured by the Turks; Carvalho's reward |
| L16.16 | p. 316.7 | *Eodem Noronia* | Two shipwrecks: Manuel de Sousa Sepúlveda sails from Cochin |
| L16.17 | p. 316.16 | *Sosa cum* | He sails late; the storm off the Cape of Good Hope |
| L16.18 | p. 316.26 | *Sed ne* | Sails, mast and rudder lost; driven to the land |
| L16.19 | p. 316.38 | *Sosa ante* | Sousa and his family reach the shore; the cable breaks |
| L16.20 | p. 316.47 | *Miserando hinc* | The ship goes to pieces |
| L16.21 | p. 317.8 | *Paulatim dein,* | The wreckage; the camp on the beach |
| L16.22 | p. 317.23 | *Tredecim ferme* | They decide for the river of the Holy Spirit; Sousa's speech |
| L16.23 | p. 317.33 | *Simul, eo* | He asks for concord, and care for Leonor and the children |
| L16.24 | p. 317.43 | *Per hunc* | The order of the march; the hard country |
| L16.25 | p. 318.3 | *Mensis inter* | Hunger and thirst; the dying left behind |
| L16.26 | p. 318.15 | *Sosam tamen,* | Leonor's courage; they reach the river without knowing it |
| L16.27 | p. 318.27 | *Percommode cecidit,* | A friendly chief tries to keep them |
| L16.28 | p. 318.40 | *Quinto die* | They cross; two hundred Africans appear |
| L16.29 | p. 319.3 | *Haud spernenda* | The false welcome: trees for shelter outside the village |
| L16.30 | p. 319.16 | *Ille, popularium* | The king's excuses; he asks for their arms |
| L16.31 | p. 319.26 | *Dura omnino* | Sousa gives them up, against Leonor's advice |
| L16.32 | p. 319.37 | *Rex, gemmis,* | Robbed and driven out |
| L16.33 | p. 319.48 | *Eleonora tantum,* | Leonor, stripped, buries herself in the sand; her farewell |
| L16.34 | p. 320.6 | *Mœstum inde* | Her death and the children's; Sousa goes into the forest |
| L16.35 | p. 320.18 | *Hunc exitum,* | The survivors ransomed; Pantaleão de Sá |
| L16.36 | p. 320.26 | *Cæterum tanta* | The next year's fleet: the wreck of the São Bento |
| L16.37 | p. 320.37 | *Mesquita Perestrellius,* | Mesquita Perestrelo's account; twenty-three survivors |
| L16.38 | p. 320.45 | *Sub idem* | Pedro Mascarenhas viceroy; Meale set up at Ponda |
| L16.39 | p. 321.3 | *Goam dein* | His death; Francisco Barreto; Meale's rising fails |
| L16.40 | p. 321.12 | *Prætor interea* | Barreto and the hill of Chaul |
| L16.41 | p. 321.19 | *Sub hæc* | The Adil Shah's army on the mainland near Goa |
| L16.42 | p. 321.27 | *Prætor, conserendæ* | Barreto leaps the river; victory and peace |
| L16.43 | p. 321.39 | *Nec minori* | Brazil at peace; new fathers, Anchieta among them; Piratininga |
| L16.44 | p. 321.50 | *Bello inter* | A woman's advice wins the battle |
| L16.45 | p. 322.7 | *Sub hæc,* | The search for gold; Azpilcueta's death |
| L16.46 | p. 322.13 | *Interea exciti* | The Carijós who came for baptism killed by the Tupiniquins |
| L16.47 | p. 322.28 | *Missus extemplo* | Pedro Correia frees two Castilians; sent to the Carijós with João de Sousa |
| L16.48 | p. 322.39 | *Ab eo* | On the way back; the interpreter's hatred |
| L16.49 | p. 322.49 | *Inde suspectos* | The two killed with arrows |
| L16.50 | p. 323.4 | *Sunt qui* | The author's judgement; what the two had been |
| L16.51 | p. 323.18 | *Cum hæc* | King John's plan to win Ethiopia for Rome |
| L16.52 | p. 323.32 | *Cuius rei* | Hope from King Claudius; thirteen Jesuits chosen |
| L16.53 | p. 323.40 | *Neque vlli,* | João Nunes Barreto made patriarch, with two bishops |
| L16.54 | p. 323.54 | *Neque in* | What the honours meant; public feeling |
| L16.55 | p. 324.8 | *Ignatius vero* | Ignatius offers himself; his letter to Claudius begins |
| L16.56 | p. 324.15 | *Serenissimus Portugaliæ* | The letter: the king of Portugal's request |
| L16.57 | p. 324.25 | *Ego, pro* | The letter: the men chosen |
| L16.58 | p. 324.37 | *Quam ipsam* | The letter: the keys promised to Peter |
| L16.59 | p. 324.48 | *Tradidit, ac* | The letter: the keys given |
| L16.60 | p. 325.2 | *Ac cæteris* | The letter: Peter's power and his successors' |
| L16.61 | p. 325.12 | *Quæ cum* | The letter: true pastors, not from Alexandria |
| L16.62 | p. 325.23 | *Ecclesia namque* | The letter: one Church, and its figures |
| L16.63 | p. 325.36 | *Huiusce vnitatis* | The letter: the creed and the popes |
| L16.64 | p. 325.46 | *Merito igitur,* | The letter: the councils, Chalcedon to Florence |
| L16.65 | p. 326.10 | *Iure igitur* | The letter: what David and Claudius have done |
| L16.66 | p. 326.22 | *Etenim si* | The letter: thanks owed to God |
| L16.67 | p. 326.34 | *Sacerdotes qui* | The letter: the priests who are sent |
| L16.68 | p. 326.42 | *Humanæ quippe* | The letter: their zeal |
| L16.69 | p. 326.50 | *Iam vero,* | The letter: they are to be believed and obeyed |
| L16.70 | p. 327.7 | *Constat ex* | The letter: proofs from Scripture |
| L16.71 | p. 327.16 | *Ex quo* | The letter: no other teaching; the patriarch's good will |
| L16.72 | p. 327.23 | *Nos vero* | The letter: its close and date, Rome 1555 |
| L16.73 | p. 327.32 | *Hæ litteræ,* | The embassy fitted out in Portugal; Diogo Dias sent ahead from Goa |
| L16.74 | p. 327.42 | *Vna missus* | With him Gonçalo Rodrigues; what he is to do |
| L16.75 | p. 327.49 | *Biremibus duabus,* | They reach the king's camp; King John's letter is read |
| L16.76 | p. 328.8 | *Sub hæc* | Claudius confused; he will not leave his fathers' religion |
| L16.77 | p. 328.16 | *Attamen Rhoterigius,* | Rodrigues tries to persuade him |
| L16.78 | p. 328.24 | *At Rhoterigius,* | Rodrigues's book, and the stir it makes |
| L16.79 | p. 328.36 | *At ille,* | The abuna refuses to dispute; the king's last answer |
| L16.80 | p. 328.48 | *Simul, auri* | The gold refused; storm and rescue on the way to Goa |
| L16.81 | p. 329.3 | *Per eosdem* | Ten sent ahead from Portugal; one ship runs aground |
| L16.82 | p. 329.9 | *Eo tutius,* | On the desert island; three fathers stay with the shipwrecked |
| L16.83 | p. 329.21 | *Eorum periculo* | The search fails; all die of hunger |
| L16.84 | p. 329.29 | *Anno insequenti,* | The patriarch at Goa; the council there |
| L16.85 | p. 329.39 | *Verum, ne* | Bishop Andrés de Oviedo goes to Ethiopia |
| L16.86 | p. 329.48 | *Maior dein* | The new king Minas; Oviedo's sufferings and death |
| L16.87 | p. 330.9 | *Per hunc* | The end of the hopes; the patriarch at Goa, Bishop Melchior Carneiro, Antonio de Quadros |
| L16.88 | p. 330.26 | *Verum circa* | Bonfer the Franciscan sets out for Pegu |
| L16.89 | p. 330.37 | *Prorsus ignotæ* | Pegu: the origin of the people, the river, the trade |
| L16.90 | p. 330.49 | *Cæterum ignara* | Their beliefs: the worlds and the gods |
| L16.91 | p. 331.12 | *Qui ex* | Naxac, Scuum and Nibam |
| L16.92 | p. 331.23 | *Accedit ad* | They hear no foreign teaching; Bonfer's three years |
| L16.93 | p. 331.32 | *Vnius æterni* | What he preached |
| L16.94 | p. 331.43 | *Hæc igitur,* | Without success; he goes back to India |
| L16.95 | p. 331.52 | *Per eosdem* | The blasphemous papers at Cochin |
| L16.96 | p. 332.5 | *Huius tam* | The converts from Judaism blamed; the Inquisition at Goa |
| L16.97 | p. 332.14 | *Interea Melchior* | Melchior Nunes in Japan: the king of Bungo's gifts, the hospital |
| L16.98 | p. 332.27 | *At Melchior,* | He cannot win the king; back to India |
| L16.99 | p. 332.39 | *Sextus et* | The death of Ignatius, 1556 |
| L16.100 | p. 332.46 | *Certe ab* | New zeal; the numbers baptized at Goa |
| L16.101 | p. 332.54 | *In iis* | Meale's daughter baptized |
| L16.102 | p. 333.16 | *Iam ex* | The kings of Bacan and Solor |
| L16.103 | p. 333.29 | *Quibus vt* | King John's care for India; Constantino de Bragança named viceroy |
| L16.104 | p. 333.39 | *Iam in* | Xavier's miracles recorded; the death of King John |

## Settled without you

No change to the read lines in any of these. "Both copies" means Rome and Granada.

- **The places the readers most wanted checked, clear in Granada:** *incendiis, cædibus* 313.34 (a comma), *quantum* 313.13 (a damaged *a*), *in aduersum* 316.22 (an *n*), *Rex, gemmis* 319.37, *regni, Pondæ* 320.54, *domitor, et* 323.52, *fuerit, nempe* 325.34, *audisset;* 328.48, *ausus* 328.41, *Manomotapam* 332.3 (as in all three other printings).
- ***Queixomen* 314.16:** a tilde over the last *e* in both copies, so *-em* or *-en*. Written *-en*, as book 8 prints the island's name in full (*ad Queixomen*). Cologne has *Queixomem* (OCR).
- **Misprints that both copies have:** *Vasæo* 317.45 (*Vasco* in Cologne and Antwerp), *in dedecus et / et infamiam* 323.4–5 (*&* twice, at the end of one line and the start of the next; once in the other three), *Socitatis* 323.15, *Ecelesiæ* 323.22, *consuetitudine* 327.34.
- ***Offiranas* 330.41:** *ffi* in both copies, and in the other three printings. Maffei's form, not a misprint.
- ***haud / quaquam* 318.22, *qui / nam* 318.51:** no hyphen in either copy. Written as one word broken (`=`), as the readers have them. ***domi / nus* 324.16:** no hyphen either, only a speck.
- ***tendunt* 319.8:** nothing over the *u* in Granada; the mark in Rome is show-through.
- ***est in iis* 332.24:** nothing between the words in Granada; the mark in Rome is part of a stain.
- **Full stops against the sense, clear in both copies:** *tormenta. queis* 314.6, *exitium. per* 316.32, *excipiunt.* 317.52, *numero tres. Consaluus* 329.17. ***fons.* 319.12** has a few specks above it in Granada and a pale one in Rome: kept as a full stop, not certain. ***quies. perque* 321.42** is a dot in Rome and a ragged one in Granada. The colon *progressos: inuiæ* 317.50 is clear in both.
- ***squalidus, et* 329.10:** a comma in Rome; in Granada only two specks. Rome is followed.
- ***mox, diffisi* 312.35, *grege, bobus* 330.6, *destinati, vitam* 330.23, *annis, inter* 331.28:** commas, with specks of other ink above them in Granada.
- **Stops against two other printings, clear in Granada:** the semicolons 317.5 *aptare;*, 319.45 *gradu;*, 320.5 *contingat;*, 320.44 *negotiatoribus;*, 323.24 *detulerat;*, 325.21 *summo;*, 329.32 *perstare;*, 329.47 *profectus;*, 331.16 *redeunt;*; *applicuit.* 314.19, *vniuersæ,* 323.5, *iij,* 323.35, *ridere:* 331.47;
  and no stop at 315.27 *hosti*, 322.6 *exceptis*, 323.43 *instituto*, 325.32 *vna*, 326.18 *potestate*, 330.5 *pusillo*, 330.37 *aduentum*, 332.5 *habebat*, 332.15 *Lusitanis*.
- **The „ marks:** the same in both copies: 320.3–6 (Leonor's last words), 322.24–26 (the Carijós), and 324.13 to 327.31 for Ignatius's letter, every line of pp. 325 and 326 included. The four on p. 320 stand a little below their lines. The letter's year, *M. D. LV.* 327.32, has none, though it belongs to the letter. Marks seen on the right of pp. 319, 323 and 328 are other pages' print showing through.
- **Numerals:** *VII.* 323.23 and *IV.* 323.35 are small capitals, *IV.* 326.4 larger ones, *iij* 323.35 and *vij.* 327.31 small letters; written so, as in books 13 and 15.
- **Page ends and margin letters:** no catchword was read as text; every page runs on to the next. D–F stand on the left-hand pages, A–C on the right-hand ones, 60 in all and one more with item 1. P. 325 has none and p. 327 only C, in Granada too: the „ marks take their place.
- **Abbreviations written out:** *&*, *-q.*, the tilde for *m* or *n*.
- **Left out:** running heads, catchwords, signatures, ornaments, and the line under the text, *Historiarum Indicarum Finis.* It closes the whole work, where the other books have *Libri … Finis.*; it is left out as those were.

## Likely misprints kept in the printed text (for phase 2)

- *Vasæo* 317.45 for *Vasco*; *et / et infamiam* 323.4–5 for one *et*; *Socitatis* 323.15 for *Societatis*; *Ecelesiæ* 323.22 for *Ecclesiæ*; *consuetitudine* 327.34 for *consuetudine*; *ê vestigio* 319.53 for *è* (item 1)
- *perquamliberaliter* 327.34–36, printed as one word
- *Zeilanam* 328.50 beside *Ceilanios* 312.8; *Abassini* and *Aethiopia* for the same country: Maffei's own variation
- *tormenta. queis* 314.6, *exitium. per* 316.32, *numero tres. Consaluus* 329.17: full stops inside a sentence. *progressos: inuiæ* 317.50, *fieret: nouis* 323.12: colons inside one
- *legatio, et, si quid* 329.40 and *et, quod ab* 317.12: a comma after *et*
- æ for œ: *cæptæ* 315.9, *cæpti* 318.4 and 330.5, *cæptus* 321.8, *cæptum* 332.12, *cæptis* 332.47
- u for v at the start of a word: *utcunque* 317.43, *uociferatione* 320.14, *uiginti* 320.22, *ut dixi* 327.32
- *præsto fore dixit è suis, qui … exciperet* 328.46–47: no word for "someone", as printed
- Semicolons that cut a sentence in two, all through the book, as in books 10 to 15

## Wording: smaller differences in the other printings

Apart from item 3 and the misprints above, these differ in the OCR of one or two printings. **No decision needed now**; Florence gives good sense in all of them.

- p. 318.41 *leucas … trecentas*: *trecentos* in Cologne and Antwerp
- p. 322.28 *Tupinaquinos*: *Tubinaquinos* in Cologne and Antwerp, which have *Tupinaquinis* at 322.21 as Florence does
- p. 329.38 *seiunctę à Catholico*: *è* in Cologne and Antwerp
- p. 313.54 *diripiendi*: *deripiendi* in Antwerp
- p. 316.47 *demittunt*: *dimittunt* in Antwerp
- p. 317.33 *temporaria*: *temporalia* in Antwerp
- p. 319.40 *exegit*: *exigit* in Venice
- p. 326.10 *traditam*: *traditum* in Venice
- p. 327.47 *spiritalem*: *spiritualem* in Venice
- p. 328.24 *acerbe*: *acerba* in Venice (may be the OCR)
- p. 333.11 *D. Pauli*: written out, *Diui*, in Cologne and Antwerp

## Unverified

- **The Granada pages were gone through by eye once**, not letter by letter against the Rome copy, and the two copies were not otherwise compared for changes made in the press. A small slip in a stop is the likeliest thing to have been missed; the full stops before small letters were looked at in passing only. The phase 2 proofread should use both copies.
- The least certain readings are *spem;* 332.38 (item 1), *fons.* 319.12 and *quies.* 321.42.
- The other printings are cited from OCR, not from their page images, item 3 included. That OCR prints ſ as f and loses tildes, so it is no evidence for either. Accents, hooked e and *ii* / *ij* were not compared with them. The script could compare the stops with all three printings only where it matched the words.
- The „ marks were compared by eye from the page strips, not counted singly on every line of pp. 324–327.
- The modern names in the section list (Mayadunne, Kotte, Piri Bey, Qeshm, Sepúlveda, Carijós, Minas, Bonfer, Bacan and the rest) are from general knowledge, for orientation only.
