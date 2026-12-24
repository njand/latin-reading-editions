# Book 14: the printed text, for approval (gate 1)

*Prepared 2026-12-23. All 3 items accepted and applied the same day: `text/orig/L14.xml` is the approved text. As prepared: The draft, `data/review/L14-orig.xml`, is built from the read lines as they stand, with the section cuts of item 2,
and passes the TEI check. It does not have the corrections of item 1. A trial build with them also passes.*

**Three decisions.** Item 1 is three corrections to the read lines, item 2 the sections, item 3 the text itself. "Accept as recommended" covers all three.

**What was read.** Florence 1588, pp. 274–293 (archive.org images 283–302, the "Rome copy"): 20 pages, 963 printed
lines, 59 margin letters, one printed paragraph, 70 lines with „ in the margin, no marginal notes, no word marked as foreign.
The readers recorded 578 doubts, most of them routine. For this summary I read the whole book for sense and compared its
words and its stops by script with the OCR of Cologne 1589, Venice 1589 and Antwerp 1605. I then looked at about 120 places on enlarged crops of the
**Granada copy**: the doubts about letters and words, most of the doubtful stops, and the stops where two or more of the other printings differ. About twenty of them I also looked at in the Rome copy.
**I did not go through the Granada pages line by line, as was done for book 11** (see Unverified).

Places are given as printed page and row of the read file. All Apply lines are for `works/maffei/data/witnesses/read/L14/`; each was checked to match exactly once, in the line named. On acceptance the matching notes in the `.doubts.tsv`
files should be updated too.

## For your decision

### 1. Three corrections to the read lines

**Recommended: accept all three.**

| Place | Read line | Granada copy | Rome copy | Other printings (OCR) |
|---|---|---|---|---|
| p. 278.24 | *perhonorifice* | *per honorifice*: a full word space | the same | *perhonorifice* in all three |
| p. 284.27 | *curationem* | *curatiouem*: open at the top, joined at the foot | the same | *curationem* in all three |
| p. 293.34 | *deincęps* | *deinceps*: a clean *e*, no hook | a dark hook joined to the *e* | *deinceps* in all three |

- ***per honorifice* 278.24:** the same word is set close at 287.26 (*perhonorifice*), and there the *r* and *h* nearly touch. The printed text follows the page, as with *vt pote* in book 7; the reading text will have one word.
- ***curatiouem* 284.27:** a turned *n*. Beside the *u* of *cu-* in the same word it has the same shape, and the *n* of *animorum* in the line above is open at the foot. It is a misprint, kept as *iusidiis* was in book 9; the reading text will have *curationem*.
- ***deinceps* 293.34, the least certain:** in Rome the mark leans left and is joined to the letter. The real hooked *e*'s on these pages (*prę-* 293.6, *cęlestes* 291.40) have a small hook standing below the letter, in both copies. I take the mark in Rome for stray ink.

**Apply:**
- `n0287.tsv` line 24: `perhonorifice` → `per honorifice`
- `n0293.tsv` line 27: `curationem` → `curatiouem`
- `n0302.tsv` line 34: `deincęps` → `deinceps`

**Decision:** 2026-12-23, Nathan: "Accept all three" (books 12–14). Applied the same day.

### 2. The 78 sections

Florence prints book 14 as one paragraph, so every cut after the first is ours. There was no list of cuts for this book; the one
below is my proposal. The sections run from 69 to 199 words, 129 on average. Every one begins with a capital after a full stop. **Recommended: accept the
78 as listed below.** Once approved, the numbers are fixed. The doubtful ones:

- **275.28 *Cum hæc*, keep** (73 words): the friends' plea and the first words of the answer. The speech begins inside it, at 275.32 *Ast ego (inquit ille)*, after a semicolon, so no cut can stand there.
- **275.34, 275.48, 276.12, 276.30, 276.39:** cuts inside Xavier's speech, one for each step of the argument. The speech runs from 275.32 to 276.52 *prosequimini*, too long for one section.
- **276.52 *Hisce dictis*:** the „ stands beside this line too, because the speech ends in it. The section after the speech begins there.
- **278.45 *Meacum inde*, keep** (70 words) and **278.51 *Ignari viarum*:** together they would have 217 words.
- **279.35 *Hisce rebus*, keep whole** (199 words): there is no capital after a stop inside it.
- **284.46 *Accessere ad*, keep whole** (196 words): the miracle of the rich Portuguese. It could be cut at 285.7 *Hisce dictis*, but that parts the dream.
- **287.12 *Hæc epistola*, keep** (69 words): John's death, between his letter and the taking of Catifa.
- **289.33 *Porro*:** cut here, not at 289.34 *Inter cæteros*, so that the remark about the public debate goes with those who heard it.
- **Twelve more have 72 to 92 words** (276.30, 280.4, 280.50, 284.38, 285.12, 287.39, 288.35, 289.46, 290.4, 292.30, 292.39, 292.49): each is a step of its own in the story.

