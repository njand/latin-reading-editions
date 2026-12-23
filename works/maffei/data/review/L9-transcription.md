# Book 9: the printed text, for approval (gate 1)

*Prepared 2026-12-23. All four items accepted and applied 2026-12-23: `text/orig/L9.xml` is the approved text. As prepared: the draft, `data/review/L9-orig.xml`, is built from the read lines as they stand, with the section cuts of
item 3, and passes the TEI check; it does not have the corrections of item 1. A trial build with them also passes.
The places of items 1–2 were checked a second time on enlarged crops of both copies: 185.16 was changed from a colon to a full stop, the rest hold.*

**Four decisions.** Item 1 is three corrections to the read lines, item 2 two places where the copies of Florence do not look the same (no change recommended),
item 3 the sections, item 4 the text itself. "Accept as recommended" covers all four.

**What was read.** Florence 1588, pp. 169–186 (archive.org images 179–196, the "Rome copy"): 18 pages, none missing, 855 printed
lines, 52 margin letters, one printed paragraph, no marginal notes, no quotation marks („) in the margin, and no words marked as foreign.
The readers recorded 513 doubts, most of them routine. For this summary I read the whole book for sense, compared its
words and its stops by script with the OCR of Cologne 1589, Venice 1589 and Antwerp 1605, and went through all 18 pages by eye in the
**Granada copy** of the same edition. I then looked at enlarged Granada crops of the 121 full stops before a small letter or *&*, the 159 words
read with an accent or a hooked e, the 142 words with *ii* or *ij*, and about 50 other doubtful places, those in both copies side by side.

Places are given as page and row of the read file. All Apply lines are for `works/maffei/data/witnesses/read/L9/`; each was
checked to match exactly once, in the line named. On acceptance the matching notes in the `.doubts.tsv` files should be
updated too.

## For your decision

### 1. Two stops and a turned letter

**Recommended: accept all three.**

| Place | Read line | Granada copy | Rome copy | Other printings (OCR) |
|---|---|---|---|---|
| p. 169.21 | *amantior, eò* | a clear semicolon | the same; the reader took the upper dot for a speck | semicolon in Venice and Antwerp |
| p. 185.16 | *Nec mora; nouus* | a round full stop; the mark above it is small, ragged and slanted, unlike the round upper dot of *adegit:* one line above | a dark full stop, with faint grey marks above and below it | full stop in Cologne and Venice, comma in Antwerp |
| p. 185.40 | *insidiis* | *iusidiis*: the letter is open at the top, with a serif on each stem, unlike the *n* of *festinatione* in the same line; ink from the back of the leaf covers its foot | *iusidiis*, open at the top and closed at the foot | *insidiis* in all three |

At 185.16 the marks above and below the stop are ink from the back of the leaf: laid over in mirror image, a *p* of *populatus* on p. 186 falls there, with the foot of the word's other *p* to the left under *mora*, at the same distance. *iusidiis* is a turned letter. The printed text keeps it, and the reading
text will have *insidiis* whatever you decide. The alternative is to leave *insidiis*, since the reader himself could not rule the turned letter out.

**Apply:**
- `n0179.tsv` line 21: `amantior, eò` → `amantior; eò`
- `n0195.tsv` line 16: `Nec mora; nouus` → `Nec mora. nouus`
- `n0195.tsv` line 40: `insidiis` → `iusidiis`

**Decision:** 2026-12-23, Nathan: "Accept both". Applied the same day.

### 2. Two places where the copies differ

| Place | Read line | Granada copy | Rome copy | Other printings (OCR) |
|---|---|---|---|---|
| p. 169.33 | *resignato palam Codicillo* | a small letter, quite clear: *codicillo* | a capital, quite clear: *Codicillo* | capital in all three |
| p. 177.36 | *placuisset; extemplo* | a comma, with nothing above it, though the upper dot of *nosset;* one line above is clear | a semicolon with a faint upper dot | semicolon in all three |

