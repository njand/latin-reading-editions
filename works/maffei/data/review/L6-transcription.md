# Book 6: the printed text, for approval (gate 1)

*Prepared 2026-12-22. All four items accepted and applied the same day: `text/orig/L6.xml` is the approved text. As prepared: the draft, `data/review/L6-orig.xml`, is built from the read lines as they stand, with the section cuts of
item 3, and passes the TEI check; it does not have the corrections of items 1 and 2. A trial build with them also passes.*

**Four decisions.** Item 1 is two small corrections to the read lines, item 2 the marking of one Chinese word, item 3 the
sections, item 4 the text itself. "Accept as recommended" covers all four.

**What was read.** Florence 1588, pp. 109–122 (archive.org images 119–132, the "Rome copy"): no page missing, 671 printed
lines, 42 margin letters in order, one printed paragraph, no marginal notes, no quotation marks („) in the margin, and seven places marked as
foreign (item 2). The readers recorded 471 doubts, most of them routine. For this summary I read the whole book for sense, compared its
words and its stops by script with the OCR of Cologne 1589, Venice 1589 and Antwerp 1605, and went through all 14 pages by eye in the
**Granada copy** of the same edition. I then looked at enlarged crops of the 167 full stops before a small letter or *&*, the 152 words
read with an accent or a hooked e, the 142 words with *ii* or *ij*, and about 40 other doubtful places. There is much less to correct than in book 5.

Places are given as page and row of the read file. All Apply lines are for `works/maffei/data/witnesses/read/L6/`; each was
checked to match exactly once, in the line named. On acceptance the matching notes in the `.doubts.tsv` files should be
updated too.

## For your decision

### 1. Two misread letters

**Recommended: accept both.**

| Place | Read line | Granada copy | Rome copy |
|---|---|---|---|
| p. 116.53 | *de consilij senten-* | *conſilii*: the last letter stops at the line, where the j of *regij* (116.14) goes below it | blurred; could be either |
| p. 118.4 | *vel e stipato-* | *è*, a clear grave, as in *è toto* three lines on | no accent to be seen; the print is faint there |

The other printings are no help: the first has *ij* in the OCR of all three, but they often print *ij* where Florence has *ii*, and I did not compare
accents. The first is the less certain. The alternative is to keep *consilij*; the reading text is the same either way.

**Apply:**
- `n0126.tsv` line 53: `consilij` → `consilii`
- `n0128.tsv` line 4: `vel e stipato-` → `vel è stipato-`

**Decision:** 2026-12-22, Nathan: "Accept book 6". Applied the same day.

### 2. p. 109.35 *Chia*: mark it as Chinese

The bare native words are *Chia* (tea, 109.35), *Li* (113.47, 113.48), *Pù* (113.48, 113.49), *ychan* (113.50) and *Tutan* (116.9). The reader
coded *Chia* as `und` (language not known) and the rest as `zh` (Chinese). Decided 4 gives a language code only when Maffei names the language or
it is certain. He calls *Li* the Chinese's own name (*patrio nomine*). He does not name the language of the others, but all are said of China. *Chia* is what the
Chinese call their drink; *vt apud Iaponios* only compares the custom. **Recommended: `zh` for all five words.** The
alternative is `und` for every word but *Li*. The code is not seen in print; it only marks the language.

These are inflected as Latin and stay unmarked: *Aitan* (*Aitani*, *Aitanis*), *Mandarinum*, *iuncos*, *Lanteas*, *Bancones*, *Loytias*, *Hoxiones*,
*Ponchasius*, *Anchasius*, *Luitisius*, *porcellana*, *martas*, *sabellinas*.

**Apply:**
- `n0119.tsv` line 35: `{und:Chia}` → `{zh:Chia}`

**Decision:** 2026-12-22, Nathan: "Accept book 6". Applied the same day.

### 3. The 48 sections

