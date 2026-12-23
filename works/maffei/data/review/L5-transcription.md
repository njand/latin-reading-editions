# Book 5: the printed text, for approval (gate 1)

*Prepared 2026-12-22. All eight items accepted and applied the same day: `text/orig/L5.xml` is the approved text. As prepared: the draft, `data/review/L5-orig.xml`, is built from the read lines as they stand, with the section cuts of
item 7, and passes the TEI check; it does not have the corrections of items 1–6. A trial build with all of them also passes.*

**Eight decisions.** Items 1–6 are 31 small corrections to the read lines, item 7 the sections, item 8 the text itself.
"Accept as recommended" covers all eight.

**What was read.** Florence 1588, pp. 89–108 (archive.org images 99–118, the "Rome copy"): no page missing, 949 printed
lines, 60 margin letters in order, one printed paragraph, no marginal notes, no quotation marks („) in the margin, and one word marked as foreign
(*Cabim*, p. 90.29). The readers recorded 599 doubts, most of them routine. For this summary I read the whole book for sense, compared
its words and its stops by script with the OCR of Cologne 1589, Venice 1589 and Antwerp 1605, and checked on the **Granada copy** of the
same edition the full stops before a small letter (192), nearly all of the 165 words read with an accent or a hooked e, the 159 words with *ii* or *ij*,
and about 130 other doubtful places. As in books 2–4, the Rome copy often loses the tail of a comma or gains a mark.

Places are given as page and row of the read file. All Apply lines are for `works/maffei/data/witnesses/read/L5/`; each was
checked to match exactly once, in the line named. On acceptance the matching notes in the `.doubts.tsv` files should be
updated too.

## For your decision

### 1. Eight misread letters

The Granada copy shows the right letter in each. **Recommended: accept all.**

| Place | Read line | Granada copy | Other printings (OCR) |
|---|---|---|---|
| p. 90.46 | *cò aduenisse* | *eò*, a clean e | *eò* in all three |
| p. 96.16 | *demigrarę* | *demigrare*, no hook | not compared for hooks |
| p. 99.19 | *ii, conspecto* | *ij* | not compared |
| p. 99.44 | *Moluccensium* | *Molucenſium*, one c, as on p. 100.33 | one c in all three |
| p. 100.4 | *folijs* | *foliis* | not compared |
| p. 100.13 | *ad marę* | *mare*, no hook | not compared |
| p. 102.27 | *breni* | *breui* | *breui* in all three |
| p. 104.40 | *mętu* | *metu*, no hook | not compared |

**Apply:**
- `n0100.tsv` line 46: `tenerentur, cò aduenisse` → `tenerentur, eò aduenisse`
- `n0106.tsv` line 16: `demigrarę iussi` → `demigrare iussi`
- `n0109.tsv` line 19: `caperent. ii, conspecto` → `caperent. ij, conspecto`
- `n0109.tsv` line 44: `Moluccensium` → `Molucensium`
- `n0110.tsv` line 4: `et folijs lauro` → `et foliis lauro`
- `n0110.tsv` line 13: `ad marę` → `ad mare`
- `n0112.tsv` line 27: `breni surrexit` → `breui surrexit`
- `n0114.tsv` line 40: `Rex mętu` → `Rex metu`

**Decision:** 2026-12-22, Nathan: "Accept all". Applied the same day.

### 2. Eighteen misread stops

The Granada copy shows the stop given in each. **Recommended: accept all.**

| Place | Read line | Granada copy | Other printings (OCR) |
|---|---|---|---|
| p. 93.50 | *colligeret. bellumque* | comma, its tail broken off from the dot | comma in Cologne, Venice |
| p. 94.27 | *fortitudine ac* | a small comma; only a trace in the Rome copy | comma in all three |
| p. 95.5 | *nauabat; quod* | colon | colon in Cologne, Venice |
| p. 98.18 | *solebat; in* | comma | comma in all three |
| p. 99.9 | *posuit; dein* | full stop | full stop in all three |
| p. 99.10 | *reuertit; atque* | colon | colon in all three |
| p. 99.25 | *inuadunt: qua* | full stop | full stop in Cologne, Antwerp |
| p. 100.6 | *enascitur; / annuas* | colon, the lower dot a little pointed | colon in all three |
| p. 100.24 | *victitant; sagum* | colon | colon in all three |
| p. 100.40 | *reliquit, Be-* | full stop | full stop in all three |
| p. 102.11 | *possent; et* | colon, with specks round it; the Rome copy looks like a semicolon | colon in Cologne, Venice |
| p. 102.36 | *existimauit: / Princeps* | full stop | full stop in all three |
| p. 103.25 | *conscriptæ. quarum* | comma; a dot in the Rome copy | comma in Antwerp, full stop in Cologne, Venice |
| p. 103.47 | *Georgius; et* | comma | comma in all three |
| p. 104.43 | *tenerentur; et* | comma | comma in all three |
| p. 105.22 | *adiit, / Siquidem* | full stop | full stop in Venice, Antwerp |
| p. 105.33 | *vertere, Neque* | full stop | full stop in all three |
| p. 107.3 | *gestas. consentiens* | comma | comma in all three |

