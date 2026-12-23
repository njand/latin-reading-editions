# Book 8: the printed text, for approval (gate 1)

*Prepared 2026-12-22/23. All five items accepted and applied 2026-12-23: `text/orig/L8.xml` is the approved text. As prepared: the draft, `data/review/L8-orig.xml`, is built from the read lines as they stand, with the section cuts of
item 4, and passes the TEI check; it does not have the corrections of items 1–3. A trial build with them also passes.
The six places of items 1–2 were checked a second time on enlarged crops of both copies, beside known examples from the same pages: all hold, 163.30 with less certainty.*

**Five decisions.** Item 1 is four corrections to the read lines, item 2 two marks that are less certain, item 3 the marking of *terradas*,
item 4 the sections, item 5 the text itself. "Accept as recommended" covers all five.

**What was read.** Florence 1588, pp. 144–168 (archive.org images 154–178, the "Rome copy"): 25 pages, none missing, 1,221 printed
lines, 75 margin letters in order, one printed paragraph, no marginal notes, six lines with quotation marks („) in the margin (p. 150), and two words
marked as foreign (item 3). The readers recorded 518 doubts, most of them routine. For this summary I read the whole book for sense, compared its
words and its stops by script with the OCR of Cologne 1589, Venice 1589 and Antwerp 1605, and went through all 25 pages by eye in the
**Granada copy** of the same edition. I then looked at enlarged Granada crops of the 230 full stops before a small letter or *&*, the 257 words
read with an accent or a hooked e, the 220 words with *ii* or *ij*, and about 75 other doubtful places, nearly all of those in both copies side by side.

Places are given as page and row of the read file. All Apply lines are for `works/maffei/data/witnesses/read/L8/`; each was
checked to match exactly once, in the line named. On acceptance the matching notes in the `.doubts.tsv` files should be
updated too.

## For your decision

### 1. A turned letter, two stops, and *ii*

**Recommended: accept all four.**

| Place | Read line | Granada copy | Rome copy | Other printings (OCR) |
|---|---|---|---|---|
| p. 156.9 | *felici euentn* | a clear *u*: *euentu* | an *n*, closed at the top, as the reader noted | *euentu* in all three |
| p. 154.16 | *vulgata. Iazii* | a comma, its tail clear | a dot, no tail | comma in all three |
| p. 156.21 | *naues; postremo* | a colon, or nearly: two dots, the lower a little slanted; the upper stands at the top of the letters, as in *duas:* 156.16, not lower down as in the semicolons of 156.11 and 156.17 | two dots, no tail | colon in Cologne and Venice, comma in Antwerp |
| p. 156.54 | *saucij* | *saucii*: both letters end on the line, unlike *anxij* 156.24 | the same | not compared |

In the first two the copies do not look the same. For *euentn* the likeliest reason is a turned letter put right while the sheets were being printed; I cannot prove it from
two scans. Either way the Granada reading is what Florence 1588 prints in one copy and is the right word, so I would follow it. The alternative is to keep *euentn* in the printed text and correct
it silently in the reading text, as with *logue* in book 2.

**Apply:**
- `n0166.tsv` line 9: `euentn` → `euentu`
- `n0164.tsv` line 16: `vulgata. Iazii` → `vulgata, Iazii`
- `n0166.tsv` line 21: `naues; postremo` → `naues: postremo`
- `n0166.tsv` line 54: `saucij` → `saucii`

**Decision:** 2026-12-23, Nathan: "Accept both". Applied the same day.

### 2. Two marks that are less certain

| Place | Read line | Granada copy | Rome copy | Other printings (OCR) |
|---|---|---|---|---|
| p. 163.30 | *superscribitur;* | a thick comma, with no dot above it | a comma with a faint dot above it, at the dark edge of the page | comma in all three |
| p. 166.26 | *è vulneribus* | a flat stroke over the e, not a grave | the same | *è* in Cologne and Antwerp; not found in Venice |

**Recommended: *superscribitur,* and *ẽ vulneribus*.** In the first the clean copy has no dot, and its comma stands higher than the lower half of the semicolons on that page, and the word only leads to the list *prima, secunda, tertia*. In the second the stroke is the one
used for *m* or *n* (the same as in *conantẽ* three lines below, and unlike the graves of 166.14, 18, 23 and 31), but *em* or *en* makes no sense, so the printer put the wrong letter for *è*. Printing *ẽ* (a tilde, since the printed text has no macrons) follows your ruling on *ê vicinis* (107.42): the mark is given as the type has it.
The reading text will have the ordinary *ē* whatever you decide. The alternatives are to leave either as read.

