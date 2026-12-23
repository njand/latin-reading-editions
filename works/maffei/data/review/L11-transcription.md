# Book 11: the printed text, for approval (gate 1)

*Prepared 2026-12-23. All three items accepted and applied 2026-12-23: `text/orig/L11.xml` is the approved text. As prepared: the draft, `data/review/L11-orig.xml`, is built from the read lines as they stand, with the section cuts of item 2,
and passes the TEI check. It does not have the corrections of item 1. A trial build with them also passes.*

**Three decisions.** Item 1 is ten corrections to the read lines, item 2 the sections, item 3 the text itself. "Accept as recommended" covers all three.

**What was read.** Florence 1588, pp. 206–227 (archive.org images 215–236, the "Rome copy"): 22 pages, 1,055 printed
lines, 64 margin letters, one printed paragraph, 19 lines with „ in the margin, no marginal notes, one word marked as foreign.
The readers recorded 616 doubts, most of them routine. For this summary I read the whole book for sense, compared its
words and its stops by script with the OCR of Cologne 1589, Venice 1589 and Antwerp 1605, and went through all 22 pages by eye in the
**Granada copy**. I then looked at enlarged crops of the words with *ii* or *ij*, of the full stops before a small letter or *&* and of the words with an accent or a hooked e
(Granada), and of the doubtful places in both copies side by side.

Places are given as page and row of the read file. All Apply lines are for `works/maffei/data/witnesses/read/L11/`; each was checked to match exactly once, in the line named. On acceptance the matching notes in the `.doubts.tsv`
files should be updated too.

The ten places of item 1 were checked a second time on enlarged crops of both copies: all hold, *vocaret* 214.19 with the least certainty.

## For your decision

### 1. Ten corrections to the read lines

**Recommended: accept all ten.** Five are wrong letters in the reading, five are stops.

| Place | Read line | Granada copy | Rome copy | Other printings (OCR) |
|---|---|---|---|---|
| p. 214.19 | *vocarent.* | *vocaret*, with nothing above it | *vocaret*, with a short dark stroke above, between *e* and *t* | *vocaret* in all three |
| p. 216.54 | *Zebirum* | *Zebitum*: a clear *t* | *t* too | *Zebitum* in all three |
| p. 219.17 | *Paticcus* | *Patiecus*: an *e* with a broken bar | looks like *c* | *Patiecus* in all three |
| p. 221.37 | *maritimæ* | *matitimæ*: a clear *t* | the same | *maritimæ* in all three |
| p. 222.22 | *Casirius* | *Castrius*: the joined ſt, one arch | blurred; looks like ſi | *Castrius* in all three |
| p. 213.9 | *solicitus. id* | a comma | a comma | comma in all three |
| p. 210.10 | *posuit; inde* | a colon: two round dots | upper dot as high as a colon's; the lower one has a short tail | colon in all three |
| p. 210.17 | *subiit; ac* | a colon: two round dots | the same as 210.10 | colon in all three |
| p. 218.15 | *Solimano;* | a comma, nothing above it | a comma with a blurred grey mark above it | comma in all three |
| p. 225.8 | *bella; pellucidum* | a comma, nothing above it | a comma with a paler dot above it | comma in all three |

- ***vocaret* 214.19, the least certain:** the sense is singular (*quam mox Prætor ad occidionem vocaret*). The stroke in Rome is not ink from the back of the leaf: I laid p. 213 over it in mirror image and nothing stands there.
  But it is not over the *e*, where a tilde belongs, and Granada has no trace of it. I take it for a stray mark. If it is a tilde, the read line is right and *vocarent* is a misprint of that copy.
- ***matitimæ* 221.37:** compared with the *r* of *terrore* 221.51, in both copies the letter is a *t*. It is a misprint for *maritimæ*: the printed text keeps it, and the reading text will have *maritimæ* whatever you decide.
- ***Patiecus* 219.17:** the same name is clear as *Patiecum* at 216.27. In Granada part of the bar of the *e* is there.
- ***Zebitum* 216.54:** the next pages have *Zebito* 217.5, *Zebitum* 219.43 and *Zebitano* 226.5.
- **The colons 210.10 and 210.17:** the sure colon *cepit:* 210.18 looks the same in Granada; the sure semicolon *vallum;* 210.11 has a real tail. The short tails in Rome are not explained; I follow Granada.
- ***Solimano,* 218.15:** laid over in mirror image, the first letter of a line of p. 217 (*te*, row 15) falls on the grey mark, so it is ink from the back. The dot at 225.8 is probably the same (a letter of p. 226 falls near it), but that is less sure.

