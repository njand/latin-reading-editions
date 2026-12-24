# Book 13: the printed text, for approval (gate 1)

*Prepared 2026-12-23. All 3 items accepted and applied the same day: `text/orig/L13.xml` is the approved text. As prepared: The draft, `data/review/L13-orig.xml`, is built from the read lines as they stand, with the section cuts and the paragraph mark of item 2,
and passes the TEI check. It does not have the corrections of item 1. A trial build with them also passes.*

**Three decisions.** Item 1 is ten corrections to the read lines, item 2 the sections, item 3 the text itself. "Accept as recommended" covers all three.

**What was read.** Florence 1588, pp. 254–273 (archive.org images 263–282, the "Rome copy"): 20 pages, 953 printed
lines, 59 margin letters, one printed paragraph, 10 lines with „ in the margin, no marginal notes, no word marked as foreign.
The readers recorded 568 doubts, most of them routine. For this summary I read the whole book for sense, compared its
words and its stops by script with the OCR of Cologne 1589, Venice 1589 and Antwerp 1605, and went through all 20 pages by eye in the
**Granada copy**. I then looked at enlarged crops of the doubtful words and of the doubtful colons and semicolons in both copies side by side.

Places are given as page and row of the read file. All Apply lines are for `works/maffei/data/witnesses/read/L13/`; each was checked to match exactly once, in the line named. On acceptance the matching notes in the `.doubts.tsv`
files should be updated too.

## For your decision

### 1. Ten corrections to the read lines

**Recommended: accept all ten.** Four are turned letters that the clearer copy shows are not turned, five are colons read as semicolons, one is an accent.

| Place | Read line | Granada copy | Rome copy | Other printings (OCR) |
|---|---|---|---|---|
| p. 254.8 | *tyraunis* | *tyrannis*: two clear *n*'s | the first *n* is blurred shut at the foot | *tyrannis* in Venice and Antwerp |
| p. 269.9 | *omuium* | *omnium*: a clear *n* | blurred, looks like *u* | *omnium* in all three |
| p. 271.31 | *flnuius* | *fluuius*: two clear *u*'s, open at the top | the first *u* is blurred shut at the top | *fluuius* in Cologne and Venice |
| p. 272.35 | *uautica* | *nautica*: a clear *n* | blurred, looks like *u* | *nautica* in all three |
| p. 262.38 | *amplissima; prærogatiuam* | a colon: two round dots | a trace of a tail on the lower dot | colon in all three |
| p. 266.11 | *illatum; si* | a colon; a loose speck under it | the lower dot has a short tail | colon in all three |
| p. 266.24 | *plerique; nec* | a colon; the lower dot is nicked | the lower dot has a slight tail | colon in all three |
| p. 267.9 | *obsistere; quoad* | hidden by ink from the back of the leaf | two dots at the height of a colon's | colon in all three |
| p. 254.24 | *tradebantur; fabrum* | upper dot at the height of a colon's; the lower has a short tail | the same | colon in Venice and Antwerp |
| p. 256.18 | *a Mogore* | a small mark over the *a*, where an accent's lower end stands | a speck to the left of the *a*, none over it | *à* in Venice |

- **The four letters:** the readers called these shapes "fairly sure, not certain". Granada is sharp at all four places.
- **The colons:** in this type a colon's two dots are the same size, the upper one level with the top of the small letters. A semicolon's upper dot is smaller and lower, and its comma hangs well below the line
  (sure semicolons: *illatus;* 260.31, *decernatur;* 266.12, *dissipant;* 255.46, *exsequiis;* 262.22). All five have the colon's shape. The short tails look like the two of book 11 (210.10, 210.17), which you accepted as colons.