**Recommended: keep both as read.** *Codicillo* was most likely changed while the sheets were being printed; two scans cannot show which came first. The word has a small letter everywhere else in the book, but the capital is in our base scan and in all
three later printings. In *placuisset;* the likeliest reason is an upper dot that took no ink in the Granada copy. The alternative is to follow Granada in either: *codicillo*, or *placuisset,*.

**Apply:** nothing, if you accept.

**Decision:** 2026-12-23, Nathan: "Accept both". Applied the same day.

### 3. The 59 sections

Florence prints book 9 as one paragraph, so every cut after the first is ours. There was no list of cuts for this book; the one
below is my proposal. The sections run from 93 to 216 words, 152 on average. All but one begin with a capital after a full stop. **Recommended: accept the
59 as listed below.** Once approved, the numbers are fixed. The doubtful ones:

- **174.13 *ipse cum cæteris*, keep the cut**, though it starts with a small letter after a full stop. The orders end there and the night march begins. Without it the section would have 257 words.
- **171.11, keep whole** (210 words): it is all one speech, Deça's. It could be cut at 171.17 *Quid opus*, but that leaves 63 words before it.
- **183.35, keep whole** (216 words): Sampaio's fleet, his buildings and his handing over are one account of his last months. A cut at 183.43 *Inde ad ædificia* would leave 77 words.
- **Four sections have 93 to 98 words** (170.21, 170.44, 173.8, 184.38). Each is a step of its own in the story.

**Apply:** `L9-sections.tsv` holds the list (page, row, first words, what); the draft has all 59 cuts. Three rows give only
part of the opening, because the line ends there (170.6 *Profe-*, 173.17 *Tum ve-*, 176.7 *Hisce actio-*).
The first line of the book already has its paragraph mark (`par`), so nothing is to be added there.

**Decision:** 2026-12-23, Nathan: "Accept both". Applied the same day.

### 4. The printed text

**Recommended: approve it, with items 1–3 as decided** (*approved for now*). Then the corrections go into the read lines, the 18
page files and the cuts are gathered into `read/L9.read.tsv`, and `python -m pipeline orig maffei L9` writes `text/orig/L9.xml`.

**Decision:** 2026-12-23, Nathan: "Accept both". Applied the same day.

## The sections