**Apply:**
- `n0219.tsv` line 10: `posuit; inde` → `posuit: inde`
- `n0219.tsv` line 17: `subiit; ac` → `subiit: ac`
- `n0222.tsv` line 9: `solicitus. id` → `solicitus, id`
- `n0223.tsv` line 19: `vocarent` → `vocaret`
- `n0225.tsv` line 54: `Zebirum` → `Zebitum`
- `n0227.tsv` line 15: `Solimano;` → `Solimano,`
- `n0228.tsv` line 17: `Paticcus` → `Patiecus`
- `n0230.tsv` line 37: `maritimæ` → `matitimæ`
- `n0231.tsv` line 22: `Casirius` → `Castrius`
- `n0234.tsv` line 8: `bella; pellucidum` → `bella, pellucidum`

**Decision:** 2026-12-23, Nathan: "Accept both". Applied the same day.

### 2. The 82 sections

Florence prints book 11 as one paragraph, so every cut after the first is ours. There was no list of cuts for this book; the one
below is my proposal. The sections run from 71 to 224 words, 137 on average. Every one begins with a capital after a full stop. **Recommended: accept the
82 as listed below.** Once approved, the numbers are fixed. The doubtful ones:

- **222.33 *Hoc rerum*, keep** (71 words): the governor's death and his successor. It belongs neither to the Moluccas before it nor to Persia after it.
- **218.41 *Inde cum*, keep whole** (224 words): Barbara and her dying son. It could be cut at 218.52 *Cui parens*, but that would part her answer from his request.
- **216.50 *Solimanus, lustratis*, keep whole** (215 words): the voyage and the murder at Aden. It could be cut at 217.5 *Ab Zebito*, which leaves about 75 words before it.
- **210.38 *Inde victor*, keep whole** (210 words): peace with the Portuguese, then the two enemies that made Badur want it. It could be cut at 210.45 *Duo tum*.
- **208.50 *Eadem ęstate*, keep whole** (206 words): one run of raids.
- **211.34 *Ergo ad*:** the siege of Chitor needs a cut somewhere, and this is the only capital near its middle.
- **Eleven more have 83 to 99 words** (208.34, 208.43, 219.9, 219.35, 220.21, 221.21, 221.30, 222.25, 223.26, 225.9, 225.18): each is a step of its own in the story.

**Apply:** `L11-sections.tsv` holds the list (page, row, first words, what); the draft has all 82 cuts. Some rows give only
part of the opening word, because the line ends there (207.16 *Inde cę-*, 211.47 *Sulta-*, 215.12 *Badu-*, 219.43 *Ca-*, 222.52 *Ty-*).
The first line of the book already has its paragraph mark (`par`), so nothing is to be added there.

**Decision:** 2026-12-23, Nathan: "Accept both". Applied the same day.

### 3. The printed text

**Recommended: approve it, with items 1–2 as decided** (*approved for now*). Then the corrections go into the read lines, the 22
page files and the cuts are gathered into `read/L11.read.tsv`, and `python -m pipeline orig maffei L11` writes `text/orig/L11.xml`.

**Decision:** 2026-12-23, Nathan: "Accept both". Applied the same day.

## The sections

