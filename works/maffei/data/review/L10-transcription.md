# Book 10: the printed text, for approval (gate 1)

*Prepared 2026-12-23. All five items accepted and applied 2026-12-23: `text/orig/L10.xml` is the approved text. As prepared: the draft, `data/review/L10-orig.xml`, is built from the read lines as they stand, with p. 192 in its place and the
section cuts of item 4, and passes the TEI check. It does not have the corrections of items 2–3. A trial build with them also passes.
The seven places of item 2 were checked a second time on enlarged crops (both copies, except p. 192): all hold.*

**Five decisions.** Item 1 is p. 192, taken from the Granada copy; item 2 seven corrections to the read lines; item 3 the page number of p. 191;
item 4 the sections; item 5 the text itself. "Accept as recommended" covers all five.

**What was read.** Florence 1588, pp. 187–205 (archive.org images 197–214, the "Rome copy", and p. 192 from the Granada copy): 19 pages, 920 printed
lines, 57 margin letters, one printed paragraph, 12 lines with „ in the margin, no marginal notes, one word marked as foreign.
The readers recorded 519 doubts, most of them routine. For this summary I read the whole book for sense, compared its
words and its stops by script with the OCR of Cologne 1589, Venice 1589 and Antwerp 1605, and went through all 19 pages by eye in the
**Granada copy**. I then looked at enlarged crops of the words with *ii* or *ij*, of most of the full stops before a small letter or *&* and of many words with an accent or a hooked e
(Granada), and of about 60 doubtful places (both copies side by side, except on p. 192).

Places are given as page and row of the read file. All Apply lines are for `works/maffei/data/witnesses/read/L10/` (p. 192 is in its
subfolder `granada/`); each was checked to match exactly once, in the line named. On acceptance the matching notes in the `.doubts.tsv`
files should be updated too.

## For your decision

### 1. Page 192, from the Granada copy

*What the files say.* The archive.org scan has no p. 192: image 201 is p. 191 and image 202 is p. 193. The page was read from the University of
Granada's copy (`sources/maffei/granada-1588/A-006-165.pdf`, PDF page 100, left half). The reader's note (`granada/p192-note.md`) compared pp. 191 and 193 in both copies
and found the same lines and line ends, so it is the same setting of the type. The text runs on at both joins: p. 191 ends *Iu-* and p. 192 begins *daicis*; p. 192 ends *extem-* and p. 193 begins
*plo dedantur.* I read p. 192 again in Granada against the read lines. All its words agree; one stop is corrected in item 2.

**Recommended: take it in as p. 60 was in book 3 (decided 21).**