**Apply:**
- `n0103.tsv` line 50: `colligeret. bellumque` → `colligeret, bellumque`
- `n0104.tsv` line 27: `fortitudine ac` → `fortitudine, ac`
- `n0105.tsv` line 5: `nauabat; quod` → `nauabat: quod`
- `n0108.tsv` line 18: `solebat; in` → `solebat, in`
- `n0109.tsv` line 9: `posuit; dein` → `posuit. dein`
- `n0109.tsv` line 10: `reuertit; atque` → `reuertit: atque`
- `n0109.tsv` line 25: `inuadunt: qua` → `inuadunt. qua`
- `n0110.tsv` line 6: `enascitur;` → `enascitur:`
- `n0110.tsv` line 24: `victitant; sagum` → `victitant: sagum`
- `n0110.tsv` line 40: `reliquit, Be-` → `reliquit. Be-`
- `n0112.tsv` line 11: `possent; et` → `possent: et`
- `n0112.tsv` line 36: `existimauit:` → `existimauit.`
- `n0113.tsv` line 25: `conscriptæ. quarum` → `conscriptæ, quarum`
- `n0113.tsv` line 47: `Georgius; et` → `Georgius, et`
- `n0114.tsv` line 43: `tenerentur; et` → `tenerentur, et`
- `n0115.tsv` line 22: `adiit,` → `adiit.`
- `n0115.tsv` line 33: `vertere, Neque` → `vertere. Neque`
- `n0117.tsv` line 3: `gestas. consentiens` → `gestas, consentiens`

**Decision:** 2026-12-22, Nathan: "Accept all". Applied the same day.

### 3. p. 100.22 *ad bulli-/ca studia*: *belli-*

The second letter is broken in both copies. In the Rome copy it looks like a u. In Granada it is the round left side of an e with
the middle of its bar missing. *Bullica* is no word, and all three printings have *bellica*. This is like *cò* for *eò* in
book 3 (item 4). **Recommended: *belli-*.**

**Apply:**
- `n0110.tsv` line 22: `ad bulli-` → `ad belli-`

**Decision:** 2026-12-22, Nathan: "Accept all". Applied the same day.

### 4. p. 93.3 *Magnus, Malacensium* and p. 100.39 *Lusitanos, pe-*: no comma

Granada has no comma at either place, nor has any of the three printings, and the sense wants none. The Rome copy has a mark at each: at
93.3 a long stroke, paler and lower than the page's commas; at 100.39 a grey smudge at the foot of the s. **Recommended: leave
both out**, as stains or ink from another page. The alternative at 93.3 is to keep the comma, taking it as one that did not ink in Granada.

**Apply:**
- `n0103.tsv` line 3: `Magnus, Malacensium` → `Magnus Malacensium`
- `n0110.tsv` line 39: `Lusitanos, pe-` → `Lusitanos pe-`

**Decision:** 2026-12-22, Nathan: "Accept all". Applied the same day.

### 5. p. 90.53 *innata fallacia per speciem*: print the dot

Both copies have a dot after *fallacia*, a little above the foot of the line, so it is type and not a speck. The reader left it out
because the sense wants no full stop. The three printings have a comma. The same high dot stands after *Indico more* (91.53), also in
both copies, and there the reader kept it. **Recommended: print a full stop here too**; the reading text can have a comma. The
alternative is a comma, taking the dot for one that lost its tail.

One place I would leave as it is: **p. 93.49 *Alodinus, diuerso***. In both copies a broken upright row of dots, something like a
semicolon, stands between the s and the comma. It is not in line with the type, and all three printings have a plain comma. **Keep the comma alone.**

