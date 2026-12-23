# Book 4: the printed text, for approval (gate 1)

*Prepared 2026-12-22. All seven items accepted and applied the same day: `text/orig/L4.xml` is the approved text. As prepared: the draft, `data/review/L4-orig.xml`, is built from the read lines as they
stand, with the section cuts of item 6, and passes the TEI check; it does not have the corrections of items 1–4. A trial
build with all of them also passes.*

**Seven decisions.** Items 1–4 are 31 small corrections to the read lines, item 5 a misprint someone struck out in ink, item 6
the sections, item 7 the text itself. "Accept as recommended" covers all seven.

**What was read.** Florence 1588, pp. 69–88 (archive.org images 79–98, the "Rome copy"): no page missing, 973 printed
lines, 60 margin letters, one printed paragraph, no marginal notes, one word marked as foreign (*Mir*, p. 70.16), and 53 lines
with the printer's quotation marks („) in the margin. The readers recorded 512 doubts, most of them routine. For this summary I
read the whole book for sense, compared its words and its stops by script with the OCR of Cologne 1589, Venice 1589 and Antwerp
1605, and checked on the **Granada copy** of the same edition the 163 full stops before a small letter, nearly all of
the 168 words read with an accent or a hooked e, and about 130 other doubtful places. As in books 2 and 3, the Rome copy often
loses the tail of a comma or gains a mark.

Places are given as page and row of the read file. All Apply lines are for `works/maffei/data/witnesses/read/L4/`; each was
checked to match exactly once, in the line named. On acceptance the matching notes in the `.doubts.tsv` files should be
updated too.

## For your decision

### 1. Ten misread letters and accents

The Granada copy shows the right letter in each. **Recommended: accept all.**

| Place | Read line | Granada copy | Other printings (OCR) |
|---|---|---|---|
| p. 73.13 | *pilà* | *pila*, specks only | not compared for accents |
| p. 73.14 | *ex eò ipso* | *eo*, specks only | not compared |
| p. 73.21 | *labbre* | *labore*, a clean o | *labore* in all three |
| p. 73.46 | *cùm in oculis* | *cum*, a faint speck | not compared |
| p. 74.37 | margin letter *E* | F, so the page runs D, E, F as it should; in both copies the letter has a narrow foot, with a stray curve just below it (the margin letter C of p. 73 showing through) | – |
| p. 81.49 | *caussam* | *cauſam*, one ſ; the Rome copy looks the same | *cauſam* in all three |
| p. 81.52 | *potissimùm* | *potissimum*, no accent; a blur in the Rome copy | not compared |
| p. 82.52 | *sęmel* | *ſemel*, no hook | no difference found |
| p. 84.54 | *pobilibus* | *nobilibus*: only specks below the n, and below other letters of the line | *nobilibus* in all three |
| p. 88.24 | *cui-/denti* | *eui-*, a clear e | *euidenti* in all three |

**Apply:**
- `n0083.tsv` line 13: `to pilà dimidiatum` → `to pila dimidiatum`
- `n0083.tsv` line 14: `ex eò ipso` → `ex eo ipso`
- `n0083.tsv` line 21: `perpetuo labbre` → `perpetuo labore`
- `n0083.tsv` line 46: `cùm in oculis` → `cum in oculis`
- `n0084.tsv` line 37 (the margin letter): `E` → `F`
- `n0091.tsv` line 49: `per caussam` → `per causam`
- `n0091.tsv` line 52: `potissimùm` → `potissimum`
- `n0092.tsv` line 52: `haud sęmel` → `haud semel`
- `n0094.tsv` line 54: `pobilibus` → `nobilibus`
- `n0098.tsv` line 24: `cui=` → `eui=`

**Decision:** 2026-12-22, Nathan: "Accept both" (books 3 and 4, all items as recommended). Applied the same day.

### 2. Eighteen misread stops

The Granada copy shows the stop given in each. **Recommended: accept all.**

