# Book 12: the printed text, for approval (gate 1)

*Prepared 2026-12-23. All 6 items accepted and applied the same day: `text/orig/L12.xml` is the approved text. As prepared: The draft, `data/review/L12-orig.xml`, is built from the read lines as they stand, with the section cuts of item 5, and passes the TEI check.
It does not have the corrections of items 1–3. A trial build with them also passes.*

**Six decisions.** Item 1 is ten corrections to the read lines, item 2 three places where the two copies of Florence differ, item 3 the marking of three Japanese or Chinese words, item 4 two misprints
someone corrected in ink, item 5 the sections, item 6 the text itself. "Accept as recommended" covers all six.

**What was read.** Florence 1588, pp. 228–253 (archive.org images 237–262, the "Rome copy"): 26 pages, 1,246 printed
lines, 74 margin letters, one printed paragraph, 115 lines with „ in the margin, no marginal notes, four words marked as foreign.
The readers recorded 803 notes and doubts, most of them routine. For this summary I read the whole book for sense, compared its
words and its stops by script with the OCR of Cologne 1589, Venice 1589 and Antwerp 1605, and went through all 26 pages by eye in the
**Granada copy**. I then looked at about 130 enlarged crops of the doubtful places, most of them in both copies side by side.

Places are given as page and row of the read file. All Apply lines are for `works/maffei/data/witnesses/read/L12/`; each was checked to match exactly once, in the line named. On acceptance the matching notes in the `.doubts.tsv`
files should be updated too.

## For your decision

### 1. Ten corrections to the read lines

**Recommended: accept all ten.** Four are letters, six are stops.

| Place | Read line | Granada copy | Rome copy | Other printings (OCR) |
|---|---|---|---|---|
| p. 235.9 | *ualentioribus* | *valentioribus*: a clear v | covered by print from the other side | *valentioribus* in all three |
| p. 235.52 | *demulcendis* | *demulcendas*: a worn a | only specks where the vowel stands | *demulcendas* in all three |
| p. 235.18 | *aliis* | *alijs*: a clear j | *alijs*, the tail of the j faint | *aliis* in Venice and Antwerp |
| p. 247.44 | *Bonzii* | *Bonzij*: a clear j | the second letter is faint, with a trace of a tail | *Bonzij* in Cologne and Venice, *Bonzii* in Antwerp |
| p. 235.10 | *collocat, ad* | a full stop | a mark among print from the other side | full stop in Cologne and Venice, semicolon in Antwerp |
| p. 235.24 | *die, Romæ* | no comma, only a tiny speck | a pale mark | no comma in any |
| p. 228.25 | *prætore; et* | a comma, with a blot above it that belongs to the other side's print | a comma with a dark smear above it | comma in Cologne and Venice, nothing in Antwerp |
| p. 231.15 | *pauperes; et* | a comma, nothing above it | a comma; a paler dot stands above it, too high for a semicolon | comma in all three |
| p. 231.47 | *raperetur. pia* | a comma with a short tail | a dot; no tail seen | comma in Venice and Antwerp |
| p. 252.54 | *dictu; simulatque* | a colon | two dots, the lower one a little long | colon in Cologne and Antwerp |

- ***demulcendas* 235.52:** the grammar needs it too (*inflexis ad aures populi demulcendas leniter vocibus*).
- ***raperetur,* 231.47:** the sense needs a comma (*cum … raperetur, pia … supplicatione seruatus est*).
- **The least certain are *die Romæ* 235.24 and *prætore,* 228.25.** In both, the Rome copy has a mark that I take for print from the other side of the leaf, because Granada has nothing like it in the first and a shapeless blot in the second.

**Apply:**
- `n0237.tsv` line 25: `prætore; et` → `prætore, et`
- `n0240.tsv` line 15: `pauperes; et` → `pauperes, et`
- `n0240.tsv` line 47: `raperetur. pia` → `raperetur, pia`
- `n0244.tsv` line 9: `ualentioribus` → `valentioribus`
- `n0244.tsv` line 10: `collocat, ad` → `collocat. ad`
- `n0244.tsv` line 18: `aliis` → `alijs`
- `n0244.tsv` line 24: `die, Romæ` → `die Romæ`
- `n0244.tsv` line 52: `demulcendis` → `demulcendas`
- `n0256.tsv` line 44: `Bonzii` → `Bonzij`
- `n0261.tsv` line 54: `dictu; simulatque` → `dictu: simulatque`