**Apply:** `L14-sections.tsv` holds the list (page, row, first words, what); the draft has all 78 cuts. Some rows give only
part of the opening word, because the line ends there (278.15 *Xaue-*, 280.11 *Ger-*, 283.41 *Cresce-*, 289.33 *Por-*, 277.41 *Ac Bon=*).
The first line of the book already has its paragraph mark (`par`), so nothing is to be added there.

**Decision:** 2026-12-23, Nathan: "Accept all three" (books 12–14). Applied the same day.

### 3. The printed text

**Recommended: approve it, with items 1–2 as decided** (*approved for now*). Then the corrections go into the read lines, the 20
page files and the cuts are gathered into `read/L14.read.tsv`, and `python -m pipeline orig maffei L14` writes `text/orig/L14.xml`.

**Decision:** 2026-12-23, Nathan: "Accept all three" (books 12–14). Applied the same day.

## The sections

| Section | Starts | First words | What |
|---|---|---|---|
| L14.0 | p. 274 | *HISTORIARVM INDICARVM* | The book's title |
| L14.1 | p. 274.7 | *SVB idem* | (printed paragraph) Anger of Kagoshima finds Xavier at Malacca |
| L14.2 | p. 274.26 | *Interea, quod* | Xavier sends men ahead and visits Cochin and the Fishery Coast; his miracles |
| L14.3 | p. 275.4 | *Angerum vna* | Anger baptized as Paul; posts assigned; Xavier prepares for Japan |
| L14.4 | p. 275.14 | *Sane quam* | The dangers of the voyage |
| L14.5 | p. 275.28 | *Cum hæc* | His friends object; Xavier begins his answer |
| L14.6 | p. 275.34 | *Anne vos* | Xavier's speech: all things obey God |
| L14.7 | p. 275.48 | *At enim* | The speech: the sufferings of missionaries |
| L14.8 | p. 276.12 | *Ita ne* | The speech: soldiers and merchants dare as much for less |
| L14.9 | p. 276.30 | *Nam quod* | The speech: Goa is provided for |
| L14.10 | p. 276.39 | *Vltimis, vltimis,* | The speech: the farthest nations must hear the Gospel |
| L14.11 | p. 276.52 | *Hisce dictis* | The voyage in a pirate's junk to Kagoshima, 1549 |
| L14.12 | p. 277.12 | *Xauerius à* | Learning the language; the first preaching is mocked |
| L14.13 | p. 277.27 | *Xauerius interea* | Their way of life moves the city; the king gives leave to preach |
| L14.14 | p. 277.41 | *Ac Bonzii* | The bonzes are friendly at first; the first converts; Xavier's plan to reach Miyako |
| L14.15 | p. 278.3 | *Inter hæc,* | The king and the bonzes turn against Xavier |
| L14.16 | p. 278.15 | *Xauerius, æquitate* | Xavier leaves Kagoshima for Hirado, then Yamaguchi |
| L14.17 | p. 278.33 | *Ad eum* | Before the king of Yamaguchi; mocked in the streets |
| L14.18 | p. 278.45 | *Meacum inde* | The winter journey to Miyako |
| L14.19 | p. 278.51 | *Ignari viarum,* | On foot behind the horsemen; hardships of the road |
| L14.20 | p. 279.15 | *Ad ipsum* | No access to the emperor; Xavier changes his dress and fetches gifts |
| L14.21 | p. 279.35 | *Hisce rebus* | Yamaguchi again: the gifts, the king's edict, the crowds |
| L14.22 | p. 280.4 | *Huic tantæ* | Preaching long without fruit |
| L14.23 | p. 280.11 | *Germinis eius* | Fernández is spat upon; the first convert |
| L14.24 | p. 280.25 | *Hunc alii* | Five hundred converts; Xavier thinks of China |
| L14.25 | p. 280.40 | *Hæc eo* | Gaspar Barzaeus: his origins and his voyage out |
| L14.26 | p. 280.50 | *Ac primum* | Gaspar's work on board ship |
| L14.27 | p. 281.7 | *Neque sane* | Gaspar nurses the sick, cooks, and wins respect |
| L14.28 | p. 281.21 | *Primus ferme* | Captain Mendoza and others changed; the ship reaches Mozambique |
| L14.29 | p. 281.32 | *Ibi optatissima* | The hospital at Mozambique; the Dominicans |
| L14.30 | p. 281.43 | *Goam deinde* | Gaspar at Goa; the baptism of a Brahman |
| L14.31 | p. 282.7 | *A Xauerio* | To Ormuz by way of Muscat; he lodges in the hospital |
| L14.32 | p. 282.18 | *Hic, è* | The vices of Ormuz |
| L14.33 | p. 282.38 | *Et auxerat* | Earthquakes; the catechism reforms the city |
| L14.34 | p. 282.51 | *Erant præterea* | Forbidden trade with the Turks; usury |
| L14.35 | p. 283.11 | *Id, graui* | Restitution of unjust gains |
| L14.36 | p. 283.29 | *Ingens præterea,* | Luxury, feuds and assassins |
| L14.37 | p. 283.41 | *Crescebat interim* | Gaspar's week shared among four religions |
| L14.38 | p. 284.7 | *Auxit eam* | The loss of Monaianum; plague in the Portuguese camp |
| L14.39 | p. 284.25 | *Nec mora;* | Gaspar among the sick; a madman attacks him |
| L14.40 | p. 284.38 | *Inter hæc,* | The procession; Monaianum recovered |
| L14.41 | p. 284.46 | *Accessere ad* | The rich usurer's dream |
| L14.42 | p. 285.12 | *Admiranda somnii* | The usurer's repentance |
| L14.43 | p. 285.21 | *Alium quendam,* | The man beset by monstrous beasts |
| L14.44 | p. 285.33 | *Alius, cum* | The man who shunned Gaspar; others converted by fear |
| L14.45 | p. 285.46 | *Primarii viri* | A nobleman's son healed |
| L14.46 | p. 286.5 | *Idem pro* | Other cures |
| L14.47 | p. 286.15 | *Centurio nobilis* | The proud centurion humbled |
| L14.48 | p. 286.32 | *Alium item* | The man who scorned Gaspar and called for him next day |
| L14.49 | p. 286.47 | *Hæc et* | Schismatics reconciled; John of Cologne, gunpowder-maker, writes to Gaspar |
| L14.50 | p. 287.12 | *Hæc epistola,* | John's martyrdom |
| L14.51 | p. 287.18 | *Haud ita* | Catifa taken; John's head brought to Ormuz |
| L14.52 | p. 287.28 | *Cum Saracenis* | Gaspar's standing among the Muslims |
| L14.53 | p. 287.39 | *Ergo ab* | Gaspar taken into the mosque by night |
| L14.54 | p. 287.46 | *Eadem fama* | The king of Ormuz wishes to become a Christian |
| L14.55 | p. 288.7 | *Hasce comminationes,* | The king gives way to his mother's pleas |
| L14.56 | p. 288.24 | *Ad ea* | Processions on both sides |
| L14.57 | p. 288.35 | *Tum Gaspar,* | Gaspar sets up crosses in the mosque |
| L14.58 | p. 288.44 | *Super hæc,* | The nobles bribe the prefect, who falls ill; the king gives up his purpose |
| L14.59 | p. 289.10 | *De populo* | The Muslim scholars are drawn into a debate |
| L14.60 | p. 289.23 | *Is in* | The Persian philosopher proposes a trial by fasting |
| L14.61 | p. 289.33 | *Porro, hæc* | The philosopher's wife and daughter ask for baptism |
| L14.62 | p. 289.46 | *Tum philosophus* | The terms of a second debate |
| L14.63 | p. 290.4 | *Eam conditionem* | The judges and witnesses |
| L14.64 | p. 290.12 | *De natura* | The debate: the Trinity and Christ |
| L14.65 | p. 290.25 | *Iam, quæ* | The Persian yields, draws back and flees |
| L14.66 | p. 290.44 | *Insignis ad* | The wife and daughter baptized; the effect on the people |
| L14.67 | p. 291.7 | *Per idem* | A people of Arabia asks for Gaspar |
| L14.68 | p. 291.17 | *Optatum quippe* | Gaspar is bound by Xavier's order to stay |
| L14.69 | p. 291.32 | *Inter alias* | The yogis of Ormuz and their leader |
| L14.70 | p. 291.45 | *Hunc præcipuo* | Gaspar wins the leader; the voice in the night |
| L14.71 | p. 292.6 | *His ille* | The yogi baptized Paul; his cave becomes a church |
| L14.72 | p. 292.18 | *Idem Iudæos* | Gaspar among the Jews |
| L14.73 | p. 292.30 | *Hisce aliisque* | Antonio Criminali and his district |
| L14.74 | p. 292.39 | *In eodem* | The Brahmans stir up the Badagas |
| L14.75 | p. 292.49 | *Haudquaquam anceps* | The unprotected village; the alarm |
| L14.76 | p. 293.6 | *Aduentu hostium* | Criminali puts the women and children on the ships |
| L14.77 | p. 293.19 | *Inter hæc,* | The attack; Criminali killed at prayer |
| L14.78 | p. 293.30 | *Abscissum caput,* | His burial and character |

