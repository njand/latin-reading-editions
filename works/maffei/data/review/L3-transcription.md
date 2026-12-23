# Book 3: the printed text, for approval (gate 1)

*Prepared 2026-12-22. All eight items accepted and applied the same day: `text/orig/L3.xml` is the approved text. As prepared: the draft, `data/review/L3-orig.xml`, is built from the read lines as they
stand, with p. 60 in its place, and passes the TEI check; it does not yet have the corrections of items 1 and 3–6. A trial
build with all of them also passes.*

**Eight decisions.** Item 1 removes a line read twice, item 2 brings in the missing p. 60, items 3–6 are 18 small corrections
to the read lines, item 7 is the sections, item 8 the text itself. "Accept as recommended" covers all eight.

**What was read.** Florence 1588, pp. 49–68: pp. 49–59 and 61–68 on archive.org images 60–78 (the "Rome copy"), p. 60 on the
Granada copy. 975 printed lines (974 after item 1), 60 margin letters, one printed paragraph, no marginal notes, one word
marked as foreign (*xa*, p. 68.24). The readers recorded 390 doubts, most of them routine. For this summary I read the whole
book for sense, compared its words and its stops by script with the OCR of Cologne 1589, Venice 1589 and Antwerp 1605, and
checked on the **Granada copy** of the same edition about 100 doubtful places and nearly all of the 175 full stops before a small letter.
As in book 2, the Rome copy often loses the tail of a comma or gains a blot.

Places are given as page and row of the read file. All Apply lines are for `works/maffei/data/witnesses/read/L3/`; each was
checked to match exactly once, in the line named. On acceptance the matching notes in the `.doubts.tsv` files should be
updated too.

## For your decision

### 1. p. 56, last row: a catchword read as text

The read lines have *ap-* / *pellat.* at the foot of p. 56 and *pellat. victitant milio* at the head of p. 57, so the draft
prints *appellat. pellat. victitant*. In both copies the *pellat.* on p. 56 stands alone below the last line, at the right:
it is the catchword. The three later printings have the word once (OCR). The doubts file's remarks that p. 56
has 51 lines and no catchword are wrong: it has 50 and this one. **Recommended: delete the row.**

**Apply:**
- `n0067.tsv` line 55: delete the row (text `pellat.`)

**Decision:** 2026-12-22, Nathan: "Accept both" (books 3 and 4, all items as recommended). Applied the same day.

### 2. The missing p. 60

*What the files say.* The archive.org scan has no p. 60: image 70 is p. 59 and image 71 is p. 61 (`data/calibration/scans.md`,
`leaves.tsv`). The page was read from the Granada PDF (PDF page 34, left half) into `read/L3/granada/p60.tsv`, 50 lines and
three margin letters, under the placeholder leaf number 60070. The reader's comparison of pp. 59 and 61 in the two copies found the same
setting of type, line for line (`granada/p60-note.md`). The joins fit: p. 59 ends *ad-* with the catchword
*ducerent.*, and p. 60 begins *ducerent.*; p. 60 ends *in-*, and p. 61 begins *gressi,*. The sense runs through both.

**Recommended:**
- **p. 60 enters the text as an ordinary page**, between images 70 and 71, keeping the leaf number 60070 (it is no archive.org
  image and sorts nowhere by itself, so the gathering puts it in place).
- **Its page break links to the Granada record**, `https://digibug.ugr.es/handle/10481/3979`. The program now makes every link
  from the archive.org image number, so it would write a false address for this page. It needs a small change, with a test,
  before the text is written; p. 192 in book 10 needs the same. The draft was built with that link put in by hand.