**Decision:** 2026-12-23, Nathan: "Accept all three" (books 12–14). Applied the same day.

### 2. Three places where the Granada copy has the better reading

In four places on pp. 241–250 the two copies clearly print different type, so something was changed while the sheets were being printed. (Book 8's *euentu* / *euentn* and book 9's *Codicillo* / *codicillo* were cases of the same kind.)

| Place | Rome copy (read line) | Granada copy | Other printings (OCR) | Recommended |
|---|---|---|---|---|
| p. 250.52 | *auertete* | *auertere* | *auertere* in all three | Granada |
| p. 241.23 | *Mecam, ibi* | *Mecam. ibi* | full stop in all three | Granada |
| p. 243.17 | *Leucarum* | *leucarum* | *Leucarum* in Cologne, *leucarum* in Venice and Antwerp | Granada |
| p. 241.43 | *nefas; et* | *nefas, et* | semicolon in Cologne and Antwerp | keep Rome |

**Recommended: take Granada's reading in the first three**, as with *euentu* in book 8. In each the Rome copy has a plain slip (*auertete* is no word; a capital in the middle of a sentence; a comma where a new clause needs a stop) and
Granada has it right. **Keep *nefas;*** as read: both stops make sense, and the later printings have the semicolon. The alternative is to keep Rome in all four, as the copy the text is read from; the reading text would be the same.

**Apply:**
- `n0250.tsv` line 23: `Mecam, ibi` → `Mecam. ibi`
- `n0252.tsv` line 17: `Leucarum` → `leucarum`
- `n0259.tsv` line 52: `auertete` → `auertere`

**Decision:** 2026-12-23, Nathan: "Accept all three" (books 12–14). Applied the same day.

### 3. The words marked as foreign

The readers marked four words: *Chia* 244.13, *Camis* 247.50, *Vo* and *Dairi* 249.10, all as Japanese (`ja`). **Recommended: three changes, so that like words are treated alike.**

- ***Chia* 244.13 (tea): `zh`, not `ja`.** Maffei writes *quem supradiximus puluere Chia*, which points back to book 6 (109.35), where the same word is marked `zh` (decided 25). One word, one code.
- ***Dairi* 249.16: mark it `ja` too.** *Ius tantum Dairi mansit* has the same title, six lines after *cui titulus Vo, seu Dairi*, and just as bare: the sense wants a dative or genitive, and the word has no Latin ending.
- ***Camis* 247.50: no mark.** It stands in the same kind of sentence as *Fotoques* two lines above (*patrio cognomine Fotoques vocant … hosce Camis appellant*), which is unmarked. Both can be Latin accusative plurals (*-es*, *-is*), and Maffei gives
  Latin endings to the other Japanese plurals here (*Tonos* 245.46, *Bonzii*, *Cubis* 249.12, *Becos* in Makassar 239.17). The alternative is to mark both `ja`, taking *-es* and *-is* as Portuguese plurals; then *Fotoques* 247.48 needs a mark as well.

*Vo* and *Dairi* 249.10 stay as they are.

**Apply:**
- `n0253.tsv` line 13: `{ja:Chia}` → `{zh:Chia}`
- `n0256.tsv` line 50: `{ja:Camis}` → `Camis`
- `n0258.tsv` line 16: `Dairi` → `{ja:Dairi}`

**Decision:** 2026-12-23, Nathan: "Accept all three" (books 12–14). Applied the same day.

### 4. Two misprints corrected in ink in both copies: keep the type