## Settled without you

No change to the read lines in any of these. "Both copies" means Rome and Granada.

- **Words clear in Granada where the readers were in doubt:** *Cangoxima* 274.10 (a C with a speck in it), *perfusis* 275.38, *ministrarint* 276.5, *damno* 276.16, *cœlum* 277.12, *insanæ* 278.43, *Europęæ* 279.34, *rudem* 279.53 (*dẽ*), *Lucæ Salæ* 282.3,
  *munijt* 282.19 (ij), *insontem* 284.35, *nonnulla* 284.47, *mansisset* 285.36, *accito festine Gaspari* 285.53, *animam* 286.6, *vehebantur* 287.19, *obsitus* 291.42 (*ſi*; Antwerp's OCR has *oblitus*).
- **Letters worn in both copies, read from the sense and the other printings:** *grauissimorum* 274.36, *antea* 288.14, *tamen* 288.54, *horrebant* 291.4.
- ***amicitia,* 274.12:** print from the other side of the leaf covers the stop in Granada too. The other printings support the comma.
- ***affuit.* 275.3:** the stop is lost in a blot in Granada and clear in Rome.
- ***Ita ne vero?* 276.13:** a query, small but clear in Granada. ***Ita ne?* 286.42** too.
- ***contulit.* 280.45, *prostrauerat.* 286.33:** plain full stops in Granada.
- ***suffundi:* 289.31:** two dark spots one above the other in both copies. No *t*: the upper spot is as heavy as the lower and there is no stem between them. All three other printings have *suffundi:* with a colon.
- ***exciuit:* 289.44:** two marks among print from the other side, in both copies. Kept as a colon, not certain.
- ***respondebant;* 274.23:** the three other printings have a colon. The lower mark has a tail in Rome and a small point at its left in Granada, so the semicolon stays.
- ***foret,* 287.53, *alijsque,* 278.26, *aggressus,* 291.45:** small marks that could be taken for stops; a trace of a tail shows. Kept as commas, as the sense wants.
- ***Christianos,* 276.50:** a speck above the comma in Granada; a plain comma in Rome.
- ***è proscisso* 280.11:** the accent is only a dot in both copies. Kept.
- **Stops against the sense or against two other printings, clear in Granada:** the semicolons 274.33 *est;*, 275.27 *typhon;*, 275.32 *peteret;*, 276.23 *demerendi;*, 278.10 *dogmata;*, 278.14 *destitere;*, 278.28 *viuendo;*, 278.38 *dein;*, 282.32 *diuinatio;*, 282.34 *connubia;*, 283.15 *augere;*,
  284.30 *expromenti;*, 285.33 *iaceret;*, 288.29 *pueri;*, 289.17 *pugnam;*, 290.26 *constituunt;*, 291.19 *immittere;*, 292.26 *magistros;*, 293.16 *implorantes;*, 293.26 *consulere;*; the full stops 277.21 *facti.*, 284.53 *instaurat.*, 285.11 *copiam.*, 287.36 *rumor.*, 291.29 *nouæ.*; the colon 285.17 *edisserit:*; the commas 278.49 *pertulerint,* and 280.3 *alii,*.
- **Non-Latin words, none marked** (decided 4): *auelam* 278.50, *pagodi* 291.40, *Bonzii*, *Cacizii*, *Rabinos* and *Coranum* have Latin endings; *Iogues* 291.33, 292.14 is unmarked, as in book 1.
- **The „ marks:** 275.32–53 and 276.3–52, 70 lines, one speech by Xavier. I checked the first and the last in Granada: they begin at 275.32 and end at 276.52.
- **Page ends and margin letters:** no catchword was read as text; every page runs on to the next. D–F stand on the left-hand pages, A–C on the right-hand ones, 59 in all; the readers saw no C on p. 275.
- **Abbreviations written out:** *&*, *-q.*, the tilde for *m* or *n*.
- **Left out:** running heads, catchwords, signatures, ornaments.

## Likely misprints kept in the printed text (for phase 2)

- ***curatiouem* 284.27** for *curationem* and ***per honorifice* 278.24** for *perhonorifice* (item 1)
- *agressus* 282.21 for *aggressus*: one *g* in both copies
- æ or ę for œ: *cępit* 277.19–20, *cæpta* 277.32, *cæpit* 278.7, 280.18, 281.15, *cæptisque* 280.8–9, *cæptam* 280.15, *cæpisset* 289.4, *cæptum* 289.5; and *cælestium* 282.38, *cælestem* 284.41, *cęlestes* 291.40, beside *cœlesti* 285.5
- u for v at the start of a word: *uenere* 277.3, *utrumque* 278.39, *uicos* 278.40, *uacuas* 279.43
- *expromenti; aures: illi animam agenti, voces* 284.30: a semicolon and a colon where the sense wants commas
- *pertulerint, pedites* 278.49: a comma where the sense wants a full stop; *appellat) eo* 278.51: no stop after the bracket
- *alii, denique* 280.3: a comma against the sense
- *rumor. vt eum* 287.36, *nouæ. necessario* 291.29: a full stop where the sense wants a comma or nothing
- *accito festine Gaspari … ostendit* 285.53: dative by attraction to *ostendit*, or a slip for *Gaspare*. All the printings' OCR has *Gaspari*
- One place, two spellings: *Monajanum* 284.8, *Monaianum* 284.42
- *eleemosinis* 281.25 and *eleemosynæ* 283.23
- Semicolons that cut a sentence in two, all through the book, as in books 10 and 11