- It is an ordinary page of the text, between images 201 and 202, with its printed number 192.
- Its page break links to the Granada record (<https://digibug.ugr.es/handle/10481/3979>), and the file's header names the copy. The draft already does both.
- The colophon credits the Granada copy, as for p. 60.

**Apply:** when the page files are gathered into `read/L10.read.tsv`, put all the rows of `granada/p192.tsv` between those of `n0201.tsv` and `n0202.tsv`.

**Decision:** 2026-12-23, Nathan: "Accept both". Applied the same day.

### 2. Seven corrections to the read lines

**Recommended: accept all seven.** Three are wrong letters in the reading, three are stops, one is an accent.

| Place | Read line | Granada copy | Rome copy | Other printings (OCR) |
|---|---|---|---|---|
| p. 194.3 | *(quippe asi-* | *ali-*: a clear *l* | the letter runs into the dot of the *i* and looks like ſ | *alicubi* in all three |
| p. 196.12 | *è Lusitanis* | *ê*, a circumflex | the same | not compared |
| p. 197.15 | *Sariagum* | *Siriagum*: a clear *i* with its dot | blurred | *Siriagum* in all three |
| p. 197.17 | *sanxit: is* | a round full stop; above it only small ragged specks, like others along the line | a full stop, with a faint upright streak above it, not a round dot | full stop in all three |
| p. 201.54 | *conuersæ; qua* | a colon: two round dots, no tail | two dots; under the lower one a faint grey shade, which made it look like a semicolon | colon in Cologne and Venice, comma in Antwerp |
| p. 205.41 | *vectigalium* | *vestigalium*: after the blot stands the joined ſt, one arch with no loop | the same | *vectigalium* in all three |
| p. 192.50 | *perstarent, pauci* | blotted, but a semicolon (below) | page missing | semicolon in all three |

- ***vestigalium* 205.41:** seven lines up, in *vectigalia* 205.34, the ct has a round loop over it. Here there is only the plain arch of ſt. The same blot is in both copies, so it was made in printing.
  It is a misprint for *vectigalium*: the printed text keeps it, and the reading text will have *vectigalium* whatever you decide.
- ***perstarent* 192.50, the least certain:** ink from the back of the leaf covers this place. I laid p. 191 over it in mirror image: the *m* of a word there accounts for part of the black, but not for a dot at the top and a tail at the foot. Those are the page's own, and make a semicolon.
- ***ê* 196.12:** printed as the type has it, like *ê vicinis* 107.42 (decided 23).

**Apply:**
- `n0203.tsv` line 3: `asi-` → `ali-`
- `n0205.tsv` line 12: `è Lusitanis` → `ê Lusitanis`
- `n0206.tsv` line 15: `Sariagum` → `Siriagum`
- `n0206.tsv` line 17: `sanxit: is` → `sanxit. is`
- `n0210.tsv` line 54: `conuersæ; qua` → `conuersæ: qua`
- `n0214.tsv` line 41: `vectigalium` → `vestigalium`
- `p192.tsv` line 50: `starent, pauci` → `starent; pauci`

**Decision:** 2026-12-23, Nathan: "Accept both". Applied the same day.

### 3. The number of p. 191

The Rome copy prints **181** at the head of this page, the Granada copy **191**. Both are quite clear. The number was changed while the sheets were being printed; the scans do not show which came first.

**Recommended: give 191.** It is printed in a copy of this edition, it is the right number, and book 9 already has a p. 181. This differs from p. 61, which kept its wrong number 67 (decided 21), because there both copies have the error.
The alternative is to keep 181, as our base scan has it; we would still cite the page as 191.

**Apply:**
- `n0201.tsv` line 1: `181` → `191`

**Decision:** 2026-12-23, Nathan: "Accept both". Applied the same day.

### 4. The 71 sections

Florence prints book 10 as one paragraph, so every cut after the first is ours. There was no list of cuts for this book; the one
below is my proposal. The sections run from 76 to 213 words, 139 on average. Every one begins with a capital after a full stop. **Recommended: accept the
71 as listed below.** Once approved, the numbers are fixed. The doubtful ones:

- **188.32 *Eodem tempore*, keep** (76 words): Pereira's defeat at Chaul is a separate event from what comes before and after.
- **191.25 *Sub hæc*, keep** (84 words): the peace with Tidore and the death of Boahates. Without the cut the section before it would have almost 300 words.
- **196.46 *Dum hęc*, keep whole** (210 words). It could be cut at 196.54 *Cæterum*, after Tabarias's death, but that leaves about 75 words before it.
- **200.22 *Vti iusserat*, keep whole** (207 words): the fort and the town fall in one rush. It could be cut at 200.29 *Ibi Galuanus*.
- **Six more have over 200 words** (189.33, 191.4, 195.24, 198.10, 198.45, 200.42): each is one treaty, one scene or one portrait.
- **Six more have 90 to 98 words** (187.34, 193.15, 196.14, 197.41, 201.26, 203.3): each is a step of its own in the story.

**Apply:** `L10-sections.tsv` holds the list (page, row, first words, what); the draft has all 71 cuts. Two rows give only
part of the opening word, because the line ends there (190.42 *Mauri-*, 196.35 *Mo-*).
The first line of the book already has its paragraph mark (`par`), so nothing is to be added there.

**Decision:** 2026-12-23, Nathan: "Accept both". Applied the same day.

### 5. The printed text

**Recommended: approve it, with items 1–4 as decided** (*approved for now*). Then the corrections go into the read lines, the 19
page files and the cuts are gathered into `read/L10.read.tsv`, and `python -m pipeline orig maffei L10` writes `text/orig/L10.xml`.

**Decision:** 2026-12-23, Nathan: "Accept both". Applied the same day.

## The sections

| Section | Starts | First words | What |
|---|---|---|---|
| L10.0 | p. 187 | *HISTORIARVM INDICARVM* | The book's title |
| L10.1 | p. 187.7 | *AT Nonnius* | (printed paragraph) Nuno da Cunha takes office and sends out his captains |
| L10.2 | p. 187.21 | *Mahometani oppidum* | Rander and its people |
| L10.3 | p. 187.34 | *Sylueria ad* | António da Silveira enters the river; Surat burned; the first clash |
| L10.4 | p. 188.8 | *Tum egressi* | Rander stormed |
| L10.5 | p. 188.19 | *Expleri quamuis* | Ships and town burned; Daman and Agashi raided; Bombay |
| L10.6 | p. 188.32 | *Eodem tempore* | Pereira of Chaul's rash defeat |
| L10.7 | p. 188.40 | *Interea Malabaricæ* | Silveira before Calicut; the city fired |
| L10.8 | p. 188.51 | *Inde Sylueria* | The pepper trade blocked; Mangalore destroyed |
| L10.9 | p. 189.17 | *Per eosdem* | Mustafa and Sofar besiege Aden; Heitor da Silveira arrives |
| L10.10 | p. 189.33 | *Dein pluribus* | Aden's treaty and its breach |
| L10.11 | p. 189.53 | *Cum hęc* | The Moluccas: Tidore rebuilt; both sides weak |
| L10.12 | p. 190.14 | *Sed huic* | No help from Malacca or India; Castro's failed mission |
| L10.13 | p. 190.29 | *Ita, Menesio* | The parties and their allies |
| L10.14 | p. 190.42 | *Mauricæ sunt* | The Moro islands; Meneses takes Tidore |
| L10.15 | p. 191.4 | *Inde ad* | The terms with the Spaniards |
| L10.16 | p. 191.25 | *Sub hæc,* | Peace with Tidore; Boahates dies |
| L10.17 | p. 191.33 | *Suffectus in* | Aialus is king; the end of Vaiacus |
| L10.18 | p. 191.51 | *Accessit ad* | The Chinese pig; Vaidua jailed |
| L10.19 | p. 192.9 | *Vulgata dein* | Vaidua insulted with bacon |
| L10.20 | p. 192.25 | *Vaidua, ignominiæ* | He goes into exile; food is cut off |
| L10.21 | p. 192.39 | *Cum nihil* | The fight at Tabona |
| L10.22 | p. 192.51 | *Horum conspectu* | The headman and the dogs |
| L10.23 | p. 193.15 | *Atrox et* | Aroezius and Catabrunus conspire |
| L10.24 | p. 193.24 | *Hisce de* | The plot betrayed; Aroezius beheaded; the queen flees |
| L10.25 | p. 193.40 | *Interea Consaluus* | Gonçalo Pereira at Borneo |
| L10.26 | p. 193.49 | *Inde Pereria* | He takes over, sends Meneses to India and brings the people back |
| L10.27 | p. 194.7 | *Post hæc,* | The clove trade enforced; Lopes and Fonseca |
| L10.28 | p. 194.21 | *Verum cęteros* | The plotters turn to the Ternatans |
| L10.29 | p. 194.30 | *Venisse nouum* | What they say against Pereira |
| L10.30 | p. 194.42 | *Hęc, et* | The queen's council |
| L10.31 | p. 194.51 | *Vixdum vita* | Her complaints and her plan |
| L10.32 | p. 195.11 | *Haud magni* | The plot laid |
| L10.33 | p. 195.24 | *Maxime opportunum* | Pereira killed; the plot fails |
| L10.34 | p. 195.45 | *Sub hæc,* | Fonseca made captain; Aialus freed |
| L10.35 | p. 196.3 | *Aialo regnante,* | Aialus deposed for Tabarias |
| L10.36 | p. 196.14 | *Ita, domestico* | Fonseca's fears; Ataíde succeeds him |
| L10.37 | p. 196.24 | *Momoia est* | The ruler of Momoia baptized |
| L10.38 | p. 196.35 | *Momoiam redeunti,* | Vaz and Alvares; the mission |
| L10.39 | p. 196.46 | *Dum hęc* | Tabarias sent to India; Aerius made king |
| L10.40 | p. 197.13 | *Ac per* | Pinto's treachery at Siriagum |
| L10.41 | p. 197.27 | *Hasce ob* | The league of the kings; the Ternatans leave the city |
| L10.42 | p. 197.41 | *Maritima primum* | Ambushes; Ternate burned; Vaz killed |
| L10.43 | p. 197.51 | *Pessimum verò* | Catabrunus attacks Momoia |
| L10.44 | p. 198.10 | *Nocte dein,* | John of Momoia kills his family; his answer |
| L10.45 | p. 198.30 | *Hæc, et* | Famine and siege in Ternate |
| L10.46 | p. 198.45 | *Eduardi, cuius* | António Galvão and his preparations |
| L10.47 | p. 199.12 | *Cum hoc* | His arrival; order restored |
| L10.48 | p. 199.25 | *Ad Tidorem* | The kings at Tidore reject peace |
| L10.49 | p. 199.40 | *Naues habebat* | He sails to Tidore; the plan |
| L10.50 | p. 199.52 | *Galuanus interea,* | The night march |
| L10.51 | p. 200.10 | *Ante alios* | Aialus's fight and fall |
| L10.52 | p. 200.22 | *Vti iusserat,* | Fort and town taken and burned |
| L10.53 | p. 200.42 | *Minutis dein* | The league breaks up; peace with Tidore |
| L10.54 | p. 201.9 | *Inde aduersus* | Mutiny over the cloves; desertion |
| L10.55 | p. 201.26 | *At Galuanus,* | The Ternatans won back |
| L10.56 | p. 201.35 | *Galuanum orabant,* | He refuses the kingdom; Aerius accepted; peace all round |
| L10.57 | p. 201.53 | *Post hæc,* | The towns rebuilt |
| L10.58 | p. 202.17 | *Per idem* | Vinagre beats the pirate |
| L10.59 | p. 202.27 | *Hanc lætam* | Azevedo's victory at Amboina |
| L10.60 | p. 202.42 | *Iisdem fere* | The Papuan islands; Macassar described |
| L10.61 | p. 203.3 | *Ex hac* | The embassy of the two brothers |
| L10.62 | p. 203.12 | *Macazares confestim* | Castro baptizes at Cetiganum and Siligan |
| L10.63 | p. 203.25 | *In eadem* | Three more kings; the seminary |
| L10.64 | p. 203.42 | *Eodem Prætore* | The first bishop; gaps in the sources |
| L10.65 | p. 203.54 | *Inter cæteros* | Azedecan gives up Bardez and Salsette |
| L10.66 | p. 204.17 | *Multa visuntur* | The temple houses; the fort of Rachol |
| L10.67 | p. 204.28 | *Tum vero* | Soliman's ambush |
| L10.68 | p. 204.45 | *Ea re* | Pereira's speech |
| L10.69 | p. 205.5 | *Inter hæc* | The charge |
| L10.70 | p. 205.19 | *Fusos inde* | Rout and triumph |
| L10.71 | p. 205.30 | *At Azedecan,* | Carnabec beaten; peace |

## Settled without you

No change to the read lines in any of these. "Both copies" means Rome and Granada.

- **ſ or f:** *sata* 188.26 and *serebantur* 190.40 have ſ, with no crossbar in either copy; *affutura* 195.9 has ff.
- **Misspelt on the page, clear in both copies:** *præcipti* 194.27; *alter,, alter* 203.5 (two commas); *difficulatibus* 204.49; *Pæcipuum* 187.30.
- ***præruptas* 200.25:** the *r* touches the *u*, but the word is as read.
- ***aperta ui* 193.25:** printed close together, as if *apertaui*, in both copies. The line is tightly set and the sense needs two words. Kept as two.
- ***tampoi* 193.46: keeps its mark, `und`.** Maffei calls it a native word (*patrio vocabulo*), names no language, and gives it no Latin ending, so decided 4 applies, as for *xa* and *Cabim* in books 3 and 5.
  The other native words have Latin endings or are names, and stay unmarked: *Naiteas* 187.22, *cotiæ* 188.24, *serafinum*, *serafini* 189.44–45, *caphuram*, *agallochum* 193.44–45, *caracoras* 202.20, *Raciolum* 204.27, *Bardor* 204.25.
- **The „ marks:** 204.46–54 and 205.3–5, twelve lines, the same in both copies. They cover Pereira's speech.
- **Page ends and margin letters:** no catchword was read as text; every page runs on to the next. D–F stand on the left-hand pages, A–C on the right-hand ones, 57 in all.
- **Commas in Rome that look like semicolons in Granada:** *ferax,* 187.24, *cæteri,* 188.9, *gerebantur,* 189.18, *odio,* 189.51, *conatus,* 190.28, *procederet,* 191.42, *religio,* 191.54, *facto,* 193.17, *horrere,* 198.21, *facta,* 198.46, *Rades,* 201.50, *hæc,* 201.53, *so,* 202.12, *frater,* 202.23, *riam,* 202.28.
  In Granada a speck stands above the comma; Rome has none. Kept as commas.
- **Other doubtful stops, kept as read:** *incidit:* 188.36, *telis,* 192.45, *prostaret.* 192.37, *postulat.* 192.54, *edictis,* 194.33, *consueuerant,* 195.45, *coortæ:* 197.47, *inuasit:* 197.52, *profectus,* 197.53, *scenderet.* 199.16, *quatuor:* 199.41, *iacit.* 199.46, *postulabant.* 201.13, *poterat;* 201.14, *ferrent;* 203.39.
- ***fortis;* 192.48:** the upper dot stands a little higher than in the sure semicolon *efflagitare;* 192.43, but the lower mark has a tail. Kept as a semicolon; Cologne and Venice have a colon.
- ***a populo* 194.43, *a scribis* 201.18:** no accent in Rome; the mark in Granada is a speck.
- ***ii* and *ij*, accents and hooked e:** otherwise as read.
- **Abbreviations written out:** *&*, *-q.*, the tilde for *m* or *n*.
- **Left out:** running heads, catchwords, signatures, ornaments, the closing line *Libri decimi Finis.*

## Likely misprints kept in the printed text (for phase 2)

- ***Pæcipuum* 187.30** for *Præcipuum*; ***præcipti* 194.27** for *præcipiti*; ***difficulatibus* 204.49** for *difficultatibus*. The other three printings have all three words right
- ***alter,, alter* 203.5**: a comma too many
- ***vestigalium* 205.41** for *vectigalium* (item 2)
- ***Cędetur* 205.4** for *Cedetur*; ***cæcidit* 205.21** for *cecidit*; ***væniret* 199.18** for *veniret*; ***prætiosæ* 188.19** for *pretiosæ*
- ***cœcus* 189.50** for *cæcus*; ***cœmentitias* 202.7** for *cæmentitias*
- æ for œ: *cæpit* 191.42, 193.9, 193.19, 204.15, *cæptus* 192.33, 200.10, 200.43, *cæpti* 198.41, *cæpta* 199.17, 205.14, *fædum* 197.14, *fædus* 201.21
- u for v at the start of a word: *uictoria* 188.27, *uisum* 192.22, 199.48, *ui* 193.25, *unum* 192.35, *urbem* 196.45, *ubi* 197.45
- *a* without its accent: 194.43, 201.18
- *Vaigamano Vaigeo* 197.30: no comma between what may be two names
- One man or two: *Didacum* 187.16, but *Iacobus Sylueria* 188.40. Not checked further
- Semicolons that cut a sentence in two. Book 10 has them all through, often after a *cum* or *si* clause (*videre; Fernandus* 191.12, *cerneret;* 191.43, *certatur; Vaiacus* 191.48). They look like the printer's habit, not slips. The clearest:
  187.35, 188.18, 189.4, 191.4, 191.12, 191.30, 191.43, 191.48, 191.49, 193.9, 193.10, 193.14, 193.41, 194.5, 194.13, 194.17, 194.26, 194.27, 194.29, 194.41, 194.43, 194.45, 195.6, 195.8, 195.17, 195.22, 195.24, 195.31, 195.43, 196.19, 196.27, 196.31, 196.33, 196.39, 196.46

## Wording: nothing like *Præturam* in this book

The script found no change of wording of substance. These differ in the OCR of one or two printings. **No decision needed now**; Florence gives good sense in all of them.

- p. 190.53 *bipertito*: *bipartito* in Cologne and Antwerp
- p. 188.11–12 *arcto*: *arto* in Cologne and Antwerp
- p. 192.31 *è tabernis*: *à* in Venice
- p. 195.5 *ipsimet*: *ipsemet* in Venice
- p. 195.18 *luco*: *loco* in Antwerp
- p. 199.8 *omnis*: *omnia* in Venice
- p. 199.49 *ab hoste*: *ad* in Cologne (may be the OCR)
- p. 191.17 *Bacianio*: *Baciano* in Antwerp
- p. 205.30 *iccirco*: *idcirco* in Antwerp
- Not found in Antwerp's OCR: *ac* 195.28, *à* 202.48, *tribus* 203.16, *si* 203.49

The list of differences already known (`data/calibration/collation-1588-1589.md`) has nothing for these pages.

## Unverified

- The least certain readings are *perstarent;* 192.50 (item 2) and *fortis;* 192.48. The Rome copy has no p. 192, so only a third copy of Florence would settle them. After those, *sanxit.* 197.17.
- The reading in Granada was one pass by eye, and the enlarged sheets did not show the end of every long word. A small slip in a stop is the likeliest thing to have been missed. The phase 2 proofread should use both copies.
- The other printings are cited from OCR, not from their page images. That OCR prints ſ as f and loses tildes, so it is no evidence for either. Accents, hooked e and *ii* / *ij* were not compared with them.
- The modern names in the section list (Rander, Surat, Daman, Agashi, Mangalore, Galvão, Ataíde, Macassar, Bardez, Rachol and the rest) are from general knowledge, for orientation only.