Florence prints book 6 as one paragraph, so every cut after the first is ours. There was no list of cuts for this book; the one
below is my proposal. The sections run from 96 to 232 words, 149 on average. Most of the book describes China topic by topic, and the
cuts follow the topics. All begin with a capital after a full stop. **Recommended: accept the 48 as listed below.** Once approved, the
numbers are fixed. The doubtful ones:

- **121.52, keep whole** (232 words). A cut at *Fernandus Andradius* (122.7), where the story resumes, would leave the return to it as a section of 74 words.
- **111.43, keep whole** (231 words). A cut at *Caput operiunt* (112.5) would leave hats, boots and furs with 89 words.
- **113.6, keep whole** (174 words), though it joins greetings to crafts. The greetings alone have 57 words, and with the banquets before them 249.
- **112.27 and 121.14, keep the cuts** (99 and 96 words): the new year's feast and the king's pride each stand alone.

**Apply:** `L6-sections.tsv` holds the list (page, row, first words, what); the draft has all 48 cuts. Three rows give only
part of the opening, because a word is divided at the end of the line (117.7 *Cæte-*, 117.31 *Rem mi-*, 120.18 *Mortuorum ex-*).

**Decision:** 2026-12-22, Nathan: "Accept book 6". Applied the same day.

### 4. The printed text

**Recommended: approve it, with items 1–3 as decided** (*approved for now*). Then the corrections go into the read lines, the 14
page files and the cuts are gathered into `read/L6.read.tsv`, and `python -m pipeline orig maffei L6` writes `text/orig/L6.xml`.

**Decision:** 2026-12-22, Nathan: "Accept book 6". Applied the same day.

## The sections