## Wording: nothing like *Præturam* in this book

Apart from *aggressus* 282.21 (Cologne and Antwerp, where Florence misprints *agressus*), the script found no place where two of the other printings agree on a different word. These differ in the OCR of one printing. **No decision needed now**; Florence gives good sense in all of them.

- p. 278.11 *fictis*: *factis* in Antwerp (may be the OCR)
- p. 281.21 *illo*: *illico* in Antwerp
- p. 283.47 *quæque*: *quoque* in Antwerp
- p. 288.13 *Aliquot*: *Aliquod* in Antwerp
- p. 289.24 *quales*: *qualis* in Venice
- p. 289.41 *à Gaspare*: *ab* in Antwerp
- p. 291.42 *obsitus*: *oblitus* in Antwerp (may be the OCR, which confuses ſ and l)

## Unverified

- **The Granada copy was looked at only in the places named above**, not line by line. A small slip in a stop is the likeliest thing to have been missed; the full stops before small letters, which the readers call clear, were mostly not looked at again. The phase 2 proofread should use both copies.
- The least certain readings are *deinceps* 293.34 (item 1), the colon at 289.44 and the semicolon at 274.23. A third copy of Florence would settle them.
- The other printings are cited from OCR, not from their page images. That OCR prints ſ as f and loses tildes, so it is no evidence for either. Accents, hooked e and *ii* / *ij* were not compared with them.
- *ii* and *ij* were checked in Granada only at 278.26, 280.38, 282.19 and 283.15.
- The modern names in the section list (Kagoshima, Hirado, Yamaguchi, Miyako, Muscat, Barzaeus, Criminali and the rest) are from general knowledge, for orientation only.