| Place | Read line | Granada copy | Other printings (OCR) |
|---|---|---|---|
| p. 70.40 | *perduxit; sepsit-* | colon, with specks between the dots | colon in all three |
| p. 70.52 | *accepit, ac* | full stop | full stop in Cologne, Venice |
| p. 72.48 | *meo. ac* | comma | comma in all three |
| p. 72.52 | *angustiis. mentio* | comma | comma in all three |
| p. 73.25 | *sagittæ. cum* | comma | comma in Cologne, Venice |
| p. 73.54 | *repetit. inspi-* | comma | comma in all three |
| p. 74.30 | *milite. et* | comma | comma in Cologne, Venice |
| p. 78.32 | *coniungeret; ipsamque* | comma, with a faint speck above | comma in Venice, Antwerp |
| p. 79.45 | *missus. cum* | comma | comma in Cologne |
| p. 80.7 | *manat; et* | colon | colon in all three |
| p. 82.53 | *quam. et* | comma | comma in all three |
| p. 83.45 | *illecti, pulsis* | full stop | comma in Cologne; Venice and Antwerp unclear |
| p. 83.54 | *paucæ, armamentarium* | full stop | full stop in Cologne, Venice |
| p. 86.4 | *habuit; inde* | colon | colon in all three |
| p. 86.5 | *inspicerent; ac* | colon | colon in all three |
| p. 86.15 | *animalia pro* | comma with a thin tail; only a faint speck in the Rome copy | comma in all three |
| p. 86.16 | *niterentur, / Inde* | full stop | full stop in all three |
| p. 87.9 | *amissa, reliqua* | full stop | full stop in all three |

At p. 83.45 the full stop breaks the sentence (*benignitate promissorum illecti. pulsis …*); the reading text can put the comma back.

**Apply:**
- `n0080.tsv` line 40: `perduxit; sepsit` → `perduxit: sepsit`
- `n0080.tsv` line 52: `accepit, ac` → `accepit. ac`
- `n0082.tsv` line 48: `rente meo. ac` → `rente meo, ac`
- `n0082.tsv` line 52: `angustiis. mentio` → `angustiis, mentio`
- `n0083.tsv` line 25: `sagittæ. cum` → `sagittæ, cum`
- `n0083.tsv` line 54: `repetit. inspi-` → `repetit, inspi-`
- `n0084.tsv` line 30: `milite. et` → `milite, et`
- `n0088.tsv` line 32: `iungeret; ipsamque` → `iungeret, ipsamque`
- `n0089.tsv` line 45: `missus. cum` → `missus, cum`
- `n0090.tsv` line 7: `manat; et` → `manat: et`
- `n0092.tsv` line 53: `quam. et` → `quam, et`
- `n0093.tsv` line 45: `illecti, pulsis` → `illecti. pulsis`
- `n0093.tsv` line 54: `cæ, armamentarium` → `cæ. armamentarium`
- `n0096.tsv` line 4: `habuit; inde` → `habuit: inde`
- `n0096.tsv` line 5: `inspicerent; ac` → `inspicerent: ac`
- `n0096.tsv` line 15: `putria animalia pro` → `putria animalia, pro`
- `n0096.tsv` line 16: `niterentur,` → `niterentur.`
- `n0097.tsv` line 9: `amissa, reliqua` → `amissa. reliqua`

**Decision:** 2026-12-22, Nathan: "Accept both" (books 3 and 4, all items as recommended). Applied the same day.

### 3. p. 75.3 *veritus;* and p. 85.3 *traijcere;*: commas

Both stand at the right-hand end of a page's first line. The Rome copy has a comma, and above it, higher than the top dot of a
semicolon, a separate mark. Granada is blotted at both. All three printings have a comma at 85.3, Cologne and Venice at 75.3,
and the sense allows no more. The place matters: *dubius;* (book 3, item 5) is also on the first line of a page, and the opening „ of p. 75
has the same kind of mark above it in both copies, so the marks look like damage at the edge of the type rather than stops.
**Recommended: comma in both.** The alternative is to keep the semicolons as slips of the printer. Best decided the same way as
book 3's item 5.

**Apply:**
- `n0085.tsv` line 3: `veritus;` → `veritus,`
- `n0095.tsv` line 3: `traijcere;` → `traijcere,`

**Decision:** 2026-12-22, Nathan: "Accept both" (books 3 and 4, all items as recommended). Applied the same day.

### 4. p. 73.48 *Prætor Almeidà*: no accent

Both copies have a small mark over the last a, so it is not a blot in one copy only. But in Granada it is a short upright tick with a
dot under it, not the heavy slanting stroke of the real accents on the page (*è*, *eò*), and *Lusitania* six lines lower
(73.54) has the same tick in both copies, which the reader rightly left out. **Recommended: *Almeida*.** The alternative is to
print the accent, as with *pàtrem* (book 3, item 6). The reading text is the same either way.