- **p. 236.54 *habebatur*:** a slanting stroke of ink runs through the second *b*, in Rome and in Granada alike. It makes *habeatur*, which the sense needs (*adeo reliquit … cultum …, vt hodie … habeatur*) and all three other printings have.
- **p. 248.33 *seditisos*:** a small *o* is written in above the line between *i* and *ſ*, again in both copies. It makes *seditiosos*, the reading of Cologne and Venice (Antwerp's OCR is garbled there).

As with *frustra* in book 4 (86.14, decided 22), the same correction in two copies suggests it was made before the books were sold, but two copies do not prove it. **Recommended: the printed text keeps *habebatur* and *seditisos*, as the
type has them; the reading text will have *habeatur* and *seditiosos*.** The alternative is to print the corrected words, taking the ink as the printer's own.

**Apply:** nothing changes in the read lines. (For the alternative: `n0245.tsv` line 54, *habebatur* to *habeatur*; `n0257.tsv` line 33, *seditisos* to *seditiosos*.)

**Decision:** 2026-12-23, Nathan: "Accept all three" (books 12–14). Applied the same day.

### 5. The 101 sections

Florence prints book 12 as one paragraph, so every cut after the first is ours. There was no list of cuts for this book; the one
below is my proposal. The sections run from 69 to 226 words, 130 on average. Every one begins with a capital after a full stop. **Recommended: accept the
101 as listed below.** Once approved, the numbers are fixed. The doubtful ones:

- **234.22 *Omnem hanc*, keep whole** (226 words): Xavier's work among the passengers. It could be cut at 234.25 *Huic primum*, which leaves about 40 words before it.
- **234.44 *Atque ex*, keep whole** (224 words): the name of father and saint, the winter at Mozambique, the dying boy. It could be cut at 234.49 *Cæterum in*, which leaves about 60 words before it, or at 235.9 *Hunc tolli*, inside the boy's story.
- **245.42 *Sed cum*, keep whole** (211 words): the change of subject to the five orders goes with the first of them.
- **249.49 *Hoc item*:** the king's letter begins inside this section (*Ioannes Rex*, 249.54), after a colon, so no cut can fall there. The next is 250.14 *Et quia*. The letter ends at 252.8, just before *Epistolam igitur*.
- **Seven have fewer than 75 words** (229.37, 235.19, 239.51, 241.40, 242.39, 248.26, 249.19 have 69 to 74): each is a step of its own.

**Apply:** `L12-sections.tsv` holds the list (page, row, first words, what); the draft has all 101 cuts. Some rows give only
part of the opening words, because the line ends there (231.28 *Xa-*, 233.6 *Hor-*, 241.46 *Ha-*, 243.29 *Ex ani-*, 243.37 *Pro-*, 244.47 *Ar-*, 246.27 *Ter-*, 249.39 *Hi-*, 251.43 *Quan-*, 252.34 *Cir-*).
The first line of the book already has its paragraph mark (`par`), so nothing is to be added there.

**Decision:** 2026-12-23, Nathan: "Accept all three" (books 12–14). Applied the same day.

### 6. The printed text

**Recommended: approve it, with items 1–5 as decided** (*approved for now*). Then the corrections go into the read lines, the 26
page files and the cuts are gathered into `read/L12.read.tsv`, and `python -m pipeline orig maffei L12` writes `text/orig/L12.xml`.

**Decision:** 2026-12-23, Nathan: "Accept all three" (books 12–14). Applied the same day.

## The sections

| Section | Starts | First words | What |
|---|---|---|---|
| L12.0 | p. 228 | *HISTORIARVM INDICARVM* | The book's title |
| L12.1 | p. 228.7 | *PLVRA iam* | (printed paragraph) Trade and war had left little time for religion; the Franciscans too few |
| L12.2 | p. 228.20 | *De cæteris,* | Galvão's example; the college for native boys founded at Goa |
| L12.3 | p. 228.33 | *Per eosdem* | The Paravas of the Fishery Coast |
| L12.4 | p. 229.12 | *Forte in* | On João da Cruz's advice the Paravas offer to become Christians for help; the fleet frees them and all are baptized |
| L12.5 | p. 229.28 | *Ad huiusmodi* | Hasty converts, left without teaching |
| L12.6 | p. 229.37 | *Inter hæc,* | The settlers' own morals decline |
| L12.7 | p. 229.45 | *Hæc, Ioannes* | King John's troubled conscience |
| L12.8 | p. 229.54 | *Ac proinde,* | What the mission would need |
| L12.9 | p. 230.12 | *Huius autem* | Too few teachers in Portugal; the university moved to Coimbra |
| L12.10 | p. 230.31 | *Hisce anxio* | Ignatius of Loyola and his society |
| L12.11 | p. 230.40 | *Id Ioannes* | The king asks for six men; Ignatius gives two, Rodrigues and Xavier |
| L12.12 | p. 231.3 | *Xauerio autem,* | Xavier leaves at a day's notice |
| L12.13 | p. 231.10 | *Huius mihi* | Why the author tells Xavier's journey at length |
| L12.14 | p. 231.28 | *Xauerius igitur,* | Xavier on the road: his kindness to all |
| L12.15 | p. 231.45 | *Inter cæteros,* | A man saved from a river; the company won over |
| L12.16 | p. 232.5 | *Per hunc* | He passes his home without a visit; Mascarenhas writes to the king in his praise |
| L12.17 | p. 232.17 | *Olisiponem denique* | Lisbon: Rodrigues cured; the audience with the king; the hospital |
| L12.18 | p. 232.32 | *Iamque Indicæ* | The king's charge; Xavier named papal nuncio |
| L12.19 | p. 232.49 | *Regiis vero* | He takes only cloaks and books for the voyage |
| L12.20 | p. 233.6 | *Hortante dein* | He refuses a servant; his answer to Castanheira |
| L12.21 | p. 233.23 | *Ab eo* | Xavier goes aboard; the great ships of the India run |
| L12.22 | p. 233.33 | *Primus ordo,* | Who sails in them |
| L12.23 | p. 233.49 | *Ab Olisipone* | The length and hardships of the voyage |
| L12.24 | p. 234.6 | *Ad hæc,* | Quarters on board; sickness |
| L12.25 | p. 234.22 | *Omnem hanc* | Xavier's work among the passengers |
| L12.26 | p. 234.44 | *Atque ex* | He is called father and saint; winter at Mozambique; the dying boy |
| L12.27 | p. 235.12 | *Inter hosce* | Xavier goes ahead with the governor Sousa |
| L12.28 | p. 235.19 | *Ex itinere* | Malindi, Socotra, Goa (May 1542) |
| L12.29 | p. 235.27 | *Goanæ tum* | Xavier and the bishop, Albuquerque |
| L12.30 | p. 235.45 | *Ab ea* | His public catechism at Goa |
| L12.31 | p. 236.10 | *Hæc tum* | Xavier among the Paravas; the want of teachers and of the language |
| L12.32 | p. 236.25 | *Cum Brachmanis* | The Brahmans; a woman in labour is baptized and delivered |
| L12.33 | p. 236.35 | *Hæc et* | The catechists; the queen's shoe-money |
| L12.34 | p. 236.52 | *Amplius annum* | The Macuas of Travancore baptized |
| L12.35 | p. 237.14 | *Hisce abluendis* | The martyrs of Mannar |
| L12.36 | p. 237.26 | *Neque hac* | Makassar asks for teachers; António de Paiva sails there |
| L12.37 | p. 237.35 | *Vt in* | The king of the Supans questions Paiva about the Moors |
| L12.38 | p. 237.49 | *Omnia Regi* | He asks about Saint James |
| L12.39 | p. 238.9 | *Sub hæc* | Paiva goes on to the king of Sian |
| L12.40 | p. 238.22 | *Insequenti luce,* | The king's hesitation; Paiva explains the commandments |
| L12.41 | p. 238.38 | *Magno assensu,* | The works of mercy; the creation; what a saint is |
| L12.42 | p. 238.54 | *Tum Rex;* | What a lie is; a storm breaks the drought |
| L12.43 | p. 239.15 | *Cum dein* | The king asks for nine days; the priests and the Moors oppose |
| L12.44 | p. 239.30 | *Horum sceleri* | The king of the Supans comes and is baptized |
| L12.45 | p. 239.41 | *Summa dein* | The king of Sian is baptized; envoys to Malacca for teachers |
| L12.46 | p. 239.51 | *Interea Prætor* | Sousa's government: justice, the hospital, the prisons |
| L12.47 | p. 240.6 | *Exacta hyeme,* | War with the queen of Batecala; the town burnt |
| L12.48 | p. 240.22 | *Cæterum in* | Francisco de Almeida saves a comrade; the queen submits |
| L12.49 | p. 240.33 | *Inde Goam* | Sousa sails to plunder a temple; the storm |
| L12.50 | p. 240.44 | *Hoc nuntio* | The temple near Quilon robbed; the retreat; the gold sent back |
| L12.51 | p. 241.10 | *Per idem* | Azedecan and Idalcan quarrel; the exile Meale |
| L12.52 | p. 241.27 | *Hisce ergo* | Azedecan urges the Portuguese to bring Meale from Cambay |
| L12.53 | p. 241.40 | *Eo vbi* | Meale at Goa; the governor decides for him |
| L12.54 | p. 241.46 | *Habito delectu,* | Meale is led out; Pedro de Faria's warning |
| L12.55 | p. 242.7 | *Hac oratione,* | The governor turns back; Idalcan has already won |
| L12.56 | p. 242.18 | *Mire opportuna* | Bardez and Salsete ceded; Meale kept at Goa |
| L12.57 | p. 242.30 | *Hæc ferme* | End of Sousa's term; the discovery of Japan |
| L12.58 | p. 242.39 | *Prima et* | Japan: the three islands and their kingdoms |
| L12.59 | p. 242.46 | *Totius terræ* | Japan: size and position |
| L12.60 | p. 243.8 | *Tellus, maxima* | Soil, crops, the two mountains, metals |
| L12.61 | p. 243.18 | *Arbores vel* | Trees; the plant that hates water; cedars |
| L12.62 | p. 243.29 | *Ex animantium* | Animals, fish, oil and lights |
| L12.63 | p. 243.37 | *Procera statura,* | Bodies, hair, endurance, the rearing of children |
| L12.64 | p. 243.48 | *Storeis, culcitræ* | The house and the table |
| L12.65 | p. 244.11 | *Vsum vitis* | Rice wine and tea |
| L12.66 | p. 244.22 | *Hæc, vtique* | What they prize: tea vessels, sword blades, paintings |
| L12.67 | p. 244.31 | *Ligneis plerique* | Houses and temples; the language |
| L12.68 | p. 244.47 | *Armis vero* | Arms and dress |
| L12.69 | p. 245.12 | *Flabella gerunt,* | Customs opposite to ours |
| L12.70 | p. 245.30 | *Atque alijs* | The reasons they give |
| L12.71 | p. 245.42 | *Sed cum* | The five orders: first the lords (Toni) |
| L12.72 | p. 246.10 | *Altera Iaponiorum* | Second the priests (Bonzes); their schools |
| L12.73 | p. 246.27 | *Tertius ordo,* | The citizens, the craftsmen, the peasants |
| L12.74 | p. 246.35 | *In vniuersum,* | The people's gifts and sense of honour |
| L12.75 | p. 246.49 | *Constantiam ac* | Their self-command |
| L12.76 | p. 247.10 | *Iam vero* | How they bear misfortune |
| L12.77 | p. 247.25 | *Hæc ferme* | Their faults: they deny providence and immortality |
| L12.78 | p. 247.35 | *Duobus hisce* | The worship of Amida and Xaca |
| L12.79 | p. 247.46 | *Porro, quos* | Their gods; loose living and deceit |
| L12.80 | p. 248.10 | *Accedit sæuitia* | Cruelty; robbers; the killing of infants; the sick |
| L12.81 | p. 248.26 | *Eo maiore* | What they admire in Christians; punishments |
| L12.82 | p. 248.33 | *In seditisos* | The death of nobles by their own hand |
| L12.83 | p. 248.47 | *Forensis res,* | No courts of law; the rulers' pride |
| L12.84 | p. 249.9 | *Sane Iaponium* | The emperor (Vo, Dairi) and the loss of his power |
| L12.85 | p. 249.19 | *Summus vero* | The lord of Meaco: Nobunaga and his successor |
| L12.86 | p. 249.27 | *Cæterum aditæ* | Who first reached Japan; Castro succeeds Sousa |
| L12.87 | p. 249.39 | *Hisce comitibus* | Castro's first acts; the king of the Moluccas restored |
| L12.88 | p. 249.49 | *Hoc item* | Miguel Vaz goes to Portugal; the king's letter: idols forbidden |
| L12.89 | p. 250.14 | *Et quia* | The letter: offices for converts; forced labour in the fleets |
| L12.90 | p. 250.24 | *Ad hæc,* | The letter: slaves; usury |
| L12.91 | p. 250.32 | *In oppido* | The letter: churches and stipends; the Thomas Christians' pepper |
| L12.92 | p. 250.47 | *Ages etiam* | The letter: the king of Cochin; Socotra |
| L12.93 | p. 251.5 | *Piscarij littoris* | The letter: the pearl fishers |
| L12.94 | p. 251.15 | *Qui ex* | The letter: poor converts; the prince from Ceylon |
| L12.95 | p. 251.32 | *Ab ethnicis* | The letter: holy images; churches and schools |
| L12.96 | p. 251.43 | *Quandoquidem in* | The letter: idolatry in Salsete and Bardez |
| L12.97 | p. 252.8 | *Epistolam igitur* | How the orders were kept; Xavier in the Moluccas |
| L12.98 | p. 252.25 | *Interea Tolanus* | The lord of Tolo punished for his cruelty to Christians |
| L12.99 | p. 252.34 | *Circa idem* | The cross of Saint Thomas found at Mylapore |
| L12.100 | p. 252.48 | *Extractam ergo* | The cross sweats blood |
| L12.101 | p. 253.7 | *Scilicet, res* | The wonder returns each year; the report sent to Europe |

## Settled without you

No change to the read lines in any of these. "Both copies" means Rome and Granada.

- **The places the readers wanted checked:** *Ac* 229.54 is plain in Granada. *Euerrere* 234.31: the letter after *er* is an r in both copies (Venice's OCR has *euertere*). *Serentes* 239.24 and *serunt* 243.19 begin with ſ, not f.
  *Ab Cocino* 240.31 has a C, clear in Granada. *Maledicta,* 246.42 has a comma. *Lætæ* 252.41 has æ twice in both copies (*latæ* in the other three). *Cruceius* 229.13 has a C. The words at the lower right of p. 247 are as read, except *Bonzij* (item 1).
- **The „ marks on p. 233:** two, a gap, then six, at the same heights in both copies. They stand a little below lines 9, 10 and 13–18, as the marks on the other pages stand below theirs, and are recorded there. By the sense they are one line low: Xavier's two answers fill lines 8–9
  and 12–17, again two lines and six. The marks stay where the printer put them; the reading text will set its quotation marks by the sense.
- **The other „ marks:** 249.54, all 50 lines of p. 250, all 50 of p. 251 and 252.3–8, for the king's letter; checked in Granada. P. 249 has one, at its last line, where the letter begins. The marks seen on the right of pp. 234, 249, 251 and 252 are other pages' print showing through.
- **Page ends and margin letters:** no catchword was read as text; every page runs on to the next. D–F stand on the left-hand pages, A–C on the right-hand ones. P. 251 has none, and p. 253, which is short, has A and B.
- **Full stops before a small letter where other printings have a comma,** clear in Granada: *omnes.* 229.18, *nihil.* 235.17, *substiterat.* 241.29, *degenerant.* 248.8. Kept.
- **Semicolons where other printings have a comma or colon,** clear in Granada: among them *intelligat;* 232.43, *Castrius;* 237.30, *Rex;* 238.54, *formulæ;* 248.47, *prudentum;* 248.48, *repositum;* 249.5.
- ***afflictos; consolari* 234.28:** Rome has a dot above the comma; in Granada the place is overprinted. Kept as a semicolon, not certain.
- ***dederat, Is,* 239.52:** a comma before a capital in both copies. ***superimposita inde,* 244.17:** no stop after *superimposita* in either copy. Both kept.
- ***legum ali didicimus* 250.31:** *ali* is right, the passive of *alo* (usury fed by an article of the Goan laws).
- ***ne an parentis?* 251.21:** so printed, with the question mark, in both copies.
- ***piraticos parones* 240.12:** clear in both copies; Cologne and Antwerp have *piraticas*.
- ***uita* 235.12, *uides* 233.14, *ubi* 237.7** and the other words with u for v at the start: see the list below. All seen in Granada.
- **Left out:** running heads, catchwords, signatures, ornaments, and *Libri duodecimi Finis.* under the last line.
- **Abbreviations written out:** *&*, *-q.*, the tilde for *m* or *n*.

## Likely misprints kept in the printed text (for phase 2)

- ***habebatur* 236.54** for *habeatur*, ***seditisos* 248.33** for *seditiosos* (item 4)
- *mansuetitudinem* 231.23 for *mansuetudinem*; *neligentia* 235.3 for *negligentia*; *patrocino* 238.4 for *patrocinio*; *narrrasti* 238.25 for *narrasti*; *fluuitiali* 243.35 for *fluuiatili*. All five clear in both copies; the other printings have the right word, except that Venice too has *patrocino*
- *lætæ* 252.41, perhaps for *latæ* (the other three printings); *lætæ … herbæ* gives sense too
- *piraticos* 240.12, perhaps for *piraticas* (compare *piraticas … naues* 240.30)
- *circunspectanti* 230.32, *quippequi* 229.34 as one word
- æ or ę for œ: *amæni* 230.22, *amęnitatem* 243.19, *cæptum* 231.32, 246.49, 252.54, *cæpit* 246.5, *cępit* 249.13, *cæpere* 248.40–41, *cęptas* 246.26, *cæptam* 251.40, *fædasque* 243.30, *cænationem* 243.53, *pænas* 247.8, 247.43
- œ for æ: *cœcamque* 236.23, *cœcis* 238.43, 248.4, *cœci* 248.4
- u for v at the start of a word: *uides* 233.14, *uita* 235.12, *ubi* 237.7, *uix* 239.24, 246.41, *ue* 244.6, *uiri* 244.14, 248.33, *uocitantur* 246.21, *unoque* 248.12, *uiros* 249.35, *uirum* 250.23
- Stops: *omnes. publico* 229.18 and *genere. Michaelis* 250.22, a stop where the sense wants a comma or nothing; *dederat, Is* 239.52, a comma where it wants a stop; *superimposita inde* 244.17, a missing stop; *pecuniaue: quam* 245.48, a colon for a comma
- Semicolons that cut a sentence in two, all through the book. Examples: 229.22, 229.28, 230.41, 235.6, 237.40, 239.8, 249.14

## Wording: nothing like *Præturam* in this book

The script found no change of wording of substance. These differ in the OCR of one or two printings. **No decision needed now**; Florence gives good sense in all of them.

- p. 230.50 *assignat*: *assignauit* in Antwerp
- p. 238.17 *adspectu*: *aspectu* in Cologne and Antwerp
- p. 241.41 *concilio*: *consilio* in Antwerp
- p. 245.47 *exstant*: *existant* in Cologne and Antwerp
- p. 247.39 *inuocentur*: *inuocantur* in Cologne and Antwerp
- p. 249.22 *cognomine*: *nomine* in Cologne and Antwerp
- p. 249.32 *Indiam*: *Indicam* in Cologne and Antwerp

## Unverified

- The least certain readings are *die Romæ* 235.24 and *prætore,* 228.25 (item 1) and *afflictos;* 234.28. A third copy of Florence would settle them, and would show which state of pp. 241–250 (item 2) is the commoner.
- I did not compare the two copies letter by letter for other differences of the kind in item 2. The ones listed are those I came on in reading Granada against the read lines of Rome.
- The reading in Granada was one pass by eye. A small slip in a stop is the likeliest thing to have been missed. The phase 2 proofread should use both copies.
- Not every place the readers marked `unclear` was enlarged. Many small commas were checked only in the pass through Granada.
- The other printings are cited from OCR, not from their page images. That OCR prints ſ as f and loses tildes, so it is no evidence for either. Accents, hooked e and most *ii* / *ij* were not compared with them.
- That *Chia* is Chinese and *Vo* and *Dairi* Japanese rests on Maffei's context and general knowledge; I looked up no source. The modern names in the section list (Bardez, Mannar, Nobunaga, Faria and the rest) are from general knowledge too, for orientation only.
