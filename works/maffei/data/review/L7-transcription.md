# Book 7: the printed text, for approval (gate 1)

*Prepared 2026-12-22. All six items accepted and applied the same day: `text/orig/L7.xml` is the approved text. As prepared: the draft, `data/review/L7-orig.xml`, is built from the read lines as they stand, with the section cuts of
item 5, and passes the TEI check; it does not have the corrections of items 1–5. A trial build with them also passes.
The eight places of items 1–3 were checked a second time on enlarged crops of both copies: all eight hold.*

**Six decisions.** Item 1 is four small corrections to the read lines, item 2 three stops that are hard to see, item 3 one word printed as two,
item 4 the marking of *Molana*, item 5 the sections, item 6 the text itself. "Accept as recommended" covers all six.

**What was read.** Florence 1588, pp. 123–143 (archive.org images 133–153, the "Rome copy"): 21 pages, none missing, 1,003 printed
lines, 61 margin letters in order, one printed paragraph, no marginal notes, five lines with quotation marks („) in the margin (pp. 139–140), and one word
marked as foreign in three places (item 4). The readers recorded 530 doubts, most of them routine. For this summary I read the whole book for sense, compared its
words and its stops by script with the OCR of Cologne 1589, Venice 1589 and Antwerp 1605, and went through all 21 pages by eye in the
**Granada copy** of the same edition. I then looked at enlarged crops of the 186 full stops before a small letter or *&*, the 150 words
read with an accent or a hooked e, the 165 words with *ii* or *ij*, and about 90 other doubtful places, the hardest of them in both copies side by side.

Places are given as page and row of the read file. All Apply lines are for `works/maffei/data/witnesses/read/L7/`; each was
checked to match exactly once, in the line named. On acceptance the matching notes in the `.doubts.tsv` files should be
updated too.

## For your decision

### 1. Three stops and a hooked e misread

**Recommended: accept all four.**

| Place | Read line | Granada copy | Rome copy | Other printings (OCR) |
|---|---|---|---|---|
| p. 125.3 | *abducendi, concione* | a round full stop | a full stop too, on a second look | full stop in all three |
| p. 127.15 | *nę Goa quidem* | *ne*, nothing under the e | a dark mark under the e, not joined to it; it looks like ink from the other side | not compared |
| p. 128.50 | *aditu. penuria* | a comma, its tail clear | a dot, the tail lost in the blur | comma in all three |
| p. 135.46 | *vnum. ipsaque* | a comma, its tail clear | a dot, the tail lost in the blur | comma in all three |

**Apply:**
- `n0135.tsv` line 3: `abducendi, concione` → `abducendi. concione`
- `n0137.tsv` line 15: `nę Goa` → `ne Goa`
- `n0138.tsv` line 50: `aditu. penuria` → `aditu, penuria`
- `n0145.tsv` line 46: `vnum. ipsaque` → `vnum, ipsaque`

**Decision:** 2026-12-22, Nathan: "Accept book 7". Applied the same day.

### 2. Three stops that are hard to see

These are less certain than item 1.

| Place | Read line | Granada copy | Rome copy | Other printings (OCR) |
|---|---|---|---|---|
| p. 135.51 | *Sudamicinus perterritos* | a mark after the name: a slanted head with specks where a tail would be | a small dot in the same place, which the reader took for a speck | comma in Cologne and Antwerp, none in Venice |
| p. 135.53 | *adeptus est. elato pugione* | a slanted head with specks beside it, unlike the round points of the same lines (*eiiciunt.*, *confodit.*) | a dot, blurred | comma in all three |
| p. 137.45 | *iaculantibus adeo* | a plain dot, with no tail | a dark smudge with a dot in it, which the reader took for ink from the other side | comma in all three |

**Recommended: a comma in the first two, a full stop in the third.** In the first two the shape in Granada and the sense both suggest a comma with a worn tail, and on this same
page Rome shows a dot where Granada has a clear comma (135.46). A slanted head does not prove it, though: *adegerat.* 134.23 is slanted too, and the other printings have a full stop there.
In the third the sense wants a comma, but no tail is to be seen in either copy, so the printed text should have the stop that is there; the reading text will
have the comma. The alternatives are to leave 135.53 as read, and to print a comma at 137.45.