**Apply:**
- `n0173.tsv` line 30: `superscribitur;` → `superscribitur,`
- `n0176.tsv` line 26: `è vulneribus` → `ẽ vulneribus`

**Decision:** 2026-12-23, Nathan: "Accept both". Applied the same day.

### 3. *terradas*: Latin or foreign?

At 151.40, *lembos, quos vulgo terradas vocant*, the reader marked the word `pt` (Portuguese). But Maffei declines it as Latin in the rest of the book: *terradis* 155.3 and 156.10, *terradæ* 156.25,
*è terrada* 156.46, *in terradas* 157.18, none of them marked. Decided 4 says that a native word with a Latin ending is Latin, and *terradas* is a regular Latin accusative.
**Recommended: take the mark off.** The alternative is to keep it at this one place, where the word is given as what people call the boats. The words on the page are the same either way.

***betele* 167.28 keeps its mark `ml`** (Malayalam): it has no Latin ending, and book 1 marks it the same way (p. 28.43). Also unmarked, as read: *quos galeones vocant* 155.49 (its ending
serves as a Latin accusative plural, as with *terradas*), *Xebandaram* 155.3, *pardaos*, and the names *Raia Nara*, *Idalcan*, *Queixome* and *Paleacate*.

**Apply:**
- `n0161.tsv` line 40: `{pt:terradas}` → `terradas`

**Decision:** 2026-12-23, Nathan: "Accept both". Applied the same day.

### 4. The 102 sections

Florence prints book 8 as one paragraph, so every cut after the first is ours. There was no list of cuts for this book; the one
below is my proposal. The sections run from 82 to 205 words, 129 on average. All but one begin with a capital after a full stop. **Recommended: accept the
102 as listed below.** Once approved, the numbers are fixed. The doubtful ones:

- **154.34 *iisdem fere*, keep the cut**, though it starts with a small letter after a full stop. The story moves there from Dabul to Ormuz.
- **163.19, keep whole** (205 words): Gama's death and the sealed letters that name a successor explain each other. A cut at 163.32 *Ergo* would leave 71 words.
- **146.48, keep whole** (203 words): one account of Ceylon and of how its people were stirred up.
- **Fourteen sections have 82 to 99 words** (148.4, 154.15, 154.26, 155.46, 159.22, 160.17, 161.51, 162.31, 164.26, 165.17, 165.27, 165.36, 166.21, 167.53). Each is a step of its own in the story.
  The nearest to joining are 165.17 and 165.27 (the refused offer with its sally, then the bombardment: 178 words together), and 159.22 with 159.31 (St Thomas: 192).

**Apply:** `L8-sections.tsv` holds the list (page, row, first words, what); the draft has all 102 cuts. Nine rows give only
part of the opening, because the line ends there (144.27 *Mouit*, 148.24 *Turribus*, 153.3 *Barbari*, 154.15 *Ea re*, 157.39 *Ne-*, 161.15 *Sed crebras*, 162.6 *Iam apud*, 167.15 *Quo-*, 168.8 *Sub idem*).
The first line of the book already has its paragraph mark (`par`), so nothing is to be added there.

**Decision:** 2026-12-23, Nathan: "Accept both". Applied the same day.

### 5. The printed text

**Recommended: approve it, with items 1–4 as decided** (*approved for now*). Then the corrections go into the read lines, the 25
page files and the cuts are gathered into `read/L8.read.tsv`, and `python -m pipeline orig maffei L8` writes `text/orig/L8.xml`.

**Decision:** 2026-12-23, Nathan: "Accept both". Applied the same day.

## The sections