- **The least certain are *tradebantur* 254.24**, where both copies show the tail, **and *obsistere* 267.9**, where Granada does not help.
- ***à Mogore* 256.18:** the words round it are thinly inked in both copies, and this would be the only *a* without its accent before a word in the whole book. In book 11, *à Garzia* 223.16 was kept with only a dot left of its accent.
  If you want only what is fully visible, drop this line: the reading text has *ā* either way.

**Apply:**
- `n0263.tsv` line 8: `tyraunis` → `tyrannis`
- `n0263.tsv` line 24: `tradebantur; fabrum` → `tradebantur: fabrum`
- `n0265.tsv` line 18: `a Mogore` → `à Mogore`
- `n0271.tsv` line 38: `amplissima; prærogatiuam` → `amplissima: prærogatiuam`
- `n0275.tsv` line 11: `illatum; si` → `illatum: si`
- `n0275.tsv` line 24: `plerique; nec` → `plerique: nec`
- `n0276.tsv` line 9: `obsistere; quoad` → `obsistere: quoad`
- `n0278.tsv` line 9: `omuium` → `omnium`
- `n0280.tsv` line 31: `flnuius` → `fluuius`
- `n0281.tsv` line 35: `uautica` → `nautica`

**Decision:** 2026-12-23, Nathan: "Accept all three" (books 12–14). Applied the same day.

### 2. The 88 sections, and the paragraph mark

Florence prints book 13 as one paragraph, so every cut after the first is ours. There was no list of cuts for this book; the one
below is my proposal. The sections run from 69 to 241 words, 113 on average. Every one begins with a capital after a full stop. **Recommended: accept the
88 as listed below.** Once approved, the numbers are fixed. The doubtful ones:

- **255.44 *Rebus ita*, keep whole** (241 words, the longest): the false gift of Diu and Sofar's letter. The only capital inside it at a full stop is *Si fallat* 256.12, which would cut off the letter's last oath.
- **257.31 *Cum hisce*, keep whole** (197 words): the council's reply and Sofar's answer to it. It could be cut at 257.44 *Hæc Pheus*, which would leave 64 words there.
- **258.34 *Inter hæc*, keep whole** (181 words): it could be cut at 258.40 *Ab vtroque*, which would leave 56 words before it.
- **267.36 *Cum ea manu*, keep** (69 words): the Arab ships and the captives' heads. It belongs neither to the scene at Goa before it nor to Castro's own voyage after it.
- **270.4 *Simon Pheus*, keep whole** (121 words): it joins the killing of the captives to the count of the dead and the guns. A cut at 270.9 *Cæterum in* would leave about 60 words on each side.
- **273.5 *Castrio vita*, keep whole** (103 words): the new governor and the Dominicans. It could be cut at 273.11 *Atque eo*, with 58 and 45 words.
- **Seven more have 72 to 79 words** (255.11, 259.10, 261.52, 264.31, 269.6, 272.42, 272.50): each is a step of its own in the story.

**Apply:** `L13-sections.tsv` holds the list (page, row, first words, what); the draft has all 88 cuts. Some rows give only
part of the opening words, because the line ends there (259.10 *Noctu profe-*, 260.42 *Cæ-*, 262.7 *Quatriduum to-*, 263.45 *Mascarenias tre-*, 267.10 *At Ma-*, 269.39 *Ex-*, 270.4 *Si-*, 271.12 *Patanem in-*, 271.53 *Al-*, 272.42 *Ab Olisi-*).
The first line of the book has no paragraph mark in the read file, though every other book's first line has it. It needs one:
- `n0263.tsv` line 7 (*TRANQVILLA tum Lusitano*), column `mark`: now empty, to be `par`. The draft and the trial build already have it.

**Decision:** 2026-12-23, Nathan: "Accept all three" (books 12–14). Applied the same day.

### 3. The printed text

**Recommended: approve it, with items 1–2 as decided** (*approved for now*). Then the corrections go into the read lines, the 20
page files and the cuts are gathered into `read/L13.read.tsv`, and `python -m pipeline orig maffei L13` writes `text/orig/L13.xml`.