| Section | Starts | First words | What |
|---|---|---|---|
| L11.0 | p. 206 | *HISTORIARVM INDICARVM* | The book's title |
| L11.1 | p. 206.7 | *DVM hæc* | (printed paragraph) Nuno da Cunha gathers his fleet at Chaul and sends agents ahead to Diu |
| L11.2 | p. 206.22 | *Ab Ciaulo* | The fleet sails; the island of Betel and its fort |
| L11.3 | p. 207.3 | *Dux ipse,* | The parley fails; the garrison kill their families and swear to die |
| L11.4 | p. 207.16 | *Inde cęci* | The fort is stormed |
| L11.5 | p. 207.28 | *Cæterum vnius* | One defender's death; the losses; eight days at the island |
| L11.6 | p. 207.39 | *Ea mora* | Mustafa and Sofar reach Diu and prepare it for a siege |
| L11.7 | p. 208.4 | *Nonnius, vti* | Nuno reaches Diu without news from his agents |
| L11.8 | p. 208.19 | *Hisce rebus* | The attack from the sea fails |
| L11.9 | p. 208.34 | *Hoc tam* | Nuno withdraws; Saldania burns Goga |
| L11.10 | p. 208.43 | *Goæ hyems* | The fort at Chale |
| L11.11 | p. 208.50 | *Eadem ęstate,* | Silveira's raids on the coast; Mangalor destroyed |
| L11.12 | p. 209.17 | *Eo adiumento* | Nuno turns against Bassein |
| L11.13 | p. 209.28 | *Bazaini tum* | The defences of Bassein; the march past them |
| L11.14 | p. 209.41 | *Scilicet in* | No one is hit under fire; Tocan is beaten and the fort taken |
| L11.15 | p. 210.6 | *Multum ibi* | Bassein razed; Estêvão da Gama takes Ugentana |
| L11.16 | p. 210.21 | *Sub hæc,* | Martim Afonso de Sousa takes Daman |
| L11.17 | p. 210.38 | *Inde victor* | Badur cedes Bassein for peace; his two enemies, Sanga and the Mogors |
| L11.18 | p. 211.5 | *Apparatus autem* | Badur's army |
| L11.19 | p. 211.24 | *Cum hisce* | Badur camps before Chitor |
| L11.20 | p. 211.34 | *Ergo ad* | The siege towers; the queen flees and the townspeople burn themselves |
| L11.21 | p. 211.47 | *Sultanus vrbem* | Badur's triumph and his defeat; his envoys to Soliman |
| L11.22 | p. 212.11 | *Hoc in* | Badur offers a fort at Diu |
| L11.23 | p. 212.22 | *Annus tum* | The fort at Diu is built |
| L11.24 | p. 212.39 | *Simul, ad* | Varivene; the Mogor goes home |
| L11.25 | p. 212.52 | *Per eosdem* | Diogo Botelho in disgrace |
| L11.26 | p. 213.11 | *Iuncta per* | Botelho sails to Lisbon in a small bireme |
| L11.27 | p. 213.30 | *Compositis vtcunque* | Sousa defends Cochin against the Zamorin |
| L11.28 | p. 213.41 | *Inter hæc,* | Badur plots against the Portuguese |
| L11.29 | p. 213.52 | *Prætor, pluribus* | Nuno comes to Diu and shams illness; Badur visits him |
| L11.30 | p. 214.13 | *Vbi ad* | Badur on the flagship; he leaves unharmed |
| L11.31 | p. 214.27 | *At Nonnius,* | The fight round Badur's boat; Manuel de Sousa is killed |
| L11.32 | p. 214.36 | *In eo* | Badur's death |
| L11.33 | p. 214.54 | *Ita, opulentus* | The city in panic is calmed by Sofar |
| L11.34 | p. 215.12 | *Badurij mors,* | Badur's character |
| L11.35 | p. 215.26 | *Sublato Sultano,* | The island passes to the Portuguese; the fort strengthened |
| L11.36 | p. 215.37 | *Dum hæc* | The man of 335 years; António Silveira left in command |
| L11.37 | p. 215.50 | *Vulgato Sultani* | The new king; Sofar stirs up war |
| L11.38 | p. 216.8 | *Pari ferme* | The siege begins; Silveira tries to hold the island |
| L11.39 | p. 216.22 | *Dein, cum* | The Portuguese withdraw into the fort |
| L11.40 | p. 216.38 | *Dum hæc* | The Ottoman fleet under Soliman |
| L11.41 | p. 216.50 | *Solimanus, lustratis* | Soliman at Zebit and Aden; the king of Aden hanged |
| L11.42 | p. 217.18 | *Vrbe dein* | Soliman makes for Diu; his line of battle |
| L11.43 | p. 217.33 | *Vt in* | Silveira's speech |
| L11.44 | p. 217.44 | *Fessis in* | Silveira's preparations; the first attack |
| L11.45 | p. 218.5 | *Per eosdem* | Soliman at Madrafaba; Alucan leaves the siege |
| L11.46 | p. 218.17 | *Inter hæc,* | The fire ship |
| L11.47 | p. 218.30 | *Ad eam* | Gouveia burns the fire ship |
| L11.48 | p. 218.41 | *Inde cum* | Barbara and her dying son Christopher |
| L11.49 | p. 219.9 | *Vixdum demortui* | Barbara's second son is killed |
| L11.50 | p. 219.17 | *Cæterum Patiecus* | Pacheco surrenders the Rumi fort; Petreius and the banner of Christ |
| L11.51 | p. 219.35 | *Hinc mira* | The bodies come to the fort's gate; the fate of those who surrendered |
| L11.52 | p. 219.43 | *Capto Rumęo* | The great assault on the fort |
| L11.53 | p. 220.6 | *Vicit nihilominus* | The Turks give up and sail away |
| L11.54 | p. 220.21 | *Turcico amoto* | The fame of the victory |
| L11.55 | p. 220.29 | *Dum Lusitani* | Garcia de Noronha comes as governor; the ship of convicts is lost |
| L11.56 | p. 220.42 | *Præter militares* | The new bishop and his companions; Vincent and the boys |
| L11.57 | p. 221.6 | *At Nonnius* | Nuno dies at sea; peace with Cambay |
| L11.58 | p. 221.21 | *Iacobus Lupius* | Fighting at Bassein |
| L11.59 | p. 221.30 | *Circa idem* | Miguel Ferreira beats the Zamorin's fleet off Ceylon |
| L11.60 | p. 221.39 | *Dum hi* | Galvão in the Moluccas; the kings' edict against converts |
| L11.61 | p. 221.53 | *Post hunc,* | More converts; the love felt for Galvão |
| L11.62 | p. 222.12 | *Ergo, re* | The embassy to keep Galvão; Castro succeeds him |
| L11.63 | p. 222.25 | *Nihil tam* | The Moluccas fall back into disorder |
| L11.64 | p. 222.33 | *Hoc rerum* | Garcia dies; Estêvão da Gama succeeds |
| L11.65 | p. 222.41 | *Per idem* | Help for Thomas of Persia against Reixel |
| L11.66 | p. 222.52 | *Tyrannus, inopinato* | Carvalho refuses a bribe; the tyrant gives himself up |
| L11.67 | p. 223.14 | *Dum hæc* | Gama sails for Suez and loses time |
| L11.68 | p. 223.26 | *Appropinquanti Suezium* | Gama burns the ports; envoys from Abyssinia |
| L11.69 | p. 223.35 | *Fessis rebus* | The Abyssinians ask for help; Cristóvão da Gama chosen |
| L11.70 | p. 223.49 | *Cum hac* | The march inland to Baroa |
| L11.71 | p. 224.9 | *Appropinquanti Lusitano,* | The monks' appeal |
| L11.72 | p. 224.19 | *Gamma, seruis* | Gama's council of war |
| L11.73 | p. 224.34 | *Elisabetha non* | The queen's rock |
| L11.74 | p. 224.47 | *Gamma lætus* | The queen comes down; her dress and train |
| L11.75 | p. 225.9 | *Aduenientem, Gamma* | Gama receives the queen |
| L11.76 | p. 225.18 | *Inde, transacta* | The army marches; two forts taken |
| L11.77 | p. 225.27 | *Maturanti dein* | The first victory over Gradaametes |
| L11.78 | p. 225.43 | *Idem, iterati* | The second victory; both sides winter; Turks sent from Zebit |
| L11.79 | p. 226.9 | *Sensit illico* | The camp is stormed; the powder is fired |
| L11.80 | p. 226.25 | *Gamma, cum* | Cristóvão da Gama taken and killed |
| L11.81 | p. 226.41 | *Caput Gammæ* | Claudius defeats and kills Gradaametes |
| L11.82 | p. 227.3 | *Certa dein* | Peace in Abyssinia; Easter; the honours paid to the dead |