**Apply:**
- `n0100.tsv` line 53: `fallacia per` → `fallacia. per`

**Decision:** 2026-12-22, Nathan: "Accept all". Applied the same day.

### 6. p. 107.42 *è vicinis*: *ê*

The accent has a peak in both copies: a clear circumflex in Granada, and in the Rome copy a grave with a thin stroke joined to its left. The other
accents I checked on *e* in this book are plain graves. **Recommended: print *ê***, as you did *pàtrem* in book 3, since the mark is
in both copies. The alternative is to keep *è*, taking the thin stroke for damage. The reading text is the same either way.

**Apply:**
- `n0117.tsv` line 42: `è vicinis` → `ê vicinis`

**Decision:** 2026-12-22, Nathan: "Accept all". Applied the same day.

### 7. The 63 sections

Florence prints book 5 as one paragraph, so every cut after the first is ours. There was no list of cuts for this book; the one
below is my proposal. The sections run from 95 to 233 words, 158 on average, and begin at turns of the narrative. **Recommended: accept
the 63 as listed below.** Once approved, the numbers are fixed. The doubtful ones:

- **95.44 and 103.49, keep the cuts** at *ibique magna* and *in ea vrbe*. Both begin with a small letter, after a full stop; each opens a new story
  (the captives of Cambay, Ninachetus).
- **106.51, keep whole** (233 words). A cut at *Ac demum redeunti* (107.15) would leave the gifts to the Shah as a section of 91 words.
- **98.29, keep whole** (230 words). A cut at *Arbor, ad pyri* (98.38) would leave Abreu's voyage with 88 words.
- **96.21, keep whole** (226 words). A cut at *Atque eo casu* (96.30) would split the siege of Benastarim.
- **97.36, 105.8 and 108.4, keep the cuts** (97, 98 and 95 words): Quitirius's end, Abdala's death and the new governor each stand alone.

**Apply:** `L5-sections.tsv` holds the list (page, row, first words, what); the draft has all 63 cuts. Two rows (91.35, 96.9) give only *Ma-*, because
the first word is divided at the end of the line.

**Decision:** 2026-12-22, Nathan: "Accept all". Applied the same day.

### 8. The printed text

**Recommended: approve it, with items 1–7 as decided** (*approved for now*). Then the corrections go into the read lines, the 20
page files and the cuts are gathered into `read/L5.read.tsv`, and `python -m pipeline orig maffei L5` writes `text/orig/L5.xml`.

**Decision:** 2026-12-22, Nathan: "Accept all". Applied the same day.

## The sections