**Decision:** 2026-12-23, Nathan: "Accept all three" (books 12–14). Applied the same day.

## The sections

| Section | Starts | First words | What |
|---|---|---|---|
| L13.0 | p. 254 | *HISTORIARVM INDICARVM* | The book's title, with *LIB. TERTIVSDECIMVS.* as printed |
| L13.1 | p. 254.7 | *TRANQVILLA tum* | (printed paragraph) Peace in India; Sofar's six years of preparation and his hold on young Mahmud |
| L13.2 | p. 254.22 | *In eam* | Troops, engineers and guns gathered; the message to the Indian kings |
| L13.3 | p. 254.36 | *Cum eiusmodi* | Secrecy: a war with Patan is given out, and both Sofar and Mahmud flatter the Portuguese |
| L13.4 | p. 255.11 | *Porrò, artificium* | What the pretence gained them |
| L13.5 | p. 255.17 | *Disciplinæ bellicæ* | The Portuguese unprepared: fleet, crews and the garrison of Diu |
| L13.6 | p. 255.30 | *Hæc, Sofar,* | Sofar learns all this; the second round of envoys; Mahmud's plan for the siege |
| L13.7 | p. 255.44 | *Rebus ita* | The false gift of Diu to Sofar, and his letter to Mascarenhas |
| L13.8 | p. 256.13 | *Hæc per* | Mascarenhas, new in his post, is not alarmed at first |
| L13.9 | p. 256.23 | *Ast vbi,* | He begins to suspect |
| L13.10 | p. 256.31 | *Annus tum* | The year 1546; Mascarenhas prays and sends for help |
| L13.11 | p. 256.40 | *In eadem* | Non-combatants sent away, stores brought in, the outbuildings pulled down |
| L13.12 | p. 256.49 | *Inter hæc,* | Mascarenhas's answer to Sofar |
| L13.13 | p. 257.9 | *Hisce litteris* | Sofar enters Diu |
| L13.14 | p. 257.19 | *Hunc Sofar* | Sofar's demands to Simão Feio |
| L13.15 | p. 257.31 | *Cum hisce* | The Portuguese council's reply; Sofar tears up the treaty and puts Feio in chains |
| L13.16 | p. 257.49 | *Per hunc* | Mascarenhas's speech: the example of Silveira's siege |
| L13.17 | p. 258.9 | *Inde, prædicatione* | The speech goes on: God and the fleet will help |
| L13.18 | p. 258.22 | *Eiusmodi vocibus* | The posts are given out and the walls made ready |
| L13.19 | p. 258.34 | *Inter hæc,* | Sofar's works: the rampart, the towers and the winding wall |
| L13.20 | p. 258.51 | *Dum hæc* | The tall ship meant to burn the sea castle |
| L13.21 | p. 259.10 | *Noctu profectus* | Lacteus sets out by night to burn it first |
| L13.22 | p. 259.17 | *Confecta iam* | The ship will not catch fire; they tow it away and burn it |
| L13.23 | p. 259.28 | *Id euentum,* | Sofar turns to the land side; his works reach the ditch |
| L13.24 | p. 259.42 | *Interea Castrio* | Fernando de Castro brings the first relief |
| L13.25 | p. 260.3 | *Per eosdem* | Mahmud comes to Diu; a sentry is carried off |
| L13.26 | p. 260.13 | *Inde cum* | The Portuguese rejoice at the king's coming; the taunts |
| L13.27 | p. 260.22 | *Per continuos* | The bombardment; Jacobus Gnaia loses an eye |
| L13.28 | p. 260.33 | *Mortarium etiam* | The mortar and its gunners |
| L13.29 | p. 260.42 | *Cæterum ex* | The breach and the new inner wall; Mahmud goes home and leaves Iusarcan |
| L13.30 | p. 261.3 | *At Sofar,* | The Ramosa: Sofar's new tower, and work by night under fire |
| L13.31 | p. 261.17 | *Sed ea* | The tower is finished; Mascarenhas knocks it down; the siege sheds at the ditch |
| L13.32 | p. 261.31 | *Inter hęc* | The taunts at night |
| L13.33 | p. 261.43 | *Hæc et* | The garrison is not moved; the harm the sheds do |
| L13.34 | p. 261.52 | *His rebus* | The blocked arch; the ditch emptied in secret |
| L13.35 | p. 262.7 | *Quatriduum totum* | The enemy discover it; Sofar is killed |
| L13.36 | p. 262.17 | *Ea vulgata* | Rumecan rallies the army |
| L13.37 | p. 262.32 | *Hisce dictis* | Rumecan in command; a short rest and the war renewed |
| L13.38 | p. 262.43 | *Ad fossam* | The ditch is filled |
| L13.39 | p. 262.52 | *Inter hæc,* | Mascarenhas asks Castro for help; Feio sent to offer terms |
| L13.40 | p. 263.10 | *Postridie sub* | The attack with ladders on St John's bastion |
| L13.41 | p. 263.19 | *Paulo dein* | The vow to conquer on St James's day; the great assault |
| L13.42 | p. 263.35 | *Eo dum* | Some climb in from the sea; the women shut them in the houses |
| L13.43 | p. 263.45 | *Mascarenias trepido* | Mascarenhas clears them out; the assault fails after six hours |
| L13.44 | p. 263.54 | *Lusitani tantis* | Thanks to God, the count of the dead, the praise of the soldiers and the women |
| L13.45 | p. 264.17 | *Secundum eam* | Fighting with fire |
| L13.46 | p. 264.31 | *Ex eo* | The mines |
| L13.47 | p. 264.39 | *Longe perniciosissimus* | The mine under St John's bastion; the warning is scorned |
| L13.48 | p. 264.52 | *Graue piaculum* | The bastion blown up; Fernando de Castro is killed |
| L13.49 | p. 265.13 | *Cæterum vixdum* | Four men and a priest hold the breach |
| L13.50 | p. 265.24 | *Eius diei* | Other bastions fall; walls behind walls |
| L13.51 | p. 265.34 | *Inde angustior* | Hunger and sickness in the fort |
| L13.52 | p. 265.43 | *In hoc* | Álvaro de Castro brings the second relief |
| L13.53 | p. 265.52 | *Ex hoc* | The soldiers clamour for a sortie |
| L13.54 | p. 266.15 | *Postremo ad* | They threaten Mascarenhas, who reasons with them in vain |
| L13.55 | p. 266.26 | *Mascarenias, vt* | Mascarenhas's speech |
| L13.56 | p. 266.36 | *Cum hæc* | The sortie; those behind hang back |
| L13.57 | p. 266.49 | *Inter hæc* | The rout, and the shame after it |
| L13.58 | p. 267.10 | *At Mamudiani,* | A second bridge; fire, mines and countermines |
| L13.59 | p. 267.24 | *Iisdem fere* | The news at Goa; João de Castro rides out in purple and prepares the fleet |
| L13.60 | p. 267.36 | *Cum ea* | Alvarus Acunia takes Arab ships; the captives' heads |
| L13.61 | p. 267.44 | *At Prætor,* | Castro gathers his forces and comes to Diu |
| L13.62 | p. 268.4 | *Prætor, omnium* | The council; he resolves to fight at once |
| L13.63 | p. 268.15 | *Turris erat* | Consalvus's feint with the fleet |
| L13.64 | p. 268.29 | *Rumecan, haud* | Rumecan's dispositions |
| L13.65 | p. 268.40 | *Rebus ita* | The enemy's confidence; Mass and absolution on St Martin's day |
| L13.66 | p. 268.49 | *Eosdem, Prætor,* | Castro's words to the troops |
| L13.67 | p. 269.6 | *Cum hæc* | The feint succeeds |
| L13.68 | p. 269.13 | *Eo terrore* | The army marches out and storms the rampart |
| L13.69 | p. 269.27 | *Ad eius* | The fight; wounds; Barbutus plants the standard |
| L13.70 | p. 269.39 | *Exinde ingens* | The enemy break; the fight in the city |
| L13.71 | p. 269.48 | *Castris et* | The sack of Diu |
| L13.72 | p. 270.4 | *Simon Pheus* | Feio and the captives put to death; the losses and the guns |
| L13.73 | p. 270.16 | *Clara admodum* | The fame of the victory; the miracles |
| L13.74 | p. 270.25 | *Prætor, ab* | The fort rebuilt; Castro goes back to Goa |
| L13.75 | p. 270.35 | *Per eosdem* | Idalcan driven from Ponda; Castro sails against Mahmud again |
| L13.76 | p. 270.47 | *Cum hisce* | Castro meets Mahmud before Broach |
| L13.77 | p. 271.3 | *Tam subiti* | Mahmud draws back |
| L13.78 | p. 271.12 | *Patanem inde* | The coast laid waste; Dabul burnt |
| L13.79 | p. 271.22 | *Idalcan, absente* | Idalcan's men in Salsette; Castro crosses |
| L13.80 | p. 271.33 | *Postridie, diuisis* | Fifty gunners go ahead and are cut off; Castro rides to them |
| L13.81 | p. 271.45 | *Eo primum* | St James and St Thomas; Casalius with the crucifix |
| L13.82 | p. 271.53 | *Aluarus Castrius* | Single combats |
| L13.83 | p. 272.9 | *Dum hæc* | The victory and the losses |
| L13.84 | p. 272.19 | *Hæc omnia* | Goa's triumph, the king's rewards, Castro's death |
| L13.85 | p. 272.30 | *Huius ingenium* | Castro's youth, his studies and the Tunis campaign |
| L13.86 | p. 272.42 | *Ab Olisipone* | His sea-books and letters |
| L13.87 | p. 272.50 | *Et, quod* | His piety |
| L13.88 | p. 273.5 | *Castrio vita* | Garcia de Sá governor; the first Dominicans at Goa |