## Settled without you

No change to the read lines in any of these. "Both copies" means Rome and Granada.

- ***Cæso duce* 207.24:** the third letter is an upright with only a trace of a hook, so it can look like *l*. *Cæso* is the only reading that makes sense; Cologne and Venice have it (Antwerp's OCR has *Cælo*).
- ***Citor* 211.29 keeps its mark, `und`.** Maffei cites it as a word of the people's language (*id enim Citor gentis lingua significat*), names no language, and gives it no Latin ending, so decided 4 applies, as for *tampoi* in book 10.
  Elsewhere *Citor*, *Citorem* (210.54, 211.25, 211.50) is the city's name and stays unmarked.
- ***Carualialius* 222.51, 223.12:** clear in both copies. ***Asnafasagaris* 223.34:** ſ, f, ſ in both copies.
- ***Mangadafum* 225.50, *Ofalam* 225.53:** an *f* with its crossbar in both copies.
- ***Christianæ* 220.50:** the C has an inner curl and can look like G. The sure G's on the page (*Galliæ* 220.27, *Garzias* 220.44) have a straight stem with a foot serif at half height; this letter has none. Kept as C.
- ***è Lusitanis* 226.21, *è longa* 226.30:** in Granada specks make the accent look like a circumflex. Rome has a plain grave in 226.30, and in 226.21 a small grave with a smudge above it. Kept as *è*.
- ***à Garzia* 223.16:** the accent is only a dot in both copies. Kept.
- **The „ marks:** 217.35–44, 218.49–52, 218.54 and 219.3–6, nineteen lines, checked in Granada. They cover Silveira's speech and the words of Barbara and her son. Line 218.53, between their two speeches, has none.
- **Page ends and margin letters:** no catchword was read as text; every page runs on to the next. P. 216 ends *ad Zebitum* and p. 217 begins *traiecit*, which is also the catchword. D–F stand on the left-hand pages, A–C on the right-hand ones, 64 in all.
- **Full stops that look like commas, colons or semicolons in Granada** but are plain stops in Rome: *exacta.* 208.43, *perduxerant.* 209.33, *triginta.* 211.8, *sese.* 211.46, *exuitur.* 211.54, *perrumpunt.* 214.41, *Regem.* 215.51, *restituunt.* 219.31, *permittat.* 223.3, *contulit.* 224.24, *esse.* 225.34, *edixit.* 226.12, *effugit.* 226.27, *extulit.* 227.9.
- ***diametro.* 212.28:** a blunt mark with no tail below the line in Rome, a stop with a streak above it in Granada. Kept as a stop, though the sense wants a comma.
- **Colons in Rome that look like semicolons in Granada:** *emissa:* 208.11, *esse:* 208.18, *conditio:* 208.28, *sunt:* 208.32.
- **Commas with a speck above them in Granada:** among them *accito,* 209.27, *turribus,* 209.32, *oppidi,* 212.26, *ætas,* 221.3. Kept as commas.
- **Semicolons clear in Granada where other printings have a comma:** *stetit;* 207.37, *est;* 212.43, *veniret;* 223.7, *haberent;* 224.32, *manipulis;* 226.10. Kept.
- ***ii* and *ij*, accents and hooked e:** as read.
- **Abbreviations written out:** *&*, *-q.*, the tilde for *m* or *n*.
- **Left out:** running heads, catchwords, signatures, ornaments.

## Likely misprints kept in the printed text (for phase 2)

- ***matitimæ* 221.37** for *maritimæ* (item 1)
- æ or ę for œ: *cæpta* 207.24, 212.44, 215.34, 216.34, 225.34, 225.41, *cæpit* 213.43, *cæptus* 225.19–21, *cępta* 219.45, *cęptum* 223.52, 224.27, *męnibus* 210.25, *fæde* 220.18
- u for v at the start of a word: *uasto* 215.34, *uili* 224.23
- *diametro. / Thomæa* 212.28: a stop where the sense wants a comma
- *disposita cum* 211.39: no stop before *cum*
- *assumptis, (quos* 213.16: a comma before a bracket
- *infregit, quæ res* 220.52: a comma where the sense wants a stop or semicolon
- One man, two forms: *Goueam* 216.29 and *Goueanus* 218.30, 218.38; *Thomas* 223.11, *Thoma* 222.42, 222.45, with *Tamasum* given as another form
- Semicolons that cut a sentence in two, all through the book, as in book 10. Examples: 207.6, 208.34, 209.24, 211.31, 211.41, 214.7

## Wording: nothing like *Præturam* in this book

The script found no change of wording of substance. These differ in the OCR of one or two printings. **No decision needed now**; Florence gives good sense in all of them.

- p. 217.5 *Mustafæ*: *Mustafa* in Cologne; p. 217.34 *perquam serena*: *per serena* in Cologne. Both are already in `data/calibration/collation-1588-1589.md`
- p. 216.10 *loci*: *locis* in Antwerp
- p. 217.36 *tum Deo*: *cum* in Antwerp
- p. 219.52 *in fistulam*: *ad* in Cologne
- p. 220.9 *viros*: *vires* in Venice
- p. 220.40 *vehebatur*: *vehebantur* in Venice
- p. 222.10, 222.48 *iccirco*: *idcirco* in Antwerp
- p. 223.43 *concilio*: *consilio* in Antwerp
- p. 226.3 *aut voluntate*: *-que* in Antwerp
- p. 226.36 *ab impotenti*: *ad* in Cologne (may be the OCR)
- p. 208.54 *Cambaicæ*: *Cambaiæ* in Antwerp
- Not found in Antwerp's OCR: *est* 223.53

## Unverified

- The least certain readings are *vocaret* 214.19, the colons 210.10 and 210.17, and the comma at 225.8 (item 1). A third copy of Florence would settle them.
- The reading in Granada was one pass by eye, and the enlarged sheets did not show the end of every long word. A small slip in a stop is the likeliest thing to have been missed. The phase 2 proofread should use both copies.
- Not every place the readers marked `unclear` was enlarged in both copies. Many small commas were checked only in the pass through Granada.
- The other printings are cited from OCR, not from their page images. That OCR prints ſ as f and loses tildes, so it is no evidence for either. Accents, hooked e and *ii* / *ij* were not compared with them.
- The modern names in the section list (Bassein, Daman, Chitor, Gouveia, Estêvão and Cristóvão da Gama and the rest) are from general knowledge, for orientation only.