- **The text's header and the colophon name the Granada copy** as the source of p. 60. Only the header needs the program change.
- **p. 61 keeps its printed number, 67** (the edition's own error, in both copies), so two page breaks in book 3 are
  numbered 67. Wherever we cite the page ourselves (*p. 61*), we use the true number, as the sections below do.

**Apply:** when the lines are gathered into `read/L3.read.tsv`, put all the rows of `granada/p60.tsv` after the last row of `n0070.tsv` and
before the first of `n0071.tsv`; no read line changes.

**Decision:** 2026-12-22, Nathan: "Accept both" (books 3 and 4, all items as recommended). Applied the same day.

### 3. Fifteen misreadings

The Granada copy shows the right letter or stop in each. **Recommended: accept all.**

| Place | Read line | Granada copy | Other printings (OCR) |
|---|---|---|---|
| p. 50.12 | *disseruit, Haud* | full stop | full stop in Cologne, Venice |
| p. 50.38 | *artes. pauentem* | comma | comma in all three |
| p. 50.45 | *sit. plurimos* | comma | comma in all three |
| p. 50.49 | *compulsurum; ac* | colon | colon in Cologne, Venice |
| p. 52.31 | *sinę* | *ſine*, no hook; none seen in the Rome copy either | not compared |
| p. 53.24 | *nou est* | *non*, the n closed at the top | *non* in all three |
| p. 54.26 | *genere. et* | comma | comma in Cologne, Venice |
| p. 54.27 | *Laurentius. patris* | comma | comma in Cologne, Antwerp |
| p. 54.28 | *Lusitanis. prę-* | comma | comma in all three |
| p. 59.26 | *est; sed* | colon, and in the Rome copy too | colon in all three |
| p. 61.40 | *est, egregie* | semicolon, with a speck above; the same in the Rome copy | semicolon in Cologne, Venice |
| p. 64.15 | *accessit; vt* | colon, with a speck below | colon in Cologne, Venice |
| p. 64.36 | *sit, vbi* | full stop | full stop in all three |
| p. 66.23 | *tempus, è* | no stop (the Rome copy has a faint mark) | none in all three |
| p. 68.21 | *respne-* | *reſpue-*, the u open at the top | *respueret* in all three |

**Apply:**
- `n0061.tsv` line 12: `disseruit, Haud` → `disseruit. Haud`
- `n0061.tsv` line 38: `artes. pauentem` → `artes, pauentem`
- `n0061.tsv` line 45: `sit. plurimos` → `sit, plurimos`
- `n0061.tsv` line 49: `compulsurum; ac` → `compulsurum: ac`
- `n0063.tsv` line 31: `sinę vlla` → `sine vlla`
- `n0064.tsv` line 24: `nou est` → `non est`
- `n0065.tsv` line 26: `genere. et` → `genere, et`
- `n0065.tsv` line 27: `Laurentius. patris` → `Laurentius, patris`
- `n0065.tsv` line 28: `Lusitanis. prę-` → `Lusitanis, prę-`
- `n0070.tsv` line 26: `conatus est; sed` → `conatus est: sed`
- `n0071.tsv` line 40: `certatum est,` → `certatum est;`
- `n0074.tsv` line 15: `accessit; vt` → `accessit: vt`
- `n0074.tsv` line 36: `prælium sit, vbi` → `prælium sit. vbi`
- `n0076.tsv` line 23: `tempus, è` → `tempus è`
- `n0078.tsv` line 21: `respne-` → `respue-`

**Decision:** 2026-12-22, Nathan: "Accept both" (books 3 and 4, all items as recommended). Applied the same day.

### 4. p. 57.13 *missis cò militibus*: *eò*

Both copies show a broken letter: a thin left curve, with a loose bit of ink at its top in Granada, where a whole c has a heavy round end. *Cò* is no
word, and all three printings have *eò*. This is the case you settled in book 2 (p. 38.6). **Recommended: *eò*.**

p. 60.51 *in co præsidio* is different: there the letter is whole and heavy and looks like a c. **Keep *co*** as a misprint,
corrected silently in the reading text.

**Apply:**
- `n0068.tsv` line 13: `missis cò mi=` → `missis eò mi=`

**Decision:** 2026-12-22, Nathan: "Accept both" (books 3 and 4, all items as recommended). Applied the same day.

### 5. p. 51.3 *haud dubius; eas*: a comma

The Rome copy shows a comma with a dot above it and another speck higher still; Granada has a blot there. The three
printings have a comma, and the sense allows no more. **Recommended: comma**, taking the dot for another speck. The
alternative is to keep the semicolon as a slip of the printer.

**Apply:**
- `n0062.tsv` line 3: `haud dubius;` → `haud dubius,`

**Decision:** 2026-12-22, Nathan: "Accept both" (books 3 and 4, all items as recommended). Applied the same day.

### 6. p. 55.11 *pàtrem*

Both copies have a mark over the a, so it is type and not a speck, though no accent belongs there. **Recommended: print it**, as you did
*cùrat* in book 2. The reading text is not affected.

Two other marks also stand in both copies, and I recommend leaving them out: a tick over the u of *secundo* (p. 49.7), too small to
call an accent; and a small double speck between *Lusitania* and *adesset* (p. 57.52), where no printing has a stop.

**Apply:**
- `n0066.tsv` line 11: `Franciscum patrem` → `Franciscum pàtrem`

**Decision:** 2026-12-22, Nathan: "Accept both" (books 3 and 4, all items as recommended). Applied the same day.

### 7. The 56 sections

Florence prints book 3 as one paragraph, so every cut after the first is ours. They run from 112 to 265 words, 180 on average.
Fifty-three are in `L3-sections.tsv`; the other three fall on p. 60 (60.11, 60.28, 60.43) and are added now that the page is
read. Without them one section would have over 600 words. I read both sides of each, and all fall at turns of the narrative. **Recommended:
accept the 56 as listed below.** Once approved, the numbers are fixed. The doubtful ones:

- **50.11, keep the cut** at *In eandem sententiam*. With the full stop of item 3, *Haud vana afferebant* (50.12) could start
  a section instead, but that would leave the envoy of Aden's one sentence with the Zamorin's envoy.
- **55.47, keep whole** (232 words). A cut at *Porro insula vniuersa* (56.12) would leave a section of about 60 words.
- **63.16, keep the cut** at *Ad ea vel capienda*: the failed attempt on the guns belongs with the storming of Muscat.
- **64.25, keep the cut** at *Plus viginti*. *Dein omissis ambagibus* (64.20) follows a comma on the page, and Atar's reply belongs with
  the ultimatum.

**Apply:** add to `L3-sections.tsv` the rows 60.11 `Ergo vbi`, 60.28 `Atque`, 60.43 `Inde ad`; the draft has all 56 cuts.

**Decision:** 2026-12-22, Nathan: "Accept both" (books 3 and 4, all items as recommended). Applied the same day.

### 8. The printed text

**Recommended: approve it, with items 1–6 as decided** (*approved for now*). Then the corrections go into the read lines, the
program change of item 2 is made and tested, the 20 page files and the cuts are gathered into `read/L3.read.tsv`, and
`python -m pipeline orig maffei L3` writes `text/orig/L3.xml`.

**Decision:** 2026-12-22, Nathan: "Accept both" (books 3 and 4, all items as recommended). Applied the same day.

## The sections

| Section | Starts | First words | What |
|---|---|---|---|
| L3.0 | p. 49 | *HISTORIARVM INDICARVM* | The book's title |
| L3.1 | p. 49.7 | *HOC tam* | Manuel's aim: Aden, Hormuz and Malacca |
| L3.2 | p. 49.22 | *Non fefellere* | The Moors urge the Zamorin to seek the Sultan's help; Maimames' embassy |
| L3.3 | p. 50.11 | *In eandem* | The envoy of Aden; Qansuh's motives and second thoughts |
| L3.4 | p. 50.32 | *Primùm igitur,* | The Sinai monk sent to Pope Alexander VI with threats |
| L3.5 | p. 51.5 | *Alexander, Senatu* | The monk sent on to Manuel; Manuel's answer |
| L3.6 | p. 51.27 | *Ipse verò,* | Manuel undaunted; Francisco de Almeida's fleet and orders |
| L3.7 | p. 51.40 | *Præfectus, cum* | The voyage of 1505; Kilwa taken and fortified |
| L3.8 | p. 52.7 | *Constitutis Quiloæ* | Mombasa stormed |
| L3.9 | p. 52.18 | *Transmisso inde* | Anjediva and Cannanore forts; the Quilon massacre avenged |
| L3.10 | p. 52.31 | *Interea grauis* | The Cochin succession; Almeida stays at Cochin |
| L3.11 | p. 52.44 | *Plures tum* | Pero de Anhaia at Sofala; Yusuf |
| L3.12 | p. 53.8 | *Ille, non* | Yusuf consents; the fort built; fever |
| L3.13 | p. 53.22 | *Qnam occasionem* | Yusuf calls in Mocondes and the Kaffirs |
| L3.14 | p. 53.38 | *Mocondes, artis* | The Kaffirs' assault broken by the guns |
| L3.15 | p. 53.51 | *Ac ne* | Anhaia kills Yusuf; the succession; Soliman king |
| L3.16 | p. 54.12 | *Interea Zamorinus,* | The Zamorin's new fleet; Varthema's warning |
| L3.17 | p. 54.27 | *Ad eius* | The sea fight off Cannanore: Lourenço's vow and tactics |
| L3.18 | p. 54.41 | *Ac, dissipatis* | The boarding; Nuno Vaz rescued; the victory |
| L3.19 | p. 55.12 | *Per eos* | The Sabaio's attack on Anjediva under the renegade Abdala |
| L3.20 | p. 55.31 | *Inde, ad* | Lourenço driven to Ceylon; the island described |
| L3.21 | p. 55.47 | *Ad hæc,* | Adam's Peak and its footprint; Galle; Lourenço returns |
| L3.22 | p. 56.17 | *Inter hæc,* | Tristão da Cunha and Albuquerque; Madagascar; the monsoons |
| L3.23 | p. 56.30 | *Igitur, ne* | Oja, Lamu; Brava stormed |
| L3.24 | p. 56.43 | *Qua in* | The looters drowned; Socotra and its Christians |
| L3.25 | p. 57.12 | *Quo tempore* | The Fartak fort at Socotra taken |
| L3.26 | p. 57.30 | *Arce capta,* | The Socotrans freed; Cunha leaves Albuquerque and sails for India |
| L3.27 | p. 57.51 | *Inter hæc* | Fear in India; the Zamorin and Cannanore; the drowned crew |
| L3.28 | p. 58.24 | *Nec pro* | The siege of Cannanore begins; the well |
| L3.29 | p. 58.45 | *Cuius rei* | The cotton sacks; Brito's sortie |
| L3.30 | p. 59.5 | *Ex eo* | The blockade; Guadalajara's night raid; the decoy cattle |
| L3.31 | p. 59.21 | *Iisdem ferme* | Fire, famine, prayer; the sea casts up food |
| L3.32 | p. 59.45 | *Iamque appetebat* | The final assault prepared; the friendly prince's warnings; Brito's defences |
| L3.33 | p. 60.11 | *Ergo vbi* | The assault by land and sea beaten off |
| L3.34 | p. 60.28 | *Atque is* | The peace; Cunha's arrival ends the siege; the miracle remarked on |
| L3.35 | p. 60.43 | *Inde ad* | On to Cochin and Panane; the Zamorin's defences; the sworn Arabs |
| L3.36 | p. 61.4 | *Vt primum* | The attack on Panane: the sons lead in, the landing |
| L3.37 | p. 61.21 | *Simulatque euanescente* | Lourenço and the centurion; the rout; the sworn Arabs die |
| L3.38 | p. 61.39 | *Interim, pari* | The ships and forts destroyed, Panane burned; Cunha sails home |
| L3.39 | p. 61.54 | *Dum hæc* | Albuquerque turns to Hormuz; Atar; Calayate submits |
| L3.40 | p. 62.24 | *Longe dissimiles* | Curiate stormed |
| L3.41 | p. 62.47 | *Albuquercius ad* | Muscat: the treaty, and the Arabs' surprise attack |
| L3.42 | p. 63.16 | *Ad ea* | Muscat stormed; the mosque falls |
| L3.43 | p. 63.38 | *Inde ad* | Sohar and Orfacão; Atar's fleet at Hormuz |
| L3.44 | p. 63.54 | *Ibi cum* | Albuquerque's ultimatum; Atar temporizes, then refuses |
| L3.45 | p. 64.25 | *Plus viginti* | Both sides make ready; Albuquerque's orders |
| L3.46 | p. 64.39 | *Sub hæc,* | The battle of Hormuz begins |
| L3.47 | p. 65.6 | *Inter hæc,* | The boarding of the Merim; the enemy fleet burned |
| L3.48 | p. 65.23 | *Hisce tot* | Atar sues for peace; Albuquerque's answer |
| L3.49 | p. 65.45 | *Inter paucas,* | The victory and its sign; the treaty |
| L3.50 | p. 66.13 | *Cæterum, quæ* | The fort begun; desertions; the Persian envoys' tribute |
| L3.51 | p. 66.32 | *Interea cum* | The captains' grievance and petition |
| L3.52 | p. 67.5 | *Verùm ea* | The petition walled up; the crews' sedition |
| L3.53 | p. 67.19 | *Nihil horum* | Atar's plots; Albuquerque rebukes the captains |
| L3.54 | p. 67.40 | *Inde patefacta* | War renewed; the bombardment; the siege; Hormuz's water |
| L3.55 | p. 68.2 | *Albuquercius Nauarchis* | The blockade; the wells of Turumbaque |
| L3.56 | p. 68.28 | *Acriore inde* | Famine in Hormuz; the captains desert; Socotra relieved |

## Settled without you

No change to the read lines in any of these. "Both copies" means Rome and Granada.

- **Words the draft or another printing has otherwise, confirmed in Granada:** *in eo tractu* 52.48 and *eò
  missus* 52.52 (a clear e in each); *exsilii* 50.49; *secunda* 51.47; *uis* 51.15 (so printed, with u); *prælii* 55.10;
  *accepere* 58.25; *Laurerius* 57.42; *fit* 59.7, 64.3; *serendæ* 67.21; *exspectationem* 60.39; *confideret* 60.5.
- **Letters broken or faint in the Rome copy, clear in Granada:** *Postridie* 54.4, *algore* 59.14, *faxint* 61.4,
  *quingentos* 61.50, *Zamorinus* 61.51, *commeatu* 62.24 (its a still thin). *virium* 54.33 has a damaged r in both; *combussit* 59.23 has a broken ſ in both.
- **Stops confirmed:** *semiermes,* 53.46; *manu,* 54.48; *animus.* 55.26; *affirmat.* 55.38; *contulisset,* 55.18;
  *vbertate,* 55.42; *diuiditur:* 56.12; *inficere.* 58.43; *auertit.* 59.5; *Cananorius,* 59.47; *euersa.* 61.43;
  *pręstabat:* 63.51; *triduum.* 63.41; *paucas,* 65.45; *exactas.* 65.27; *victis;* 68.36.
- ***pręlia,* 58.38 and *Albuquercius,* 62.41:** the Rome copy has a dot in both. Granada shows a tail at the first and only specks
  at the second; the comma there stands with Venice and the sense. So many of the Rome copy's dots prove to be commas (item 3) that its dot alone proves
  little.
- **Accents:** *Cæterùm* 50.21 is confirmed; there is none on *a* at 56.23, 56.30, 57.6, 67.5 and 67.7, on *vero* 67.9, or on
  *quam* at 61.31, 62.6 and 62.27.
- **Stray marks rightly left out** (Granada has none there, or only loose specks): *Virginem* 51.40, *est* 56.3, *spectaculo* 55.48, *Inter* 57.51, *metus* 57.53,
  *velum* 58.17, *Inde* 58.35, *&* 59.13, *reductis* 61.28, *ciens* 61.31, *copiarum* 62.42, *reuo=* 63.10, *extemplo* 63.13, *incendiis* 63.41, *accessu* 60.14.
- **Abbreviations written out:** *&*, *-q.*, the tilde for *m* or *n*.
- **Left out:** running heads (p. 57 prints *LIBEP.*), catchwords, signatures, ornaments, *Libri tertii Finis.*
- ***xa* 68.24** is a bare native word, marked foreign (decided 4). *Iogues*, *Serafinum* and the ships' names are not marked.

## Likely misprints kept in the printed text (for phase 2)

- p. 52.34 *præteriro* (*præterito*, as the three printings); p. 52.42 *duodecjm* (*duodecim*)
- p. 53.22 *Qnam* (*Quam*, as the three printings); the n is clear in the Rome copy, thinly inked in Granada
- p. 55.54 *ttaduceret* (*traduceret*, as the three printings)
- p. 60.51 *co* (*eo*), if item 4 is accepted
- p. 63.4 *lusitani* and *Littus*: capital and small letter the wrong way round
- p. 64.13 *calida tergiuersatione* (*callida*, as Cologne and Antwerp; *calida* is itself a word, so by decided 12 it would get a note)
- p. 65.11 *abundantę* (*abundante*); p. 68.53 *nominę* (*nomine*; the hook is clear in Rome, small in Granada)
- p. 65.10 *Merin*, but *Merim* p. 63.48; p. 65.29 *Zeifaidinus*, but *Zeifadinus* elsewhere (as Cologne and Antwerp here)
- p. 68.43 *cęcidit* (*cecidit*, from *cædo*)
- Punctuation against the sense: p. 50.6 *grassantem. non* (comma in the three printings); p. 56.34 *Regis est. / factus* (clear stop
  in Rome, a speck in Granada, none in the three printings); p. 62.49 *armisque. / erat*; p. 64.20 *venirent, Dein* (full stop
  in the three printings)

## Unverified

- **The Granada copy was used for doubtful places only**, for pp. 49–59 and 61–68. Stops nobody doubted were compared by script with the other
  printings' OCR, and looked at where at least two agreed against us; accents were not compared. The phase 2 proofread should use both copies.
- **p. 60 rests on Granada alone**: there is no second copy to check it against.
- The other printings are cited from OCR, not from their page images. That OCR prints ſ as f, so it is no evidence between the two.
- p. 53.32 *festinè*: Granada has only loose specks over the e. The accent stays with Cologne (Venice has none).
- p. 57.24 *confugere;*: a semicolon in the Rome copy; in Granada it could be a colon, as the three printings have. Kept.
- p. 63.3 *imponitur;*: blotted in Granada, comma in the three printings. Kept.
- Four full stops have a slight tail in Granada: 53.32 *affuit. neque*, 63.27 *miles. de-*, 64.10 *certandum. tertiam*, 65.42
  *extinguere. veruntamen*. All are kept as full stops. The Rome copy has a round stop at 53.32 (not compared closely at the others), and Cologne and Venice a
  full stop at 53.32 and 63.27.