| Section | Starts | First words | What |
|---|---|---|---|
| L6.0 | p. 109 | *HISTORIARVM INDICARVM* | The book's title |
| L6.1 | p. 109.7 | *SINARVM regio,* | (printed paragraph) China: its bounds, its old empire, its fifteen provinces |
| L6.2 | p. 109.20 | *Tellus, quòd* | The mild climate and good soil; all tilled, no one idle; tea; orchards |
| L6.3 | p. 110.6 | *Ad hæc,* | Flowers, rivers and game; metals, porcelain, silk and musk; China buys little but takes silver |
| L6.4 | p. 110.27 | *Iam de* | Cities, towns and villages without number; country houses |
| L6.5 | p. 110.38 | *Sed ipsarum* | The city walls |
| L6.6 | p. 110.51 | *Vrbis vero* | Streets, arches and the houses of the governors |
| L6.7 | p. 111.13 | *Priuatorum ædes,* | Private houses |
| L6.8 | p. 111.24 | *Porro vrbes,* | Canals, bridges and roads; temples, suburbs and inns |
| L6.9 | p. 111.43 | *Sunt autem* | The people: looks, hair and dress; keeping out wind and heat |
| L6.10 | p. 112.14 | *Mulieres, circa* | The women; marriage |
| L6.11 | p. 112.27 | *Annum è* | The year; the feast of the new year |
| L6.12 | p. 112.39 | *Conuiuiorum autem* | Banquets |
| L6.13 | p. 113.6 | *Salutandi ritus,* | Greetings; crafts; guns and printing long known |
| L6.14 | p. 113.25 | *Ad scribendum* | Paper, writing and the Mandarin tongue |
| L6.15 | p. 113.38 | *Qui per* | No beggars; care of the sick and disabled; measures of distance; carriages, some under sail |
| L6.16 | p. 114.3 | *Pretia rerum* | Silver by weight for money; nothing wasted; usurers, shopkeepers and birds |
| L6.17 | p. 114.21 | *Iam, naualium* | Ships of every kind |
| L6.18 | p. 114.39 | *Carinas oblinunt* | Caulking and pumps; life on the river boats; ducks |
| L6.19 | p. 115.4 | *Verno tempore* | The spring fishing; fish carried inland alive; fishing with cormorants |
| L6.20 | p. 115.19 | *Rei litterariæ* | Learning; the schools |
| L6.21 | p. 115.30 | *Ad hæc,* | The examination |
| L6.22 | p. 115.46 | *Post hæc,* | The new masters made Loytiæ; the magistrates; Tutan, the governor of a province |
| L6.23 | p. 116.13 | *Proximus huic* | Ponchasius, Anchasius, Aitan and Luitisius |
| L6.24 | p. 116.23 | *Sunt qui* | The ten councillors |
| L6.25 | p. 116.34 | *Euntibus in* | How a new governor travels and is received |
| L6.26 | p. 116.48 | *Iura autem,* | Justice given in public |
| L6.27 | p. 117.7 | *Cæterum interea,* | The prison; order in court |
| L6.28 | p. 117.21 | *Porro præfectis,* | The governor's procession |
| L6.29 | p. 117.31 | *Rem militarem,* | Soldiers, garrisons and the Great Wall |
| L6.30 | p. 117.42 | *Vbi ex* | How the army fights; why officers serve in their own country |
| L6.31 | p. 118.3 | *Porrò, hisce* | The king, his household and his post riders |
| L6.32 | p. 118.16 | *Super hęc,* | The secret inspectors |
| L6.33 | p. 118.32 | *In singulis* | The king's tablet; the succession; foreign envoys |
| L6.34 | p. 118.43 | *Iam de* | The king's revenue |
| L6.35 | p. 119.4 | *Accedit non* | No lords but the king; office earned by merit |
| L6.36 | p. 119.14 | *Religionis, quę* | Religion; an image said to go back to St Thomas; the learned on the soul; hair and shaven priests |
| L6.37 | p. 119.32 | *Mundum vniuersum* | How the world and the first men began |
| L6.38 | p. 119.43 | *Non pauci,* | Idols, sky and demons |
| L6.39 | p. 119.53 | *Sed qui* | Casting lots before the idol |
| L6.40 | p. 120.18 | *Mortuorum exsequiæ* | Funerals and mourning |
| L6.41 | p. 120.40 | *Ac ne* | Rites for ships; those who believe nothing; bad faith; children sold for debt; long nails |
| L6.42 | p. 121.3 | *Cognitores capitalium* | Prisons and floggings |
| L6.43 | p. 121.14 | *Cum hac* | Vices; the king's pride and taxes |
| L6.44 | p. 121.24 | *Externorum Regum* | How foreign envoys are treated; the Chinese opinion of themselves |
| L6.45 | p. 121.39 | *In hosce* | What stands in the way of the Gospel |
| L6.46 | p. 121.52 | *Hactenus de* | Back to the story; Fernando de Andrade's fair dealing at Canton |
| L6.47 | p. 122.22 | *Siquidem ex* | The outrages of the captains who came after |
| L6.48 | p. 122.33 | *Igitur Lusitani,* | The Portuguese escape in a storm; Thomas Petreius dies in prison; the Chinese turned hostile |

## Settled without you

No change to the read lines in any of these. "Both copies" means Rome and Granada.

- **Words another printing has otherwise, confirmed in Granada:** *colos* 116.27 (Cologne and Antwerp *color*; *colos* is the old form); *munere* for *munenere* 116.10
  (all three; see the misprints); *quamlibet* 111.24 (see below); *chortes* 114.54 (Antwerp *cohortes*); *obstat* 121.43 (Venice *obstant*); *laboris* 119.9 (Venice
  *laboribus*); *nationibus* 121.25 (Venice *rationibus*); *iccirco* 119.29 (Antwerp *idcirco*).
- **Words faint or doubtful in the Rome copy, clear in Granada:** *præcipue* 110.18, *vrbes* 111.24, *sagum* 111.53, *syluestrium maxime* 112.41, *oblongas* 113.25, *reducto* 113.54, *lectis-* 116.25,
  *præcelso* 116.49, *suspensisue* 117.13, *moriens* 118.46, *quidam etiam* 119.45, *mensæ* 120.27, *impudicarum* 121.23, *fabulæ* 121.46.