**Apply:**
- `n0083.tsv` line 48: `Almeidà,` → `Almeida,`

**Decision:** 2026-12-22, Nathan: "Accept both" (books 3 and 4, all items as recommended). Applied the same day.

### 5. p. 86.14 *in frustra dissectos*: keep *frustra*

The sense needs *frusta* (the horses "cut in pieces"), and all three printings have it. Florence printed *frustra*, and in **both** copies
a slanting stroke runs through the r. In Granada it is plainly a line drawn across the letter. That suggests the slip
was corrected by hand before the books were sold, but I have seen only two copies and cannot prove it. (Book 2's
*integrara*, p. 46.49, has a stroke too, in Granada alone.) **Recommended: the printed text keeps *frustra*, as the type has it; the
reading text corrects it to *frusta*, with a note, since the slip makes another word (decided 12).** The alternative is to print *frusta*,
taking the stroke as the printer's own correction.

**Apply:** nothing changes in the read lines. (For the alternative: `n0096.tsv` line 14, *frustra* to *frusta*.)

**Decision:** 2026-12-22, Nathan: "Accept both" (books 3 and 4, all items as recommended). Applied the same day.

### 6. The 63 sections

Florence prints book 4 as one paragraph, so every cut after the first is ours. There was no list of cuts for this book; the one
below is my proposal. The sections run from 100 to 235 words, 161 on average, and all begin at turns of the narrative. **Recommended: accept
the 63 as listed below.** Once approved, the numbers are fixed. The doubtful ones:

- **74.54, keep the cut** at *Quid ergo*, inside Almeida's speech. The page has a comma before it, but a capital Q, and the
  question opens the second part of the speech. Without this cut and the next the speech would be one section of over 500 words.
- **75.14, keep the cut** at *veruntamen, antequam*, the turn to Dabul. It begins with a small letter, after a full stop.
- **72.11, keep whole** (235 words). A cut at *Ea re animaduersa* (72.23) would leave two sections of about 115 words.
- **84.50, keep whole** (221 words). A cut at *Sed ingruenti* (85.9) would divide the night crossing from its result.
- **87.6, keep the cut** at *Inde, vitandis* (100 words): the spring at Anjediva and Cananor belongs neither to Noronha's death nor to the new fleet.

**Apply:** write `L4-sections.tsv` from the table below (page, row, first words, what); the draft has all 63 cuts.

**Decision:** 2026-12-22, Nathan: "Accept both" (books 3 and 4, all items as recommended). Applied the same day.

### 7. The printed text

**Recommended: approve it, with items 1–6 as decided** (*approved for now*). Then the corrections go into the read lines, the 20
page files and the cuts are gathered into `read/L4.read.tsv`, and `python -m pipeline orig maffei L4` writes `text/orig/L4.xml`.

**Decision:** 2026-12-22, Nathan: "Accept both" (books 3 and 4, all items as recommended). Applied the same day.

## The sections