| Section | Starts | First words | What |
|---|---|---|---|
| L8.0 | p. 144 | *HISTORIARVM INDICARVM* | The book's title |
| L8.1 | p. 144.7 | *DVM hæc* | (printed paragraph) Magellan goes over to Charles V and offers a western way to the Moluccas |
| L8.2 | p. 144.27 | *Mouit Cæsarem* | He sails with five ships and winters on the Patagonian coast |
| L8.3 | p. 145.5 | *Ad eam* | A ship lost, a mutiny punished, the strait found |
| L8.4 | p. 145.15 | *Ea re* | The strait named; one ship deserts; out into the Pacific |
| L8.5 | p. 145.27 | *Leucas mille* | Cebu: the king is baptized |
| L8.6 | p. 145.37 | *Descensione cum* | Magellan is killed, and the king turns against the Spaniards |
| L8.7 | p. 145.48 | *Tam scelerati* | The banquet murders; Serrano offered for ransom |
| L8.8 | p. 146.8 | *Inde altercatione* | Serrano left behind; the ships reach the Moluccas |
| L8.9 | p. 146.19 | *Lusitana tum* | Cloves; one ship is lost, the other sails for home |
| L8.10 | p. 146.32 | *Huic naui* | The Victoria home round the world; Barros as source; the dispute with Spain |
| L8.11 | p. 146.48 | *Inter hæc,* | Ceylon: the fort at Colombo, and the Muslims who stir up the people |
| L8.12 | p. 147.15 | *Huiusmodi facibus* | Attacks on the Portuguese; their raid on Colombo |
| L8.13 | p. 147.26 | *Brittus sine* | The town fired; the islanders strike back |
| L8.14 | p. 147.38 | *Neque is* | The siege of the fort begins |
| L8.15 | p. 148.4 | *Accedebat aduersus* | Few defenders; Lemos comes with one galley |
| L8.16 | p. 148.13 | *Interea barbari* | The two earthworks; Brito's plan for a sally |
| L8.17 | p. 148.24 | *Turribus ab* | The battle with the elephants |
| L8.18 | p. 148.38 | *Ita suismet* | Victory, and peace |
| L8.19 | p. 148.48 | *At Prætor* | Sequeira before Diu; Iaz's double game |
| L8.20 | p. 149.10 | *Sequeria cum* | He is put off with fair words and goes away |
| L8.21 | p. 149.26 | *Sequeriæ profectio,* | Iaz fortifies Diu |
| L8.22 | p. 149.43 | *Neque segnius* | A new fleet; Sequeira before Diu again |
| L8.23 | p. 150.4 | *Is, de* | The answer of Iaz's son Saca |
| L8.24 | p. 150.17 | *Sequeria, vbi* | The council of captains is against an attack |
| L8.25 | p. 150.34 | *Hæc à* | Their private motives; the soldiers' anger |
| L8.26 | p. 150.45 | *Ea re* | Sequeira has the votes put in writing („ in the margin) |
| L8.27 | p. 150.54 | *Hisce ita* | His message to Saca; envoys left behind |
| L8.28 | p. 151.16 | *Prætor cum* | Ormuz; Bahrain and its king Mocrinus |
| L8.29 | p. 151.27 | *Ergo, non* | The war on Mocrinus; Correa put in command |
| L8.30 | p. 151.39 | *Ad eas* | The forces on both sides |
| L8.31 | p. 151.49 | *Correa, mense* | The plan of attack; Xarafus holds back |
| L8.32 | p. 152.9 | *Correa, ne* | The landing; how the Portuguese fight |
| L8.33 | p. 152.25 | *Igitur ab* | Aires Correa's charge and wounds |
| L8.34 | p. 152.43 | *His dictis,* | A pause in the heat; the second attack; Mocrinus hit |
| L8.35 | p. 153.3 | *Barbari, vt* | The rout and the loot |
| L8.36 | p. 153.15 | *At Mocrini* | The head of Mocrinus; terms; the island handed over |
| L8.37 | p. 153.31 | *At Correa,* | Correa's return; the customs house at Ormuz; news from Diu |
| L8.38 | p. 153.47 | *Hisce rebus* | Sequeira's regret; Madrafaba and Chaul |
| L8.39 | p. 154.6 | *In societate* | The treaty with Nizamaluco |
| L8.40 | p. 154.15 | *Ea re* | The fort at Chaul; Sequeira hands over to Duarte de Meneses |
| L8.41 | p. 154.26 | *At Eduardus* | Andrade makes Dabul pay tribute |
| L8.42 | p. 154.34 | *iisdem fere* | Unrest at Ormuz over the customs |
| L8.43 | p. 154.46 | *Iam tum* | The plot; the ships attacked |
| L8.44 | p. 155.8 | *Cæterum, vt* | The massacre in the night |
| L8.45 | p. 155.19 | *Pari audacia* | The other towns; Botus dies a martyr; the fort besieged |
| L8.46 | p. 155.36 | *At Sosa,* | Vega reaches Ormuz on Christmas night |
| L8.47 | p. 155.46 | *Sosæ dein* | Sousa comes in sight; Vega urges help |
| L8.48 | p. 156.3 | *Res erat* | Vega gets through to him |
| L8.49 | p. 156.13 | *Ad id* | Torus and his two tables, one of gold |
| L8.50 | p. 156.25 | *Aucta classe* | The fleet of 130 terradas; Sousa's preparations |
| L8.51 | p. 156.41 | *Vbi propius* | The fight; the enemy beaten |
| L8.52 | p. 157.5 | *Sosa et* | The siege by land; an assault fails |
| L8.53 | p. 157.14 | *Neque ad* | Ormuz abandoned and burned |
| L8.54 | p. 157.25 | *Inter hæc,* | Torus murdered; Luís de Meneses arrives |
| L8.55 | p. 157.39 | *Neque difficilem* | Peace, and the return |
| L8.56 | p. 157.50 | *Dum hæc* | East Africa: help against Querimba |
| L8.57 | p. 158.10 | *Castrius multitudine* | The town of Querimba taken |
| L8.58 | p. 158.22 | *Interea Antonius* | Brito reaches the Moluccas |
| L8.59 | p. 158.36 | *Veruntamen in* | Boleifes's loyalty; his death and last advice |
| L8.60 | p. 158.48 | *Hęc pręcepta,* | Brito welcomed; Ternate chosen |
| L8.61 | p. 159.4 | *Ergo Ternatem* | The fort begun, 24 June 1522; the death of King Manuel |
| L8.62 | p. 159.22 | *Ioannes, anno* | John III's orders about St Thomas |
| L8.63 | p. 159.31 | *Eduardus, Emmanueli* | The ruins of Meliapor |
| L8.64 | p. 159.42 | *Ad eos* | The tomb found |
| L8.65 | p. 159.55 | *Immista calci* | The relics; the chests and keys; Goa |
| L8.66 | p. 160.17 | *Circa idem* | The Idalcan takes back the Concan |
| L8.67 | p. 160.25 | *Et in* | The crimes of Abrahemus of Achin |
| L8.68 | p. 160.36 | *Inde magna* | He takes Pacem |
| L8.69 | p. 160.47 | *Restabat arx,* | The Portuguese fort; he calls on it to give up |
| L8.70 | p. 161.4 | *Ad ea* | The siege |
| L8.71 | p. 161.15 | *Sed crebras* | The weak garrison decides to leave |
| L8.72 | p. 161.26 | *Id vt* | The guns and powder; the flight |
| L8.73 | p. 161.41 | *Abeuntibus cum* | Mockery, and help too late |
| L8.74 | p. 161.51 | *E regulis* | The kings in exile; the power of Achin; Alodin again |
| L8.75 | p. 162.6 | *Iam apud* | Mello in China |
| L8.76 | p. 162.21 | *Mellus, cum* | Mello escapes; what the prisoners suffered |
| L8.77 | p. 162.31 | *Dum hac* | The Moluccas: the queen's plan to flee |
| L8.78 | p. 162.42 | *Ea re* | Brito seizes the princes; war with Tidore |
| L8.79 | p. 163.4 | *Hæc ferme* | Vasco da Gama and the seaquake |
| L8.80 | p. 163.19 | *Vascus, accepta* | His death; the letters of succession and how they are opened |
| L8.81 | p. 163.40 | *Per hunc* | Henrique de Meneses; Panane taken |
| L8.82 | p. 164.3 | *A Panane* | Calicut; the harbour of Coulete |
| L8.83 | p. 164.14 | *Henricus, comperta* | The plan of battle |
| L8.84 | p. 164.26 | *Verum eos* | The victory |
| L8.85 | p. 164.35 | *Henricus, in* | The spoils; the Zamorin turns on the fort |
| L8.86 | p. 164.46 | *Iamque hyems* | The siege works; the Sicilian engineer |
| L8.87 | p. 165.6 | *Hæc opera,* | Lima's defences; the Zamorin comes |
| L8.88 | p. 165.17 | *Vt eæ* | The call to give up refused; a sally |
| L8.89 | p. 165.27 | *Inde exasperatis* | The bombardment |
| L8.90 | p. 165.36 | *Verum ea* | The defenders worn out |
| L8.91 | p. 165.46 | *Interea Henricus* | Two ships come to help |
| L8.92 | p. 166.6 | *Verum Iusartes* | Jusarte's landing |
| L8.93 | p. 166.21 | *In eo* | Cernicius saves a comrade; the assault beaten off |
| L8.94 | p. 166.30 | *Erant Lusitano* | The fire-pots |
| L8.95 | p. 166.42 | *Interea præfectus* | Letters by arrow; Sylvius sent with help |
| L8.96 | p. 167.4 | *Hæc vbi* | The new assault fails |
| L8.97 | p. 167.15 | *Quocirca Zamorinus,* | Hunger as a weapon; supplies got in by night |
| L8.98 | p. 167.28 | *Ea res* | Henrique's victory |
| L8.99 | p. 167.38 | *Inde Zamorinus* | A truce; the fort blown up |
| L8.100 | p. 167.53 | *Henricus, incolumi* | Henrique's death, 1526 |
| L8.101 | p. 168.8 | *Sub idem* | Malacca; the island of Gomes de Sequeira |
| L8.102 | p. 168.24 | *Non eadem* | Dofar and Mazua; the Ethiopian envoys; Alvares and Clement VII |