- **Full stops before a small letter or *&*:** all 167 hold.
- ***ii* and *ij*:** all as read except 116.53 (item 1). Florence mixes them, even in one line (*alijs alii ministeriis* 113.45).
- **Accents and hooked e:** all as read except 118.4 (item 1). *a fronte* 111.48 and *a consiliis* 118.6 have no accent in either copy. The accents of *è spumis* 119.33 and *è terra* 119.39 are blunt; read as graves like the rest.
- **Stops the readers doubted, kept:** *loco:* 112.25, *capti,* 113.43, *vacat.* 115.21, *diligentia,* 115.30, *censetur:* 115.52, *peritus,* 116.22, *sedent,* 116.26, *excepto,* 116.33, *turmæ;* 116.40, *re,* 116.53, *circuit;* 118.25.
  At *ærarium;* 116.14 both copies have a faint second comma before the semicolon; all three printings have the semicolon alone.
- **Semicolons where two printings have a comma** (Cologne and Antwerp, about a dozen places, such as *accipiunt;* 111.41, *classes;* 116.19, *insulæ;* 122.5): a semicolon in Granada in each, and in Venice.
- **Stray marks rightly left out:** the upright stroke after *lapide* 111.6 (in both copies, broken and below the line: ink from the other side), and specks over *quod* 109.16, *illustria* 109.13, *Porro* 111.24 and *mercium,* 119.3 in Granada.
- **Page ends:** no catchword was read as text; every page runs on to the next. The margin letters run A–C on the right-hand pages and D–F on the left-hand ones, none missing.
- **Abbreviations written out:** *&*, *-q.*, *neq.*, *atq.*, *repub.* (*republica*, *reipublicæ*, *rempublicam*), the tilde for *m* or *n*.
- **Left out:** running heads, catchwords, signatures, ornaments, *Libri sexti Finis.*

## Likely misprints kept in the printed text (for phase 2)

All are in both copies.

- p. 116.9–10 *mune-/nere* (*munere*): the syllable *ne* set twice, over the line's end
- p. 112.34 *petoristæ* (*petauristæ*, tumblers; the other three printings have *petoristæ* too, so it may be Maffei's own spelling)
- æ or ę for œ: *amęna* 110.8, *fætor* 120.24, *fædissimo* 121.24, *cæperam* 122.7; œ for æ: *mœnianis* 110.44 (*mænianis*, balconies)
- u for v at the start of a word: *ut* 119.19, *uini* 120.15
- Punctuation against the sense: p. 112.38 *pulsu; tibiarum*; p. 113.4 *viri. ac matronæ*; p. 114.8 *pretiis. vel etiam*; p. 116.53 *Prætor; agitata re*; p. 118.45 *supputationem; aureorum*; p. 118.53 *percipi. vt*;
  p. 122.16 *visa. et*; p. 122.31 *dicendo. cuius*

## Wording: nothing like *Præturam* in this book

The script found no change of wording that Venice shares with Cologne. One place should be checked on their pages: **p. 111.24 *acies quamlibet fatigata***
("eyes however tired"). The OCR of both Cologne and Venice has *qualibet*. That is probably *quālibet* with the tilde lost, since the OCR often loses it, and
*qualibet* gives poor sense. Both copies of Florence and Antwerp have *quamlibet*. **No decision needed now.**

*Color* (116.27) is already in `data/calibration/collation-1588-1589.md`; Antwerp has it too.

## Unverified

- **p. 114.44 *degunt;***: a semicolon or a colon. The lower mark has a short tail in both copies, but it is smudged in Granada, and the three printings have a colon. Kept as a semicolon, as *contexta;* was in book 5 (102.42).
- The reading in Granada was one pass by eye. Pages 113 to 116 are speckled there with ink from the other side, so a small slip in a stop on those pages is the likeliest thing to have been missed. The phase 2
  proofread should use both copies.
- The other printings are cited from OCR, not from their page images. That OCR often prints ſ as f and loses tildes, so it is no evidence for either. Accents, hooked e and *ii* / *ij* were not compared with them.
- That *Chia*, *Pù*, *ychan* and *Tutan* are Chinese words rests on Maffei's context and general knowledge; I looked up no source.