| Section | Starts | First words | What |
|---|---|---|---|
| L4.0 | p. 69 | *HISTORIARVM INDICARVM* | The book's title |
| L4.1 | p. 69.7 | *SEQVITVR annus* | (printed paragraph) The year 1508; the kings roused; Cambay described |
| L4.2 | p. 69.31 | *Hisce tot* | The Sultan has timber fetched for a fleet; Amaral takes much of it; the ships built at Suez |
| L4.3 | p. 70.14 | *In eam* | Hocenus in command; Diu and its lord Jazius |
| L4.4 | p. 70.35 | *Eam insulam,* | Diu made rich and strong; the town for the Turks, and why they are called Rumes |
| L4.5 | p. 70.51 | *Hic aduenientem* | Jazius joins Hocenus; Lourenço reported at Chaul; Nizamaluco's port |
| L4.6 | p. 71.14 | *Ergo, dum* | Rumours of the fleet disbelieved; its sudden appearance |
| L4.7 | p. 71.32 | *Hocenus is* | Lourenço makes ready; the first day's skirmish |
| L4.8 | p. 71.48 | *Proxima nox* | The second day: the guns, the tall netted ships |
| L4.9 | p. 72.11 | *Multi eo* | Lourenço wounded, Maimames killed; Jazius slips in by night; Lourenço will leave only by daylight |
| L4.10 | p. 72.34 | *In eo* | His ship holed and caught on the fishing stakes; he refuses to be saved |
| L4.11 | p. 72.52 | *Cuncti sese* | The flagship surrounded; the galleys' attacks |
| L4.12 | p. 73.11 | *Inter hæc,* | Lourenço's death; the ship taken |
| L4.13 | p. 73.22 | *Duorum hinc* | Two brave men: Frerius and Andreas of Porto |
| L4.14 | p. 73.34 | *Cæterum potiti* | The losses; Maimames honoured as a saint; Almeida's answer to the news |
| L4.15 | p. 73.52 | *Inter hæc,* | Albuquerque back at Hormuz; Nabande burned; Almeida will not yet hand over the government |
| L4.16 | p. 74.22 | *Ardebat cupiditate* | Almeida's grudge; Albuquerque sent to Cochin; the fleet at Anjediva |
| L4.17 | p. 74.34 | *Quando peccatis* | Almeida's speech: God's help so far |
| L4.18 | p. 74.54 | *Quid ergo* | The speech: why he waited, and why now |
| L4.19 | p. 75.14 | *veruntamen, antequam* | The speech: first Dabul, then the Egyptians |
| L4.20 | p. 75.32 | *Magno silentio,* | The speech applauded; Dabul and its garrison; the fleet's numbers |
| L4.21 | p. 75.49 | *Vt in* | Dabul stormed, sacked and burned |
| L4.22 | p. 76.17 | *Ab hoc* | Almeida before Diu; both sides' plans |
| L4.23 | p. 76.34 | *Nocturnum dein* | The battle of Diu begins |
| L4.24 | p. 76.47 | *Tum, intrepide* | Nonnius boards the enemy flagship and falls; the others fight on |
| L4.25 | p. 77.7 | *Hocenus ipse,* | Hocenus flees; the Calicut boats flee; the rout |
| L4.26 | p. 77.21 | *Vna restabat* | The great ship of Jazius sunk; the wonder of Nonnius's leaking ship |
| L4.27 | p. 77.31 | *Cæsa eo* | The losses; the thrift of that age, and the luxury since |
| L4.28 | p. 77.46 | *Verum eo* | The spoils and the Sultan's banners; what the victory gained |
| L4.29 | p. 78.10 | *Ex eo* | Peace with Jazius; Chaul and Baticala made tributary |
| L4.30 | p. 78.26 | *Interea Emmanuel* | Coutinho sent out; Almeida gives way to Albuquerque |
| L4.31 | p. 78.38 | *Ducis huiusce,* | Almeida's death near the Cape |
| L4.32 | p. 78.54 | *Per idem* | The attack on Calicut; Coutinho in the palace |
| L4.33 | p. 79.16 | *Multa erant* | The looters cut down; Coutinho killed, Albuquerque wounded |
| L4.34 | p. 79.30 | *Periere eo* | The losses, and who was to blame |
| L4.35 | p. 79.41 | *Eadem æstate,* | Laurerius shipwrecked; Sequeira reaches Sumatra |
| L4.36 | p. 80.3 | *Longitudo insulæ,* | Sumatra described |
| L4.37 | p. 80.21 | *Sequeria igitur* | Sequeira's treaties in Sumatra and at Malacca |
| L4.38 | p. 80.34 | *Sed hæc* | The Arabs turn the king of Malacca against him |
| L4.39 | p. 81.3 | *Infandi sceleris* | The plot of the banquet |
| L4.40 | p. 81.15 | *Mos erat* | The second plot: the spice cargoes |
| L4.41 | p. 81.29 | *Inter hæc,* | The ambush laid |
| L4.42 | p. 81.45 | *Vbi dicta* | The game of draughts; Patiacus waits for the smoke |
| L4.43 | p. 82.7 | *Non eadem* | The attack breaks out too soon; Sequeira warned |
| L4.44 | p. 82.19 | *Et iam* | Sequeira escapes, threatens revenge and sails home |
| L4.45 | p. 82.41 | *Albuquercius interim* | Albuquerque's new fleet, meant for Hormuz; Goa |
| L4.46 | p. 83.3 | *Ab ea* | Timoja's news: the Sabaio dead, his son Idalcan hard pressed |
| L4.47 | p. 83.22 | *Pro certo* | Timoja's offer; the forts of Goa taken and terms sent |
| L4.48 | p. 83.43 | *Goani, dissipatis* | Goa opens its gates; what was found there |
| L4.49 | p. 84.5 | *Ad hæc,* | Goa settled as the capital; Idalcan sends Camalcan ahead |
| L4.50 | p. 84.21 | *Eius aduentu,* | The two peoples of Goa both court Camalcan |
| L4.51 | p. 84.33 | *Neque ad* | The Portuguese grumble; Albuquerque punishes the plotters |
| L4.52 | p. 84.50 | *Iam uerò,* | Camalcan crosses by night; the Portuguese driven into the citadel |
| L4.53 | p. 85.19 | *Interea Camalcan* | Peace offered through Machado; the coming monsoon; Albuquerque holds on |
| L4.54 | p. 85.36 | *Camalcan, Albuquercii* | Idalcan arrives; the siege; Goa abandoned |
| L4.55 | p. 86.7 | *Hoc defunctos* | Thirst, hunger and the guns of the two forts |
| L4.56 | p. 86.23 | *Aduersus eam* | The night attack on the forts |
| L4.57 | p. 86.42 | *Quo tam* | The fire-rafts; Noronha's death |
| L4.58 | p. 87.6 | *Inde, vitandis* | Spring: Anjediva, Cananor, the peace of Cochin kept |
| L4.59 | p. 87.16 | *Per eosdem* | A new fleet from Portugal; Albuquerque turns back to Goa |
| L4.60 | p. 87.34 | *Duo primum* | Goa retaken, 25 November 1510; Timoja too late; the Muslims hunted down |
| L4.61 | p. 88.3 | *Post hæc,* | Goa ordered; marriages; the crucifix found in a wall |
| L4.62 | p. 88.22 | *Neque huic* | St James seen in the battle; Albuquerque's gifts to him |
| L4.63 | p. 88.35 | *Circa id* | Twelve friars sent to the Congo |