## Settled without you

No change to the read lines in any of these. "Both copies" means Rome and Granada.

- **p. 167.42 *è Cocinensi*: no comma.** Both copies have a small dark mark after *è*, but it is ink from the back of the leaf. The heading *Libri octaui Finis.* stands there on p. 168; laid over in mirror
  image, the top of the *b* of *Libri* falls on the mark in both copies. The mark also sits lower than the commas of the line, and the other three printings have none.
- ***mitteret!* 150.32:** an exclamation mark, clear in Granada.
- ***M.D.XXVI.* 168.5:** printed with wide spaces, *M. D. X X V I .*, like other lines of spaced capitals; written solid, as the reader has it. No other date of this kind has come up in books 1–7.
- **The „ marks:** six, at the start of 150.46–150.51, beside Sequeira's speech, which ends at *quęrat.* 150.51. Each is printed a little below its line. The marks on the outer edge of p. 149 are the same ones showing through.
- **Page ends and margin letters:** no catchword was read as text; every page runs on to the next. The letters run D–F on the left-hand pages and A–C on the right-hand ones, none missing.
- **Full stops before a small letter or *&*:** all 230 hold except *vulgata.* 154.16, which is before a capital and is in item 1. *deserendę.* 161.25, *fallebat.* 149.9, *plures.* 164.5 and *monitis.* 144.26 look like colons in Granada, but the upper dot is a
  speck: Rome has a plain point in each.