| Section | Starts | First words | What |
|---|---|---|---|
| L5.0 | p. 89 | *HISTORIARVM INDICARVM* | The book's title |
| L5.1 | p. 89.7 | *RECEPTA vrbe* | (printed paragraph) After the recovery of Goa: Albuquerque's many cares |
| L5.2 | p. 89.28 | *Porrò ad* | The envoys answered; Socotra's fort to be razed |
| L5.3 | p. 90.3 | *Reliqua erat* | Orders for Arabia; contrary winds turn the fleet to Malacca |
| L5.4 | p. 90.19 | *Qua in* | Naodabegua, the man who did not bleed, and his armlet |
| L5.5 | p. 90.34 | *Ad eum* | Mamudius arms; the rolling hall for the wedding; Albuquerque calms the merchants and demands the captives |
| L5.6 | p. 90.52 | *Postridie Mamudius,* | Mamudius plays for time; Albuquerque decides on force |
| L5.7 | p. 91.17 | *Nec mora.* | Fire set to the city; the captives given up; Albuquerque's terms of peace |
| L5.8 | p. 91.35 | *Mamudius, tam* | The king's council; the young men carry it for war |
| L5.9 | p. 91.49 | *Malaca vrbs,* | Malacca described; its defences |
| L5.10 | p. 92.10 | *Vtimutis Raia,* | Utimutis makes his own peace; the bridge as the key to the city |
| L5.11 | p. 92.21 | *Vt igitur* | St James's day: the attack in two bodies; Lima against the king's elephants |
| L5.12 | p. 92.42 | *Mamudius, periculo* | Mamudius wounded; the bridge taken, then given up; the fires |
| L5.13 | p. 93.3 | *Magnus, Malacensium* | The losses; Mamudius's traps; the armoured junk brought up to the bridge; the danger of the mined road |
| L5.14 | p. 93.25 | *Sed plane* | The trap betrayed; the mosque and the bridge taken; the bridge fortified; the palace found empty |
| L5.15 | p. 93.46 | *Mamudius quippe,* | The end of Mamudius and flight of Alodinus; Malacca sacked |
| L5.16 | p. 94.7 | *Inde ad* | Malacca set in order: trade, church, fort, magistrates |
| L5.17 | p. 94.19 | *Ad hæc,* | Siam and other kingdoms; Abreu sent to the Moluccas; Utimutis and his son beheaded |
| L5.18 | p. 94.36 | *Per eosdem* | Idalcan's captains besiege Goa; Benastarim; famine and the deserters |
| L5.19 | p. 94.51 | *Atque hoc* | Machado, a Christian in secret; his two sons |
| L5.20 | p. 95.14 | *Ibi sese* | Machado's appeal to the deserters; he enters Goa; the besieged take heart |
| L5.21 | p. 95.32 | *Et Albuquercius,* | Albuquerque leaves Malacca; the shipwreck off Sumatra |
| L5.22 | p. 95.44 | *ibique magna* | The captives of Cambay; Laurerius and his girdle |
| L5.23 | p. 96.9 | *Magna Cocini* | The mixed households of Cochin put in order |
| L5.24 | p. 96.21 | *Ab horum* | The siege of Benastarim; the cannonball given to Our Lady; the surrender; the deserters' punishment |
| L5.25 | p. 96.43 | *Tum in* | Thanksgiving; peace with the Zamorin, the Maldives and Idalcan |
| L5.26 | p. 96.54 | *Earundem rerum* | The king of Abyssinia sends Matthew with a relic of the Cross; the Congo princes sent to Rome |
| L5.27 | p. 97.19 | *Sub idem* | Malacca: the rising of Quitirius; the captive who would not fire |
| L5.28 | p. 97.36 | *At Quitirius,* | Quitirius and Lacsamana driven out |
| L5.29 | p. 97.46 | *Ea depulsa* | Onuzius of Java brings a great fleet and is beaten |
| L5.30 | p. 98.11 | *Cæterum, contra* | Maxelizius's plot; Persona, dying, saves the fort of Malacca |
| L5.31 | p. 98.29 | *Et ex* | Abreu reaches Amboina and Banda; the nutmeg tree |
| L5.32 | p. 98.51 | *Insula tota,* | Banda and its people; Abreu's treaty and his death |
| L5.33 | p. 99.12 | *Longe diuersum* | Serrano wrecked on the Lucopinas; the pirates outwitted |
| L5.34 | p. 99.30 | *Erant Rucutellanis* | War with Veranula; Tidore and Ternate both want the Portuguese; Serrano at Ternate |
| L5.35 | p. 99.47 | *Sunt autem,* | The Moluccas; the clove tree |
| L5.36 | p. 100.14 | *Sed præcipua* | The volcano of Ternate; the people; sago and palm wine |
| L5.37 | p. 100.27 | *Ipsas insulas,* | The islands once under the sea; the character of their people |
| L5.38 | p. 100.36 | *Dum explorantur,* | Albuquerque sets out again for Arabia; Aden described; Amirianus gains time |
| L5.39 | p. 101.6 | *Simul Amirianus* | Amirianus's protest; the assault on Aden fails; the fleet aground |
| L5.40 | p. 101.23 | *Ex eo* | Wintering at Kamaran; the cross in the sky; Albuquerque's prayer |
| L5.41 | p. 101.44 | *Per eosdem* | The sickness; the corpse that would not stay buried |
| L5.42 | p. 102.7 | *Inde, transacta* | Mehun, Aden again, and by Diu and Chaul back to Goa |
| L5.43 | p. 102.19 | *Eodem tempore* | The new Zamorin; a fort at Calicut |
| L5.44 | p. 102.31 | *Hoc tam* | Leo X; the embassy of Tristão da Cunha to Rome |
| L5.45 | p. 102.43 | *Accessit è* | The panther, the elephant and the drowned rhinoceros |
| L5.46 | p. 103.5 | *Inter hæc,* | The Abyssinian envoys at Lisbon; the relic of the Cross |
| L5.47 | p. 103.23 | *Post hæc,* | The letters of Helena and David; Manuel's answer |
| L5.48 | p. 103.33 | *Dum in* | Georgius Albuquercius rescues the king of Pacem |
| L5.49 | p. 103.49 | *in ea* | Ninachetus to give way to Abdala of Kampar |
| L5.50 | p. 104.7 | *Proficiscenti Malacam* | Botelho sent for Abdala; the narrow river |
| L5.51 | p. 104.23 | *Neque inanis* | The king of Lingga draws out to fight |
| L5.52 | p. 104.36 | *Tum, ex* | The king's ship and his fleet taken |
| L5.53 | p. 104.47 | *Et Abdala,* | Ninachetus burns himself alive |
| L5.54 | p. 105.8 | *Verum, ne* | Abdala unjustly put to death; trade falls off |
| L5.55 | p. 105.17 | *Ob id* | Botelho reopens trade, and beats Alodinus's galleys |
| L5.56 | p. 105.34 | *Huius pugnæ* | Dealings with Cambay, Idalcan and Narsinga; Hormuz: Atar dead, Zeifadinus poisoned, Torus king |
| L5.57 | p. 106.5 | *Ex ijs,* | Hamedes the real master of Hormuz |
| L5.58 | p. 106.23 | *Hisce rebus* | Albuquerque comes to Hormuz; his demands; Hamedes killed |
| L5.59 | p. 106.41 | *Hamede interempto,* | Hamedes dead; the fort built; the blinded princes sent to Goa |
| L5.60 | p. 106.51 | *Inter hæc,* | The Shah's envoy received; the gifts sent back |
| L5.61 | p. 107.25 | *Dimissa legatione,* | Albuquerque's last voyage and death |
| L5.62 | p. 107.35 | *Facinora duo* | His two great plans: the Nile and Mecca; his funeral and tomb |
| L5.63 | p. 108.4 | *Paulo ante* | Lopo Soares governor; an embassy to China |