## Settled without you

No change to the read lines in any of these. "Both copies" means Rome and Granada.

- **Words another printing has otherwise, confirmed in Granada:** *Eæ* 73.6 (the OCR of Cologne and Antwerp has *Ex*, perhaps misreading *Eæ*); *offundunt* 75.53;
  *Vasæo* 76.34 (Cologne, Antwerp *Vasco*); *ac durum* 77.39; *visebantur* 78.3; *cæso* 79.11; *stamno* 80.5; *decresse* 81.21–22 (Venice too).
- **ſ or f, confirmed in Granada:** *conserere* 71.52, *confestim* 71.53, *conserta* 76.6: a long ſ in the first and third, a barred f in the second.
- **Words run together, so printed in both copies:** *exaltero* 77.13, *piostio* 77.14, *finitomox* 77.31.
- **Hooked e, confirmed in Granada** wherever read, except in *sęmel* (item 1): *Gręca* 70.48, *inusitatę* 71.26, *ęternę* 74.44, *gerendę* 79.37,
  *Decanę* 82.51, *Indię* 83.3, *deditę* 84.27 and the rest.
- **Accents confirmed:** *vnà* 88.36, *cùm* 78.50, *enixè* 78.12, *uerò* 84.50 (so printed, with u), *serò* 79.25. There is none on *a naualibus* 70.9,
  *a Ciaulo* 72.31, *e Socotora* 79.42, *multos e subiectis* 83.17.
- **Stops confirmed:** *respondit.* 72.29; *circumsistunt.* 73.3; *mori.* 76.40; *periere.* 78.50; *conferunt.* 79.33; *Imperator.* 75.33;
  *subsequitur.* 84.19; *instituit.* 85.6; *extemplo.* 85.50; *incubuit.* 88.4; *Regem,* 69.19; *pacem,* 80.22; *castellis,* 85.42; *maturasset,* 85.49;
  *insidiis,* 87.6 (set high, like an apostrophe, in both copies); *accurrit;* 83.12; *præstolentur;* 81.23.
- **Full stops with a slight tail in Granada, kept:** 69.27 *inutilis*, 71.11 *est*, 72.21 *iacit*, 74.24 *vlciscendæ*, 75.54 *dimicatum*, 78.14 *apparatu*,
  80.32 *fœdus*, 82.5 *stringere*, 84.49 *suspensi*, 85.45 *decreuit*. Cologne and Venice have a full stop at all ten. Four more (71.12, 71.18, 82.51, 83.18) have specks or a slighter tail.