**Apply:**
- `n0145.tsv` line 51: `Sudamicinus perterritos` → `Sudamicinus, perterritos`
- `n0145.tsv` line 53: `est. elato` → `est, elato`
- `n0147.tsv` line 45: `iaculantibus adeo` → `iaculantibus. adeo`

**Decision:** 2026-12-22, Nathan: "Accept book 7". Applied the same day.

### 3. p. 139.14 *vtpote*, printed as two words

Both copies have a clear space, *vt pote*, nearly as wide as the spaces between words in that line. At 140.45 the same word is printed closed up. The printed text keeps the page's word
division. **Recommended: *vt pote* here, *vtpote* at 140.45 as it is.** The alternative is to take the space for a loose line and keep
*vtpote*. The reading text has one word either way.

**Apply:**
- `n0149.tsv` line 14: `vtpote Christi` → `vt pote Christi`

**Decision:** 2026-12-22, Nathan: "Accept book 7". Applied the same day.

### 4. *Molana*: a name or a foreign word?

The word comes three times (140.14, 140.19, 142.34), without a Latin ending, and the reader marked it `und` (language not known). It is the
title *mawlana*, "our master" (general knowledge; I looked up no source), but Maffei does not give it as a foreign word. He gives it as the man's name:
*Califa seu antistes, nomine Molana*, "a caliph or priest, Molana by name". Decided 4 marks a bare native word given as the word of another
language, like *Mir*; other names without a Latin ending in this book, such as *Geinal* and *Cides Mercar*, are not marked. **Recommended: take the mark
off all three.** The alternative is to keep `und`, on the ground that the word is really a title. The words on the page are the same either way; the mark would set it in italic, with no macrons.

These are also unmarked, as read: *Tengam Narlemue*, *cocum*, *cairum* (136.22–28), *carauela*, *dromonem* (137.24–25), *Pentecosten* (127.42), *Raulinum*, *Samibeleganum* (133.35), *Pagodem*
(131.8), *lanciaras*, *Califa*, *Raia*. All but *Tengam Narlemue* and *Raia* are inflected as Latin. *Tengam Narlemue* is the closest call: Maffei gives it as the Indians' word (*Tengam Narlemue Indi … dixere*). I left it because
it reads most simply as *Tengam Narlemve*, "tenga or narle" with the enclitic *-ve*: both words then have a Latin accusative ending, like *cocum* after them. If you would rather mark it, say so and I will add an Apply line.

**Apply:**
- `n0150.tsv` line 14: `{und:Molana}` → `Molana`
- `n0150.tsv` line 19: `{und:Molana}` → `Molana`
- `n0152.tsv` line 34: `{und:Molana}` → `Molana`

**Decision:** 2026-12-22, Nathan: "Accept book 7". Applied the same day.

### 5. The 73 sections

Florence prints book 7 as one paragraph, so every cut after the first is ours. There was no list of cuts for this book; the one
below is my proposal. The sections run from 82 to 220 words, 145 on average. All but two begin with a capital after a full stop. **Recommended: accept the
73 as listed below.** Once approved, the numbers are fixed. The doubtful ones:

- **126.54 *siquidem* and 136.34 *interior autem*, keep the cuts**, though each starts with a small letter after a full stop. The first is where Soares comes back to Aden;
  without it Zeila and Aden make one section of 259 words. The second divides the long account of the coconut (249 words), which has no capital inside it.
- **138.13, keep the cut** (82 words): the second loss of the same ship's crew. Joined to the section before it would make 251.
- **141.10, 135.19, 134.29 and 127.29, keep the cuts** (91, 93, 97 and 99 words): each is a step of its own in the story, and joining it to a neighbour gives over 200 words.
- **131.7, 135.43 and 125.34, keep whole** (220, 218 and 216 words): each is one action told through.