## Settled without you

No change to the read lines in any of these. "Both copies" means Rome and Granada.

- **Words another printing has otherwise, confirmed in Granada:** *instituat* 91.25 and *Ex ijs* 106.5 (Cologne *instituit*, *Et*); *gloriabantur* 92.4 (Cologne
  and Antwerp *gloriabatur*); *magistratum exercenti* 104.5 (*Præturam* in all three; see below); *Eæ* 100.34, 105.28 and *eæ* 104.43 (the OCR of others often has *Ex*);
  *Vasæo* 103.12.
- **ſ or f, confirmed in Granada:** *fit* 89.31, *fama* 94.26, *Boleifi* 99.35, *sit* 101.8, *fine* 101.41, *affuturam* 105.6, *Zeifadinum* 105.52, *Mudofar* 106.6, *fano* 107.43.
- **Words faint or doubtful in the Rome copy, clear in Granada:** *rediit* 93.6, *ineundæ* 94.24, *non modo* 95.24, *Almansori* 99.35, *eo* 99.6, 99.40, *loco* 102.12,
  *ausus* 104.6, *circunsessum* 104.13, *cepisset* 95.6.
- ***demersit* 95.40:** the second letter is blotted in both copies, an e with what looks like the dot of an i above it. Kept, with Venice and Antwerp.
- **Hooked e, confirmed in Granada** wherever I could see the letter, except the three of item 1; among them *vęsano* 95.6, *amęnitate* 98.46, *pęninsulę* 100.47, *ęque* 107.33.
- **Accents confirmed:** *Porrò* 89.28, *porrò* 91.21, *quòd* 90.51, 94.3, *testatò* 101.43, and the *à*, *è*, *ò* that stand alone, except 107.42 (item 6).
- **Stops confirmed:** *venti.* 90.12; *corruit;* 90.24; *receperit;* 91.7; *haberet:* 92.17; *diffugerant;* 94.9; *tenebatur.* 94.13; *fluctibus;* 95.40; *fuere;* 97.6;
  *Ita,* 98.9; *fecit:* 99.8; *moriturus;* 99.16; *se, polliceri* 99.27; *primum;* 100.44; *rem,* 101.42; *coniecit;* 103.9; *adiungere;* 103.30; *alloqui;* 104.4; *fuere;* 106.41.