| Section | Starts | First words | What |
|---|---|---|---|
| L9.0 | p. 169 | *HISTORIARVM INDICARVM* | The book's title |
| L9.1 | p. 169.7 | *HENRICO Menesio* | (printed paragraph) Henrique de Meneses is dead; the letter names Mascarenhas, who is far off in Malacca; Mexia wants the third letter opened |
| L9.2 | p. 169.29 | *Cum hisce* | The compromise: Vaz de Sampaio governs until Mascarenhas comes |
| L9.3 | p. 170.6 | *Profectus Cocino,* | The Muslim fleet in the river of Bacanor and its defences |
| L9.4 | p. 170.21 | *Hæc, Prætor,* | Sampaio's attack by river |
| L9.5 | p. 170.31 | *Sed postquam* | The enemy beaten, the depot and the ships burned |
| L9.6 | p. 170.44 | *Ab ea* | Dabul gives in; return to Goa |
| L9.7 | p. 170.52 | *Inter hęc,* | King John's new letters; Mexia moves to have them opened |
| L9.8 | p. 171.11 | *Inter cæteros,* | Deça speaks against opening the letters |
| L9.9 | p. 171.32 | *Maiori et* | The King had sent Annius to take the letters back, but he is shipwrecked; Mexia has his way, and Sampaio is named |
| L9.10 | p. 171.50 | *Interea de* | Malacca greets Mascarenhas as governor; a storm drives him back; he gets ready to attack Bintan |
| L9.11 | p. 172.16 | *Alodinus ad* | Alodin's defences; Coelho scouts the harbour |
| L9.12 | p. 172.28 | *Hisce rebus* | The plan: Serrano's ship against the bridge; clearing the entrance |
| L9.13 | p. 172.44 | *Ea re* | Coelho routs the Pahang fleet |
| L9.14 | p. 173.8 | *Inter hæc,* | Serrano's ship works its way to the bridge |
| L9.15 | p. 173.17 | *Tum vero* | Alodin has the cables cut, then sends Laqueximena; the ship boarded |
| L9.16 | p. 173.35 | *Cum in* | Mascarenhas comes to the rescue |
| L9.17 | p. 173.50 | *Mascarenias, per* | He decides on a night attack by the marsh |
| L9.18 | p. 174.13 | *ipse cum* | The night march; the signal |
| L9.19 | p. 174.22 | *Dum simulato* | The town taken; Alodin's flight and death |
| L9.20 | p. 174.34 | *Lusitani interea,* | The booty; Bintan given back to its old ruler |
| L9.21 | p. 174.45 | *Per eosdem* | Sunda: its ruler offers a site for a fort; Sá is sent too late |
| L9.22 | p. 175.10 | *Cæterum capti* | Joy at Bintan's fall; Mascarenhas sails for India and is driven off at Cochin |
| L9.23 | p. 175.27 | *Perculit grauiter* | He holds back, and goes on to Goa with one small boat |
| L9.24 | p. 175.37 | *Vixdum eo* | Sampaio's fears; the ships sent to stop him |
| L9.25 | p. 175.48 | *Nil recusatum* | Mascarenhas stopped and put in chains |
| L9.26 | p. 176.7 | *Hisce actionibus,* | Sampaio's excuse; the jailings make it worse; the Portuguese split in two |
| L9.27 | p. 176.27 | *Hic è* | Friends grieve, enemies look on; Calicut arms |
| L9.28 | p. 176.40 | *Neque fefellissent* | Sampaio agrees to arbitration, and the arbiters find for him |
| L9.29 | p. 176.54 | *Sed non* | The King later reverses the judgment; Sampaio pardons his opponents and sends out his fleets |
| L9.30 | p. 177.19 | *Dum apud* | The Moluccas: Garcia Henriques makes peace with Tidore, and then wants war |
| L9.31 | p. 177.36 | *Cum hæc* | He asks for the guns; Almansor's mild answer |
| L9.32 | p. 177.47 | *At ille,* | Almansor poisoned; Garcia sacks Tidore |
| L9.33 | p. 178.11 | *Sub idem* | A Spanish ship reaches Tidore |
| L9.34 | p. 178.22 | *Vixdum externi* | Jorge de Meneses and Garcia: the first quarrel |
| L9.35 | p. 178.34 | *Per eosdem* | The royal monopoly in cloves, and how it was flouted |
| L9.36 | p. 178.47 | *Inter hęc,* | The Spaniards break the truce; the quarrel over the craftsmen of the junk |
| L9.37 | p. 179.11 | *Eam excusationem* | Hard words; guns turned on Garcia's house; he goes to prison |
| L9.38 | p. 179.29 | *Sed longe* | His friends plan to call in the enemy; Meneses makes peace with him |
| L9.39 | p. 179.46 | *Iunctæ dein* | The plotters do not like the peace; the Ethiopian's false tale |
| L9.40 | p. 180.12 | *Ast, vbi* | Garcia believes it and plans to seize Meneses |
| L9.41 | p. 180.23 | *Ac demum* | The day of the banquet: the fort entered, Meneses overpowered and locked up |
| L9.42 | p. 180.43 | *Cęterum neque* | Garcia's fears; the terms; Meneses free again, and Garcia sails away |
| L9.43 | p. 181.7 | *Dum ad* | Longum punished; Deça's victories off Malabar |
| L9.44 | p. 181.22 | *Eadem æstate* | Miranda in the Arabian sea; Mesquita before the king of Cambay |
| L9.45 | p. 181.35 | *Circa idem* | A fleet wrecked; Cutiale's new fleet, and Sampaio's victory over it |
| L9.46 | p. 182.3 | *Inde magno* | The Malabar coast laid waste; Porca taken; the Arel |
| L9.47 | p. 182.23 | *Ab ea* | Chaul in danger; Sampaio sails against the fleet of Diu |
| L9.48 | p. 182.40 | *Vbi postera* | The battle joined; Paiva alone on the enemy ship |
| L9.49 | p. 183.8 | *Neque minus* | The victory |
| L9.50 | p. 183.21 | *E Lusitana* | Not a man lost: Maffei's authority, Lopes; why Sampaio did not go on to Diu |
| L9.51 | p. 183.35 | *Atque è* | His care for the fleet; his buildings; he hands over to Nuno da Cunha |
| L9.52 | p. 184.5 | *Is, anno* | Nuno da Cunha's voyage: Mombasa taken; Rafus jailed at Ormuz; Bardadinus of Bahrain rebels |
| L9.53 | p. 184.23 | *Ad eum* | Simão da Cunha at Bahrain; peace offered and refused |
| L9.54 | p. 184.38 | *Erat Acunia,* | The siege fails for want of powder |
| L9.55 | p. 184.47 | *Neque vana* | Fever in the camp; the retreat; Simão da Cunha dies |
| L9.56 | p. 185.7 | *Circa idem* | Silveira near Nagotana; a nameless soldier's feat |
| L9.57 | p. 185.23 | *Ab ea* | Baçaim and its defences; the works taken |
| L9.58 | p. 185.40 | *Tum Hali* | Hali's ambush fails; Baçaim burned; Thana pays tribute |
| L9.59 | p. 185.54 | *Per eosdem* | The battle in the river Ciales, and the last fight off Monte Formoso |