**Apply:** `L7-sections.tsv` holds the list (page, row, first words, what); the draft has all 73 cuts. Eight rows give only
part of the opening, because the line ends there (126.25 *Ergo*, 126.41 *Inter*, 126.54 *siquidem*, 127.39 *Tum ve-*, 128.26 *Fernan-*, 128.36 *Hisce addu-*, 137.36 *Accen-*, 140.38 *Sa-*). The first line of the book also lacks the paragraph mark that the other books have:
- `n0133.tsv` line 7, last column (mark): empty → `par`

**Decision:** 2026-12-22, Nathan: "Accept book 7". Applied the same day.

### 6. The printed text

**Recommended: approve it, with items 1–5 as decided** (*approved for now*). Then the corrections go into the read lines, the 21
page files and the cuts are gathered into `read/L7.read.tsv`, and `python -m pipeline orig maffei L7` writes `text/orig/L7.xml`.

**Decision:** 2026-12-22, Nathan: "Accept book 7". Applied the same day.

## The sections

| Section | Starts | First words | What |
|---|---|---|---|
| L7.0 | p. 123 | *HISTORIARVM INDICARVM* | The book's title |
| L7.1 | p. 123.7 | *INTEREA Sultanus* | (printed paragraph) The Sultan Campson rebuilds his fleet; Hocen, in disgrace, looks to fortify Gidda |
| L7.2 | p. 123.24 | *Eo animaduerso* | Hocen raises money for the walls and writes to Campson |
| L7.3 | p. 124.5 | *Ea satisfactione,* | Gidda is walled; the fleet at Suez is manned under Solimanus of Mitylene |
| L7.4 | p. 124.17 | *Erant tum* | Both sides want Aden; Solimanus attacks it |
| L7.5 | p. 124.32 | *Igitur admotis* | The assault on Aden fails; a fort begun at Camaran; Solimanus takes Zebit; news of Campson's end |
| L7.6 | p. 124.52 | *Hocenus, qui* | Hocen turns the crews against Solimanus, and they leave for Gidda |
| L7.7 | p. 125.18 | *Id vbi* | Solimanus is let into Gidda on terms; he drowns Hocen and goes over to Selim |
| L7.8 | p. 125.34 | *At Emmanuel,* | King Manuel's orders; Soares sails with 37 ships; Aden offers its keys and he puts it off |
| L7.9 | p. 126.3 | *At Amirianus,* | Aden rebuilds; storm at Camaran; news from Gidda |
| L7.10 | p. 126.15 | *Hoc nuntio* | Soares before Gidda |
| L7.11 | p. 126.25 | *Ergo, ne* | He leaves without a fight; sickness and hunger at Camaran; a boat lost by treachery |
| L7.12 | p. 126.41 | *Inter hasce* | Zeila sacked and burned |
| L7.13 | p. 126.54 | *siquidem ab* | Aden now shut against him; he goes back to India |
| L7.14 | p. 127.14 | *Per eosdem* | Trouble at Goa: the prefect's old feud with Caldeira, who flees to Ponda |
| L7.15 | p. 127.29 | *Ea re* | Gomes murders Caldeira and is killed by Ancostan |
| L7.16 | p. 127.39 | *Tum vero* | The prefect's secret attack on Ponda is prepared |
| L7.17 | p. 127.51 | *Campum, in* | The pass left unguarded; the enemy roused; they turn and attack |
| L7.18 | p. 128.12 | *Vix primam* | The Portuguese are routed; Machado's death |
| L7.19 | p. 128.26 | *Fernandus, inter* | Mourning at Goa; the Idalcan decides on war |
| L7.20 | p. 128.36 | *Hisce adductus* | Zufolarin besieges the island of Goa |
| L7.21 | p. 128.49 | *Ita, præciso* | Famine, relief and peace |
| L7.22 | p. 129.9 | *Eodem fere* | Malacca: the misrule of Jorge de Brito |
| L7.23 | p. 129.28 | *Cum in* | The quarrel over the command of the fortress |
| L7.24 | p. 129.45 | *Hoc certamine* | Pacheco seized by a trick at the church door |
| L7.25 | p. 130.8 | *Ea res* | Alodin's captain Ciribiges camps on the river Muar |
| L7.26 | p. 130.19 | *Harum rerum* | Help from Goa and China; Coelho's embassy to Siam |
| L7.27 | p. 130.33 | *Ita Coelius,* | Coelho cast ashore at Pan; its king becomes tributary |
| L7.28 | p. 130.48 | *Inter hæc,* | Alodin's feigned peace; Meneses and Andrade go off to Goa |
| L7.29 | p. 131.7 | *At Alodinus* | Malacca attacked; a Javanese deserter helps take the enemy's camp |
| L7.30 | p. 131.29 | *Dum in* | Soares sails to Ceylon |
| L7.31 | p. 131.44 | *E Brachmanum* | The king of Colombo agrees, then turns against the Portuguese |
| L7.32 | p. 132.9 | *Soario ad* | Soares lands and storms the works |
| L7.33 | p. 132.22 | *Ab ea* | A fort begun; Colombo pays tribute |
| L7.34 | p. 132.42 | *His maxime* | The fort finished; Soares hands over to Sequeira, who sails from Lisbon |
| L7.35 | p. 133.3 | *Magnitudinis vastæ* | The great fish that drove its beak through a ship |
| L7.36 | p. 133.14 | *At Sequeria,* | Baticala brought back to obedience; Correa at Martaban; the king of Pegu's answer |
| L7.37 | p. 133.35 | *Vt Martabanum* | The treaty and the oath of the Pegu priests |
| L7.38 | p. 133.50 | *Dissimiles animorum* | Correa's false book and *Vanitas vanitatum* |
| L7.39 | p. 134.14 | *Sancito in* | Malacca relieved; Alodin's defences on the river |
| L7.40 | p. 134.29 | *His rebus* | The Portuguese clear the river |
| L7.41 | p. 134.39 | *Vt in* | Alodin beaten at Pago; he goes back to Bintan |
| L7.42 | p. 135.3 | *Interea, vicini* | Wrongs done by Pacem and Achin; Manuel Pacheco's ship |
| L7.43 | p. 135.19 | *Forte ita* | The water party of five on the Iacaparin |
| L7.44 | p. 135.30 | *Ea dum* | Three boats against one; they turn on the enemy |
| L7.45 | p. 135.43 | *Hoc ergo* | The boat taken; Pacem asks for peace |
| L7.46 | p. 136.11 | *Hoc rerum* | The Maldives; their palm |
| L7.47 | p. 136.22 | *Prima dos,* | The coconut and its fibre |
| L7.48 | p. 136.34 | *interior autem* | Shell, flesh, oil, wine and leaves |
| L7.49 | p. 136.45 | *Denique, vna* | A ship made and laden from one tree; cloth and cowries |
| L7.50 | p. 137.5 | *Insularum omnium* | The king of the Maldives; Gomes's fort and his death |
| L7.51 | p. 137.21 | *Nec leuiores* | A ship and a caravel lost to the Dabul boats; Sousa's raid on Calacin |
| L7.52 | p. 137.36 | *Accensis vtrinque* | The fight on the shore; Sousa gets away |
| L7.53 | p. 137.49 | *Eodem fere* | Albuquerque's scattered fleet; men killed at Matua |
| L7.54 | p. 138.13 | *Ac ne* | The ship wrecked off Quiloa; Albuquerque winters at Mozambique |
| L7.55 | p. 138.22 | *Circa idem* | Sequeira's Arabian expedition; the old woman at Meten |
| L7.56 | p. 138.35 | *Anum indicem* | The flagship wrecked; the north wind stops the war |
| L7.57 | p. 138.45 | *Itaque omisso* | The Abyssinian king; the envoys Matthew and Lima |
| L7.58 | p. 139.3 | *Simul etiam* | The island of Mazua |
| L7.59 | p. 139.13 | *Interea ab* | Matthew welcomed at Arquico; the monks and their old prophecy |
| L7.60 | p. 139.30 | *Eius vaticinationis* | Joy at the meeting of the two Churches; arranging to meet the Barnagais |
| L7.61 | p. 139.48 | *Primus congressus* | The treaty sworn on the Cross |
| L7.62 | p. 140.7 | *Post hæc,* | Lima sent to the king; Molana and the boy prince of Pacem; Sequeira winters at Ormuz |
| L7.63 | p. 140.27 | *Dum hæc* | War brewing between the Idalcan and Crisnarao |
| L7.64 | p. 140.38 | *Saracenus erat* | Cides Mercar and the horse money |
| L7.65 | p. 140.52 | *Crisnaraus interea,* | Raciol taken; the Idalcan's defeat |
| L7.66 | p. 141.10 | *Ad eius* | The Gini rise; the governor of the Concan |
| L7.67 | p. 141.19 | *Omnia circumspectanti,* | His offer to Goa, and Mello's decision |
| L7.68 | p. 141.33 | *At Idalcanis* | The stolen money; how each was punished |
| L7.69 | p. 141.49 | *Per eosdem* | The sea monster under the ship |
| L7.70 | p. 142.7 | *Ad spectaculum* | Terror and counsel on board; the priest's prayers send it off |
| L7.71 | p. 142.24 | *Circa idem* | Geinal killed; the boy made king of Pacem |
| L7.72 | p. 142.38 | *Quæ ne* | Jorge de Brito killed at Achin; the ships gather against Bintan |
| L7.73 | p. 142.50 | *Is nuper* | Bintan and its defences; the attack fails and the captains part |