## Settled without you

No change to the read lines in any of these. "Both copies" means Rome and Granada.

- **Three misprints both copies have:** *crebo* 260.12 (Venice has it too), *aqud* 261.52, *Præroris* 266.26. All three letters are clear in Granada.
- **Damaged words that Granada settles** (a few letters are thin there too, but every word is sure): *amicorum* 256.9, *caputque* 256.12, *pręfectura* 256.14, *insidias* 256.18, *dignitate* 257.4, *huic* 258.26, *cursu* 259.47, *Mamudius* 260.3,
  *egestu* 262.4, *aceruus* 262.10, *vineisque* 262.18, the line break *lau- / dibus* 263.30–31, *primo* 266.46, *Cingebant* 269.21.
- ***putrefacta continuo* 267.17, no comma:** the pale mark after the word in Rome is ink from the back. Laid over in mirror image, the *e* of *ex* (268.17) falls on it, in both copies.
- **The page number 273** (image 282) is a clear 273 in Granada.
- ***Percepturus* 257.6:** a capital P in both copies, in mid-sentence at the start of a line. Kept (Cologne has a small *p*).
- ***Vasæo Fernando* 269.32:** clear in both copies, and Maffei's usual form in the approved books (*Vasæus*, *Vasæo* in books 1, 4, 5, 7, 8, 10).
- **Commas with specks above them:** *suum, fortunas* 256.12, *saxa,* 261.30, *cresceret,* 262.9 and *erat,* 255.23 are commas; the mark above each is pale or loose. *plagis* 272.16 has no comma.
- ***sæpius, pro* 255.32:** in Granada only a dot is left; Rome has a comma. Kept.
- ***damno:* 260.36, *accendit:* 270.30, *euasit:* 272.17:** their lower dots look tailed in Granada; Rome has plain colons. Kept.
- **Codes:** no word is marked as foreign. Maffei gives none here as a word of another language. *Ramosa* 261.6 is a Latin nickname; *Rumecan* and *Idalcan* are names, as in the earlier books.
- **The „ marks:** 266.27–36, ten lines, checked in Granada. They cover Mascarenhas's speech, which starts within 266.27 (*Aequum fuerat*) and ends within 266.36 (*præstetis.*). His question at 266.47 (*Hæccine pugna est quam poscebatis?*) has none.
- **Page ends:** no catchword was read as text; every page runs on to the next.
- **Abbreviations written out:** *&*, *-q.*, the tilde for *m* or *n*.
- **Left out:** running heads, catchwords, signatures, ornaments.