- ***ii* and *ij*:** all as read except *saucij* (item 1).
- **Accents and hooked e:** all as read except 166.26 (item 2). *è Lusitania* 163.7 and *è successionibus* 163.24 have a worn, nearly upright accent; read as graves like the rest.
- **Semicolons in Granada that are commas in Rome:** *coactis,* 148.11, *vallo,* and *ingesto,* 148.14, *desiderantibus,* 148.46, *Correa,* and *numero,* 151.54, *aguntur,* 156.29, *præfectis,* 165.7, *vulneribus,* 165.26, *suspectus,* 165.53. The dot above is a speck of ink
  from the other side; kept as commas. In the same way *tabat:* 152.4 is a colon and *discesserat.* 145.22 a full stop in Rome.
- **Commas with a worn tail**, hardly more than points: *vulgus,* 150.51, *præfecti,* 150.52, *est,* 151.20, *prospectant,* 156.23, *extemplo,* 164.49, *præceptore,* 164.52, *difficultates,* 165.40. Kept as commas; Cologne has a comma in the first six.
- **Stops that differ from the other printings, clear here in Granada:** *signum;* 153.18, *Prætor;* 153.47, *Lusitani, autem,* 157.45, *hausere:* 167.51.
- **No stop after *vtrinque* 146.5**, and nothing printed in the wide gap *Torum   externo* 153.36, in either copy.
- ***clauum* 163.13:** the second *u* is closed at the top and looks like an *a*, in both copies; read as *u*, by the sense.
- ***vtranque* 158.53** is written out from a stroke over the *a*. Florence prints both *vtran-que* (154.33–34) and *vtram-que* (148.23–24, 162.51–52), so *vtramque* would be as good.
- **Abbreviations written out:** *&*, *-q.*, the tilde for *m* or *n*.
- **Left out:** running heads, catchwords, signatures, ornaments, the closing line *Libri octaui Finis.*