## Settled without you

No change to the read lines in any of these. "Both copies" means Rome and Granada.

- **Known points you may meet in the file:** *Ceilifo* 126.35 has a clear crossbar, so f and not ſ, in both copies; *Ceilifanorum* 126.39 is clear in Granada. *fossam à portu vastum ad mare* 132.24
  is so printed in Granada. *cæpit* 126.33 and 129.14 have æ in Granada (see the misprints).
- **The „ marks:** at the start of 139.52, 139.53, 139.54, 140.3 and 140.4, beside the oath *Quam, inquit, pacem …* to *effigiem.* Each is printed a little below its line. They are recorded as the mark
  `quote`, as `docs/tei.md` settles; the oath itself ends in the middle of 140.4.
- **Words faint or broken in Rome, checked in Granada.** Clear there: *ac* 134.33, *Iacaparini* 135.21, *senis* 139.47.
  Broken there too, in the same letter, and read by what remains and the sense: *Giddam* 123.28, *Campsonis* 123.34, *copia* 126.53, *crudelitatis* 129.22, *documenta* 129.23, *desidera-* 132.21, *iungendam* 132.30, *firmo* 134.32, *careotas* 136.18,
  *quadringenti* 137.34, *scopulum* 138.38, *statione* 138.43, *necessario* 140.43, *pœnas* 141.48.