## Settled without you

No change to the read lines in any of these. "Both copies" means Rome and Granada.

- ***si proprius accessissent* 172.44:** *proprius* is clear in both copies. The other three printings have *propius*, and so has Florence itself eight lines down (*propius ventum* 172.52). A misprint, kept.
- ***fragorem. et* 172.53:** a clear point before *&* in both copies, though the sense wants no stop. Cologne and Venice have a comma, Antwerp nothing. Kept.
- ***Arel* 182.10, 182.15, 182.22, *Arelis* 182.17, 182.19: left as Latin.** Maffei calls it a native name (*patrio nomine Arel*) but declines it, so by decided 4 it is not marked. The other native words also have Latin endings or are names,
  and stay unmarked, as in books 1–8: *Tanadarem* 170.47, *lanciaræ*, *calaluziis* 172.48, *balancum* 173.39, *caracora* 178.32, *iunco* 179.3, *Zambucis* 181.15, *parones*, *Laqueximena*, *Cacilem*.
- ***animus; dato* 185.41:** ink from the back of the leaf covers the stop in both copies. The reader took it as a semicolon or a colon. I could not settle it, so it stays. All three other printings have a full stop.
- **The „ marks:** none on any page.
- **Page ends and margin letters:** no catchword was read as text; every page runs on to the next. The letters run D–F on the left-hand pages and A–C on the right-hand ones. F is missing on p. 182 (none is printed in Granada either) and on p. 186, where the text stops short.
- **Full stops before a small letter or *&*:** all 121 hold (*mora.* 185.16, item 1, makes one more). A few look like colons in Granada, among them *consulerentur.* 171.45 and *attulit.* 173.44, but Rome has a plain point there: the upper dot is a speck.
- ***ii* and *ij*, accents and hooked e:** all as read.
- **Semicolons in Granada that are commas in Rome:** *tiæ,* 171.14, *intelligi,* 171.26, *Mascareniam,* 171.48, *expugnarant,* 175.4, *alliso,* 175.6, *prędones,* 175.12, *quid,* 175.15, *sinum,* 175.19, *vulneribusque,* 175.26, *Eæ,* 178.12, *re,* 180.13, *barbaro,* 182.48.
  The dot above is a speck of ink from the other side; kept as commas.
- ***eludendis,* 172.33:** a comma with hardly any tail; kept.
- ***profectus. magna* 184.6:** a clear point; the other three printings have a comma.
- **Abbreviations written out:** *&*, *-q.*, the tilde for *m* or *n*.
- **Left out:** running heads, catchwords, signatures, ornaments, the closing line *Libri noni Finis.*