## Likely misprints kept in the printed text (for phase 2)

- *crebo* 260.12 for *crebro*, *aqud* 261.52 for *apud*, *Præroris* 266.26 for *Prætoris*, *Percepturus* 257.6 with its capital
- æ or ę for œ: *cæpit* 256.25, 266.43, *cępta* 256.27–28, 272.12, *cæptus* 258.48, *cæptæ* 259.32, *cęptus* 263.50, *cæpta* 269.40
- *cœlum* 272.52–53 beside *cælo* 259.47, 265.19, 270.19
- *vocant, de more consultæ* 273.6, with no comma after *successiones*
- *copias, (ferme* 269.17: a comma before a bracket
- *sacrosanctæ, formidinem* 268.47–48 and *arcis, apparuisse* 270.21: a comma where the sense wants none
- Semicolons that cut a sentence in two, as in books 10 and 11. Examples: 268.40 *aduocarint;*, 269.12 *sonus;*, 269.33 *immisisset;*, 270.49 *armatum;*, 271.26 *attigit;*, 272.52 *frequentia;*

## Wording: nothing like *Præturam* in this book

The script found no change of wording of substance. These differ in the OCR of one printing. **No decision needed now**; Florence gives good sense in all of them.

- p. 257.42 *atque India*: printed twice in Antwerp
- p. 258.52 *marinum adoriri*: *maritimum* in Antwerp
- p. 261.21 *loca noui*: *loco* in Venice
- p. 261.36 *repositam*: *propositam* in Cologne
- p. 267.42 *consulto proiecta*: *consultò altò proiecta* in Antwerp
- p. 268.44 *condictum*: *conditum* in Venice (may be the OCR)
- p. 268.49 *Eosdem*: *Eodem* in Cologne
- p. 272.21 *fuse*: *ipse* in Venice (may be the OCR)
- p. 272.28 *honore ac beneficentia*: *de* in Antwerp (may be the OCR)

## Unverified

- The least certain readings are the colons 254.24 and 267.9 and the accent 256.18 (item 1). A third copy of Florence would settle them.
- **P. 267 is poor in Granada:** the other side shows through the whole page. Its words agree with the read lines as far as they can be seen; its smaller stops rest on Rome.
- The reading in Granada was one pass by eye. A small slip in a stop is the likeliest thing to have been missed. The phase 2 proofread should use both copies.
- Not every place the readers marked `unclear` was enlarged in both copies. Accents, hooked e and *ii* / *ij* were checked only in the pass by eye, without the enlarged sheets made for book 11.
- Cologne's scan lacks its pp. 254–255 (`read/reading-L13.md`), so from 257.6 to 259.4 only Venice and Antwerp were compared.
- The other printings are cited from OCR, not from their page images. That OCR loses tildes and often misreads single letters.
- The modern names in the section list (Mascarenhas, Simão Feio, João, Fernando and Álvaro de Castro, Garcia de Sá, Broach, Dabul and the rest) are from general knowledge, for orientation only. Names I could not place are left in Maffei's form.