- **Full stops before a small letter or *&*:** all 186 hold except 128.50, 135.46 (item 1) and 135.53 (item 2).
- ***ii* and *ij*:** all as read. Florence mixes them, even in one line (*iis copijs* 139.47).
- **Accents and hooked e:** all as read except 127.15 (item 1). The accents of *à congressu* 126.25, *è* 128.23, *è Sinis* 130.23 and *à Pago* 142.51 are worn to a dot; read as graves like the rest.
- **Stops the readers doubted, kept after a look at Granada:** *fecerint,* 123.35, *esse.* 123.37, *potiri:* 124.22, *id,* 125.7, *laborioso,* 125.13, *populisque,* 125.33, *pręsidium,* 125.48, *regio:* 126.21, *Prætor,* 127.9,
  *data;* 129.4, *delatus,* 129.6, *bæ,* 129.48, *præsagiens,* 134.19, *instituerant,* and *egressos,* 135.18, *multo,* 136.52, *stabiliendam,* 137.8, *fuit,* 139.35, *præoptabat,* 139.37, *epistolis;* 140.54, *amisit.* 141.43, *præferenda,* 141.45, *incurritur,* 141.53.
- **Commas that look like points in Granada but have a tail in Rome:** *Barrium,* 141.44, *Sequeria,* 138.22, *domino,* 143.3. *Barrium* is the clearest case of the two copies disagreeing: worn type, not a different setting, as far as I can tell.
- **Semicolons where the other printings have a comma** (about fifteen places, such as *est;* 134.43, *castra;* 142.26): a semicolon in Granada in each.
- **Page ends:** no catchword was read as text; every page runs on to the next. The margin letters run A–C on the right-hand pages and D–F on the left-hand ones, none missing; the last page has only A.
- **Abbreviations written out:** *&*, *-q.* (once *-q;*, *extorriq;* 142.25), *neq.*, *atq.*, the tilde for *m* or *n*.
- **Left out:** running heads, catchwords, signatures, ornaments.