- **Stray marks rightly left out** (Granada has none there, or only loose specks): *futurum* 69.34, *vna cum* 70.23, *causa* 71.30, *nis* 73.39,
  *dignosci* 73.45, *Paulo* 78.8, *modo* 78.53, *sobolem* 88.6.
- **The printer's „** stand beside the lines of three speeches: 72.46–49 (4 lines), 74.34–54 (20), 75.3–32 (29); the same lines in Granada.
- **Page ends:** no catchword was read as text; every page runs on to the next.
- **Abbreviations written out:** *&*, *-q.*, the tilde for *m* or *n*.
- **Left out:** running heads, catchwords, signatures, ornaments, *Libri quarti Finis.*
- ***Mir* 70.16** is a bare native word, marked foreign (decided 4) with the code `ar`; Maffei calls it Persian (*patria lingua*), so phase 2 should
  confirm the code. *zalam*, *Raiam*, *Bendaram*, *iuncos* are inflected or used as Latin and are not marked.

## Likely misprints kept in the printed text (for phase 2)

- p. 76.3 *hastisqeu* (*hastisque*); p. 77.34 *Lusitanornm* (*Lusitanorum*), as the three printings
- p. 77.13–14 *exaltero euri-/piostio* (*ex altero euripi ostio*); p. 77.31 *finitomox* (*finito mox*)
- p. 81.21–22 *decresse* (*decreuisse*, as Cologne and Antwerp; Venice has *decresse*)
- p. 86.14 *frustra* (*frusta*), if item 5 is accepted
- æ for œ: *cæptum* 71.54, *Pænos* 77.42, *fæde* 78.34, *cæpta* 81.50, *fædissimæ* 85.30, *cæpti* 86.13, *cæptis* 87.31
- p. 80.5 *stamno* (*stanno* in Antwerp; Cologne and Venice have *stamno*, itself an old spelling)
- p. 76.34 *Vasæo*: not a misprint; *Nonnius Vascus* in book 3 (p. 54.48) is probably the same man (`L4-names-places-draft.md`)
- Punctuation against the sense: p. 72.43 *toto impetu, niterentur* (so all three printings); p. 74.51 *discussit, vt* (full stop in Cologne, Venice);
  p. 74.54 *potuerim, Quid*, p. 75.10 *malui, / Nunc* and p. 83.52 *continuit, In* (full stop in the three printings); p. 83.45 *illecti. pulsis*, if item 2 is
  accepted; p. 84.28 *flagitij. turpitudinem* (a dot in both copies, nothing in the three printings)

## For the record: Cologne differs in wording

Besides misprints, the OCR of Cologne 1589 has a few different words, and Antwerp 1605 shares them; Venice 1589 agrees with Florence:
*masculum nuper asperumque* (Florence *ac durum*, 77.39), *effundunt* (*offundunt*, 75.53), *videbantur* (*visebantur*, 78.3),
*decreuisse* (*decresse*, 81.21–22) and probably *intermissas* (*intermistas*, 72.31). *Asperumque* is no compositor's slip. The test
behind decided 1 found no difference in wording in its five samples, and Cologne's title page says *Omnia ab Auctore recognita*. Five small words are
no reason to change the base. *Added after the check:* all five were read on Cologne's page images, and a comparison of books 1–7 found
only twelve such differences in about 71,700 words (`data/calibration/collation-1588-1589.md`). Florence stays the base. **No decision needed.**

## Unverified

- **The Granada copy was used for doubtful places only.** Commas, semicolons and colons nobody doubted were compared by script with the other printings'
  OCR, and looked at where at least two disagreed with us. Words read without an accent were not checked for a missed one. The phase 2 proofread
  should use both copies.
- The other printings are cited from OCR, not from their page images. That OCR often prints ſ as f, so it is no evidence between the two.
- p. 82.54 *mare; illa*: the lower dot has a tail in both copies, but the three printings have a colon. Kept as a semicolon.
- p. 77.22 *castelli: tecta*: the lower dot has a slight tail in Granada; colon in the three printings. Kept as a colon.
- p. 76.13 *auecta. multo*: Granada has only a short upright stroke where the Rome copy has a clear full stop. Kept, with Venice.
- Whether the stroke through *frustra* (item 5) was made in the printing shop.