- **Full stops with a slight tail in Granada, kept:** 94.43 *verterant*, 94.52 *fertur*, 95.54 *potuit*, 100.11 *fistulosa*, 100.50 *incussit*. The Rome copy has a round dot at
  all five, and Venice a full stop. 101.14 *est*, 101.40 *sublatus* and 101.48 *cæpti* have specks above the dot in Granada; Cologne and Venice have a full stop.
- **Stray marks rightly left out** (Granada has none there, or only loose specks): *cuperet* 91.3, *natura* 93.53, *clam* 98.17, *agriculturam* 99.3, *illata* 99.4, *autem* 100.3, *pernicitatis* 102.44,
  *numismata* 103.16, *Georgius* 103.39, *nomine* 106.3, *adstante* 107.12, *Fernandus* 107.15. At *succo* 101.45 Granada has a thin stroke between the letters, not an accent.
- **Page ends:** no catchword was read as text; every page runs on to the next. Pages 105–107 have 49 lines, not 50. All of p. 108 was read in Granada and agrees with the read lines.
- **Abbreviations written out:** *&*, *-q.*, the tilde for *m* or *n*.
- **Left out:** running heads, catchwords, signatures, ornaments, *Libri quinti Finis.*
- ***Cabim* 90.29** is a bare native word, marked foreign (decided 4) with the code `und`, since Maffei names no language. *caracoram*, *sagum*, *tuacam*, *Lanciaras* are inflected as Latin and are not marked.

## Likely misprints kept in the printed text (for phase 2)

- p. 95.40 *multj* (*multi*), clear in Granada; p. 95.6 *vęsano* (*vesano*)
- p. 100.13 *aluco* (*alueo*, as Venice): a clear c in Granada, against a clear e in *alueo* 104.18
- p. 100.17 *amphiteatri* (*amphitheatri*; Cologne and Venice print it the same way)
- æ for œ: *cæpta* 91.47, 94.48, *fædo* 93.24, *fæde* 94.50, 97.46, *cæpti* 96.23, 101.48, *cæptis* 103.28, *cæptum* 106.31; and *amęnitate* 98.46, *inamænus* 101.26
- Punctuation against the sense: p. 91.53 *Indico more. lignea* (comma in Venice, nothing in Cologne and Antwerp); p. 90.53 *fallacia. per*, if item 5 is accepted; p. 93.16 *impositus. / et*
  (a full stop in Granada, Cologne and Venice too); p. 99.27 *ac se, polliceri*

## For the record: *magistratum* or *Præturam*

At p. 104.5 both copies of Florence have *veneficia ac scelera magistratum exercenti*, and *magistratum* comes again in the next line. Cologne 1589 (canvas 112) has
*Præturam exercenti*, seen on its page. **In Venice 1589 (canvas 234) *Præturam* is printed on a small slip of paper pasted over the line**: its edges show all round
the word in the scan. What lies under it cannot be seen; Venice otherwise follows Florence, so probably *magistratum*. Antwerp 1605 has *præturam* (OCR).

So two printers in 1589 made the same change, one of them after the sheet was printed. That points to a correction that reached both, possibly from Maffei
himself, but I have found nothing that says so: no list of errata turned up in a search of the OCR of the four printings. It is the only change of wording in books 1–9 that a script found Venice to share. The printed text keeps *magistratum*, as
Florence prints it. **Phase 2 must decide** whether the reading text keeps it with a note or takes *Præturam*. **No decision needed now.**

*Gloriabatur* (92.4, Cologne and Antwerp, OCR) for *gloriabantur* is a small difference of the usual kind. Both are now in `data/calibration/collation-1588-1589.md`.

## Unverified

- **The Granada copy was used for doubtful places only.** Commas, semicolons and colons nobody doubted were compared by script with the other printings'
  OCR, and looked at where at least two disagreed with us. Words read without an accent, and *æ* read without a hook, were not checked for a missed one. The phase 2
  proofread should use both copies.
- The other printings are cited from OCR, not from their page images, except *Præturam* (seen in Cologne and Venice). That OCR often prints ſ as f, so it is no evidence between the two.
- p. 102.42 *contexta;*: the lower dot has a slight tail in both copies, but the three printings have a colon. Kept as a semicolon.
- p. 97.51 *præpollens.* and p. 102.23 *firmauit;*: smudged in Granada. Kept, with Venice and Antwerp at the first and all three at the second.
- Whether the peaked accent of item 6 was cast so or is a damaged grave.