## Likely misprints kept in the printed text (for phase 2)

Read in the Rome copy by the readers and in Granada by me.

- æ or ę for œ: *cępta* 124.33, *cæpta* 125.12, *cæpit* 126.33, 129.14, *cæperunt* 126.36, *cæptum* 128.50, *cæperat* 131.15, *cęptum* 134.42–43, 142.38, *cæpti* 137.44, *cætu* 139.31. Forms of *cæpi* are so regular that this is the
  book's spelling rather than a slip. *cælestis* 141.48 stands against *cœlestium* 142.17.
- u for v at the start of a word: *uim* 131.48
- *suppellex* 137.33 (*supellex*)
- No stop where one is wanted: **p. 138.38 *traiecit ibi dum***, with a wide empty space in both copies and a full stop in the other three printings, so a point that did not print; p. 127.22 *vicusque abest*; p. 140.13 *dies quibus*
- Punctuation against the sense: p. 124.36 *exponit. perque*; p. 125.7 *in id, consulto*; p. 126.42 *transacta. et*; p. 128.32 *recuperandæ. quippe*; p. 130.53 *ignorabat, Neque* (a comma in both copies, a full stop in the
  other three); p. 131.14 *antea, loco*; p. 131.54 *pelli se; toto*; p. 134.12 *ethnicisque; esse*; p. 134.50 *centum. quorum*; p. 136.17 *omnibus: vna*; p. 136.47 *ramos; in*; p. 137.6 *Regis. quicum*; and p. 137.45 *iaculantibus. adeo*, if item 2 is accepted

## Wording: nothing like *Præturam* in this book

The script found no change of wording that Venice shares with Cologne. Two small differences are new; both are in the OCR of Cologne and Antwerp only, and Venice agrees with
Florence. **No decision needed now.**

- p. 131.4 *ad firmam stabilemque concordiam*: *firmum* in Cologne and Antwerp, which is wrong with *concordiam*
- p. 136.44 *in vestis formam*: *vestes* in Cologne and Antwerp

The two known ones are confirmed in Granada: *multa indigna* 138.53 and *in deditionem* 141.8 (`data/calibration/collation-1588-1589.md`). *Colos* 133.45 is clear in Granada, and here the other printings do not differ; it is
the old form of *color*, as at 116.27.

## Unverified

- **Item 2** is the least certain part. The page images of the other printings were not looked at, and only another copy of Florence could show the tails.
- **p. 127.44 *fratrem,***: both copies have a dot above the comma and a stray curved stroke before it, so a semicolon is possible. **p. 125.50 *compendio,***: Granada has a small dot above the comma, Rome none. **p. 141.35 *tradidit.***: Granada has specks
  around the point and a stroke under it that could belong to the line below; a semicolon is possible, but *Dein* follows with a capital. All three kept as read.
- The reading in Granada was one pass by eye. Several pages are speckled there with ink from the other side, so a small slip in a stop is the likeliest thing to have been missed. The phase 2
  proofread should use both copies.
- The other printings are cited from OCR, not from their page images. That OCR often prints ſ as f and loses tildes, so it is no evidence for either. Accents, hooked e and *ii* / *ij* were not compared with them.
- The modern names in the section list (Soares, Sequeira, Caldeira, Brito and the rest) are from general knowledge, for orientation only.