## Likely misprints kept in the printed text (for phase 2)

Read in the Rome copy by the readers and in Granada by me.

- ***Caletutano* 164.31** for *Calecutano*, which the other three printings have
- ***sub terras agebat* 167.8**: *sub terra* would be usual; Cologne and Antwerp have *terras* too
- ***abduxerat* 163.8**: Gama brought the ships with him, so the sense wants *adduxerat*; the other three have *abduxerat* too
- æ or ę for œ: *cæptum* 146.5, 146.44, 150.35, 154.15, 155.11, *cæpisse* 147.11, *cæpit* 151.24, 161.8, *cæpistis* 152.42, *cæpta* 158.14, 163.11, *cępta* 165.28, *peramæno* 158.8, *pænas* 168.27. *cælum* and its kin (144.36, 156.8, 159.6, 159.11, 159.23, 161.19, 168.22) have æ too.
- u for v at the start of a word: *uti* 159.13, 159.29, *uiginti* 159.16, *uitium* 159.42, *uiatorii* and *uas* 160.3, *uerterunt* 164.34, *uix* 164.45, *urbem* 164.50, *ui-cissim* 166.18
- Two spellings of what may be one name: *Sadradino* 153.16, *Bardadino* 153.30
- *vr-bs* divided at the line end, 148.49
- Constructions to look at: *in quam … incisæ* 159.44, *sarmentorum faces, oblitos* 160.52, *cum … cum* 161.33
- Punctuation against the sense: p. 145.31 *conclusi. quippe*; p. 147.39 *animi. signoque*; p. 151.38 *gentis. quorum*; p. 153.25 *transmissi. et*; p. 153.47 *Prætor; amissis*; p. 154.24 *memorandus. quod*; p. 156.54 *prodierant; recepere*; p. 157.45 *Lusitani, autem,*;
  p. 159.54 *expiatis. et*; p. 160.5 *Regis. vt*; p. 161.4–5 *gerendam; summa*; p. 161.23 *demum, auctore*; p. 162.14 *præmonitus. eò*; p. 163.31 *ita. vt*; p. 165.51–52 *animi. inclusorum; … spe. obsidentium; metu,*

## Wording: nothing like *Præturam* in this book

The script found no change of wording that Venice shares with Cologne. These differ in the OCR of one or two printings. **No decision needed now**; Florence gives good sense in all of them.

- p. 161.39 *magna parte impedimentorum amissa*: *magna ex parte* in Cologne and Antwerp. The only one that adds a word.
- p. 153.49 *semel ab imparato Iazio*: *semet* in Cologne and Antwerp. *semel* is answered by *rursus* in 153.50.
- p. 151.10 *vtilem vtrisque ædificationem*: *vtriusque* in Venice
- p. 155.30 *intra iactum teli*: *ictum* in Venice
- p. 159.46 *quondam exstructum*: *quodam* in Cologne and Antwerp
- p. 164.38 *auecta*: *aucta* in Cologne. p. 165.25 *Concursu*: *Concurso* in Cologne. p. 146.45 *motu*: *metu* in Antwerp.

The list of differences already known (`data/calibration/collation-1588-1589.md`) has nothing for this book.

## Unverified

- **Item 2** is the least certain part, then the two copies' disagreement in **item 1** (156.9, 154.16): whether the type was changed during printing, or one scan misleads. A third copy of Florence would settle it.
- **p. 159.54 *expiatis. et*:** the point has a slanted head in Granada, much like the worn commas listed above, and the other three printings have a comma. Kept as read, because Rome shows a plain dot. Say so if you would rather have the comma.
- **p. 153.18 *signum;* and p. 153.7 *iurgia;*** stand at the smudged edge of the page in both copies. The dot above is there in both, so kept.
- The reading in Granada was one pass by eye. Several pages are speckled there with ink from the other side (148, 161, 164 and 167 worst), so a small slip in a stop is the likeliest thing to have been missed. The phase 2
  proofread should use both copies.
- The other printings are cited from OCR, not from their page images. That OCR often prints ſ as f and loses tildes, so it is no evidence for either. Accents, hooked e and *ii* / *ij* were not compared with them.
- The modern names in the section list (Magellan, Sousa, Brito, Jusarte and the rest) and the glosses *Dofar* and *seaquake* are from general knowledge, for orientation only.