## Likely misprints kept in the printed text (for phase 2)

- ***auimorum* 171.30** for *animorum*, which the other three printings have
- ***proprius* 172.44** for *propius* (above)
- ***eum à cæteris littoribus, tum* 178.10** for *cum*, which the other three have
- ***vtruisque* 179.53** for *vtriusque*, which Cologne and Antwerp have (not found in Venice)
- ***mllium* 184.3** for *millium*, which the other three have
- ***iusidiis* 185.40** for *insidiis* (item 1)
- ***afficta* 183.28**: the sense may want *affecta*; the other three have *afficta* too
- æ or ę for œ: *cępta* 170.32, *cætus* 176.11, *cæpti* 178.11, *cæpit* 178.49, 179.48, *cæperunt* 184.49; also *cæli* 184.46
- u for v at the start of a word: *unum* 181.5, *uocatur* 182.10, *uehementissimo* 184.48, *ultro* 185.15
- Two spellings of what may be one name: *Bactiano* 177.42, *Baciano* 178.10
- *a* without its accent: *a Calecutano* 169.14, *a Menesio* 180.11
- Punctuation against the sense: p. 185.16 *mora. nouus*; p. 169.33 *omnes. et*; p. 170.10 *latere. paratos*; p. 170.17–18 *pateret. cæcos*, *induerent. et*; p. 171.5 *vteretur si* (no comma); p. 172.53 *fragorem. et*; p. 179.16 *rixa. tum*; p. 179.24 *viri. et*;
  p. 180.31 *quippe, assueto*; p. 182.45 *Mahometani extemplo* (no comma); p. 184.6 *profectus. magna*; p. 184.41 *defecit. et*

## Wording: nothing like *Præturam* in this book

The script found no change of wording of substance that Venice shares with Cologne. These differ in the OCR of one or two printings. **No decision needed now**; Florence gives good sense in all of them.

- p. 175.30 *Alphonsus olim Albuquercius*: *olim* is missing in Cologne and Antwerp; Venice has it.
- p. 184.47 *quam ipse vellet, pertinacię pœnas daturi*: *quam ipse vel pertinaciæ* in Cologne and Antwerp. *vellet* is plainly right.
- p. 180.54 *etiam*: missing in Antwerp
- p. 186.14 *item*: *autem* in Antwerp
- p. 171.7 *concilium*: *consilium* in Antwerp
- p. 173.39 *leuioris*: *leuioribus* in Venice
- p. 183.24 *hæc ipsa*: *hoc ipsa* in Venice
- p. 183.28 *debeant*: *debeat* in Antwerp
- p. 173.21 *vt ipso*: *vt in ipso* in Antwerp
- Names: p. 176.42 *Ciauli*: *Caiuli* in Cologne and Antwerp; p. 177.27 *Cacilem*: *Calicem* in Venice
- Spelling only: *summisit* 177.48 (*submisit* Cologne, Antwerp), *vincla* 176.7, 184.15 (*vincula* Venice), *quatuor* 170.41 (*quattuor* Cologne, Antwerp), *iccirco* 175.23 (*idcirco* Antwerp), *mulctandum* 184.33 (*multandum* Antwerp)

The list of differences already known (`data/calibration/collation-1588-1589.md`) has nothing for these pages.

## Unverified

- The least certain readings are *placuisset;* 177.36 (item 2) and *animus;* 185.41. A third copy of Florence would settle them.
- The reading in Granada was one pass by eye. Several pages are heavily speckled there with ink from the other side (183 worst, then 171), so a small slip in a stop is the likeliest thing to have been missed. The phase 2
  proofread should use both copies.
- The other printings are cited from OCR, not from their page images. That OCR often prints ſ as f and loses tildes, so it is no evidence for either. Accents, hooked e and *ii* / *ij* were not compared with them.
- The modern names in the section list (Mascarenhas, Sampaio, Deça, Pahang, Baçaim, Thana and the rest) are from general knowledge, for orientation only.
