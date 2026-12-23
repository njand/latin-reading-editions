# Book 2: the printed text, for approval (gate 1)

*Prepared 2026-12-22. All eight items accepted and applied the same day: `text/orig/L2.xml` is the approved text. As prepared: the draft, `data/review/L2-orig.xml`, is built from the read lines as they
stand and passes the TEI check; it does not yet have the corrections of items 1–6. A trial build with all of them
also passes.*

**Eight decisions.** Items 1–6 are 19 small corrections to the read lines, item 7 the sections, item 8 the text itself.
"Accept as recommended" covers all eight.

**What was read.** Florence 1588, pp. 30–48 (archive.org images 41–59, the "Rome copy"): 908 printed lines, 57 margin
letters, one printed paragraph, no marginal notes, no words marked as foreign. Each page was read once on the image.
The readers recorded 397 doubts, most of them routine (abbreviations written out, spacing); nearly all of the 130 about a letter,
a word or a stop were looked at again, zoomed. For this summary I read the whole book for sense, compared its words
by script with the OCR of Cologne 1589, Venice 1589 and Antwerp 1605, and checked about 120 doubtful places, and
most of the 144 full stops before a small letter, on a **second copy of the same edition** (Granada, the PDF you
downloaded). That copy is much more cleanly inked. It shows that several supposed misprints are only blots or worn ink in
the Rome copy, and it is the reason for most of what follows.

All Apply lines are for `works/maffei/data/witnesses/read/L2/`; each was checked to match exactly once, in the line named.
On acceptance the matching notes in the `.doubts.tsv` files should be updated too.

## For your decision

### 1. Eleven misreadings of the Rome copy

The Granada copy shows the right letter or stop in each. **Recommended: accept all.**

| Place | Read line | Granada copy | Other printings (OCR) |
|---|---|---|---|
| p. 35.33 | *cælo præsidio* | *cæſo*: a ſ that lost its hook, the same broken shape as in *ſolo*, p. 31.44 | Cologne *cæſo*, Venice *ceſo*, Antwerp *caſo* |
| p. 35.39 | *interpretatus. one-* | comma | comma in all three |
| p. 35.26 | *tęctisque* | *tectiſq.*, no hook | no hook seen |
| p. 32.13 | *medulla, si* | no stop, a speck | none in Cologne, Venice |
| p. 32.52 | *vnquam. in pedes* | comma | comma in Cologne, Venice |
| p. 40.18 | *appropinquanti, clas-* | no stop, specks | none in all three |
| p. 42.36 | *ę Naramuini* | *è*, no hook | *è* in Venice, Antwerp |
| p. 43.54 | *adirę* | *adire*, no hook (a loose speck below) | not found |
| p. 44.40 | *præteruchi* | *præteruehi*, the eye of the e open | Venice *-uehi*, Cologne *-uchi* |
| p. 46.16 | *nomine. machinarum* | comma | comma in Venice, Antwerp |
| p. 47.50 | *receperat. le-* | comma | comma in all three |

The first two undo changes made in this morning's check of the doubts. Its note that the three printings have no word
before *præsidio* is wrong: all three have it.

**Apply:**
- `n0046.tsv` line 33: `posset, cælo præsidio` → `posset, cæso præsidio`
- `n0046.tsv` line 39: `interpretatus. one=` → `interpretatus, one=`
- `n0046.tsv` line 26: `tamen tęctisque` → `tamen tectisque`
- `n0043.tsv` line 13: `medulla, si torreatur` → `medulla si torreatur`
- `n0043.tsv` line 52: `vnquam. in pedes` → `vnquam, in pedes`
- `n0051.tsv` line 18: `appropinquanti, clas-` → `appropinquanti clas-`
- `n0053.tsv` line 36: `ę Naramuini` → `è Naramuini`
- `n0054.tsv` line 54: `adirę` → `adire`
- `n0055.tsv` line 40: `præteruchi` → `præteruehi`
- `n0057.tsv` line 16: `nomine. machinarum` → `nomine, machinarum`
- `n0058.tsv` line 50: `receperat. le-` → `receperat, le-`

**Decision:** 2026-12-22, Nathan: "Accept as recommended". Applied the same day.

### 2. p. 38.6 *deducta cò militum*: *eò*

Both copies show a letter like c with ink inside its upper curve, most likely an e whose eye is broken. *Cò* is not a
word; Cologne has *eò*. The brief reads a broken letter as the letter it is. **Recommended: *eò*.** The alternative is to
keep *cò* as a misprint; the reading text has *eō* either way.

**Apply:**
- `n0049.tsv` line 6: `deducta cò militum` → `deducta eò militum`

**Decision:** 2026-12-22, Nathan: "Accept as recommended". Applied the same day.

### 3. p. 37.15 *locum ad conferendas manus*: *conserendas*

In the Granada copy the letter is a long ſ: no bar to the right of the stem, while the f of *præfectus* on the same
page has a clear one. The Rome copy is blurred there. *Manus conserere* is the usual phrase for joining battle, though
*manus conferre* also exists. The OCR of all three later printings reads *conferendas*, but it is no
evidence either way: the same OCR writes *fine* for *ſine* and *funt* for *ſunt*. I have not seen those pages. A few specks stand
to the right of the stem in Granada; they do not make a bar. **Recommended: *conserendas*.** This one changes the word in the reading text.

**Apply:**
- `n0048.tsv` line 15: `conferendas manus` → `conserendas manus`

**Decision:** 2026-12-22, Nathan: "Accept as recommended". Applied the same day.

### 4. p. 36.10 *Christianus è Iogue*: the page prints *logue*

In both copies the first letter is a small l, with a serif only at the top left; the I of *Indicæ* in the next
line has serifs on both sides. The sense wants *Iogue* (a yogi), which Venice and Antwerp print; Cologne has *logue*.
**Recommended: *logue* in the printed text**, as a one-letter misprint corrected silently in the reading text (decided 12).

**Apply:**
- `n0047.tsv` line 10: `è Iogue` → `è logue`

**Decision:** 2026-12-22, Nathan: "Accept as recommended". Applied the same day.

### 5. Three stops

- p. 42.25 *Zamorinus per vates*: both copies print a mark after *Zamorinus*; the reader left it out as stray. Venice has a
  comma, Cologne and Antwerp nothing.
- p. 45.6 *pellendos maiore*: both copies print a mark, worn; Venice and Antwerp have a comma.
- p. 43.51 *prælatum, pompa*: both copies print a round full stop, and so do Cologne and Venice. The reader wrote a comma by
  the sense.

**Recommended: print all three as the copies have them** (comma, comma, full stop).

**Apply:**
- `n0053.tsv` line 25: `Zamorinus per vates` → `Zamorinus, per vates`
- `n0056.tsv` line 6: `pellendos maiore` → `pellendos, maiore`
- `n0054.tsv` line 51: `prælatum, pompa` → `prælatum. pompa`

**Decision:** 2026-12-22, Nathan: "Accept as recommended". Applied the same day.

### 6. Two accents

- p. 43.8 *cùrat*: the accent stands over the u in both copies, so it is type, though none belongs there.
- p. 46.49 *à nostris*: the Granada copy has a small stroke over the a and the Rome copy a trace of one; Cologne and Venice
  print *à*.

**Recommended: print both.** The reading text is not affected.

**Apply:**
- `n0054.tsv` line 8: `curat. dein` → `cùrat. dein`
- `n0057.tsv` line 49: `clamor a nostris` → `clamor à nostris`

**Decision:** 2026-12-22, Nathan: "Accept as recommended". Applied the same day.

### 7. The 52 sections

Florence prints book 2 as one paragraph, so every cut after the first is ours. They run from 97 to 282 words, 183 on average
(book 1: about 70 to 375, about 200). I read both sides of each and all fall at turns of the narrative. **Recommended: accept
the 52 as listed below.** Once approved, the numbers are fixed. The doubtful ones:

- **39.22, keep the cut.** *…palmam tulisse martyrii.* | *nec dubium est, quin ex diuini viri præceptis…* The stories of
  Thomas's death end and the Christians of Maffei's own day begin.
- **46.53, keep the cut.** *…intima penitus æstuaria petiere.* | *quinque circiter ab initio belli menses effluxerant.* The
  battle ends with the flight; the count of the war's losses leads into the Zamorin's withdrawal. Cutting later, at
  *Zamorinus infeliciter* (47.5), would leave the losses with the battle.
- **Five sections that could each be two; keep them whole.** None is longer than book 1's longest, and each tells one episode:
  - L2.14: *…ad Mosambicum accessit.* | *Incolæ, prioris anni clade perterriti…* (34.54; 181 + 88 words)
  - L2.17: *…eripi se vehementer optabat.* | *Capralis, cùm è regione Cocini…* (36.7; 101 + 139)
  - L2.34: *…cum suis ipse sibi consuleret.* | *Ab hoc responso, gementibus Lusitanis…* (41.39; 78 + 204). The best
    candidate if you want one more: Sodré's refusal, then his wreck.
  - L2.36: *…odium acriter obstitisset.* | *Eorum adhortationibus animatus…* (42.34; 94 + 156)
  - L2.45: *…aut in flumen detrusi.* | *Zamorinus, vbi aperta vi parum proficere…* (45.53; 114 + 121)

**Apply:** none; the draft has these cuts.

**Decision:** 2026-12-22, Nathan: "Accept as recommended". Applied the same day.

### 8. The printed text

**Recommended: approve it, with items 1–6 as decided** (*approved for now*). Then the corrections go into the read lines, the
19 leaf files and the cuts are gathered into `read/L2.read.tsv`, and `python -m pipeline orig maffei L2` writes
`text/orig/L2.xml`.

**Decision:** 2026-12-22, Nathan: "Accept as recommended". Applied the same day.

## The sections

| Section | Starts | First words | What |
|---|---|---|---|
| L2.0 | p. 30 | *HISTORIARVM INDICARVM* | The book's title |
| L2.1 | p. 30.7 | *PATEFACTA* | Thanksgiving in Lisbon; the church of Belém |
| L2.2 | p. 30.20 | *Et quoniam* | Cabral's fleet of thirteen and the king's orders |
| L2.3 | p. 31.3 | *Capralis litato* | The voyage, the storm, landfall in Brazil, the first Mass and the cross |
| L2.4 | p. 31.26 | *Est autem* | Brazil described: its shape, mountains, climate and rivers |
| L2.5 | p. 31.42 | *Terra partim* | Its soil and its sugar |
| L2.6 | p. 31.53 | *Certis etiam* | Its trees and fruits: copaiba, sapucaia, cashew, pineapple |
| L2.7 | p. 32.24 | *Ex eo* | Its animals: capybara, tapir, agouti, paca, armadillo, jaguar |
| L2.8 | p. 32.44 | *Illud verò* | Opossum, sloth and anteater; the livestock brought in |
| L2.9 | p. 33.16 | *Nullos omnino* | The people: no gods, their looks, their greetings, the couvade |
| L2.10 | p. 33.33 | *Numerandi rationem,* | No letters, food, houses, swimming, endurance |
| L2.11 | p. 33.47 | *Rectè aut* | The dead; prisoners fattened and eaten |
| L2.12 | p. 34.6 | *Sparsis domiciliis* | No laws; their language without F, L, R; the Jesuits' villages |
| L2.13 | p. 34.18 | *Capite damnatos* | Two convicts left; the crossing, the comet; four ships lost with Dias |
| L2.14 | p. 34.36 | *Saluti reliquis* | Twenty days of storm; six ships reach Mozambique, Kilwa, Malindi, Anjediva |
| L2.15 | p. 35.11 | *Ad Calecutum* | Calicut: a treaty, a factory, then the attack on the house |
| L2.16 | p. 35.33 | *Capralis, quamuis* | Cabral's reprisal on Calicut; he sails for Cochin |
| L2.17 | p. 35.50 | *Cocini regnum* | Cochin and its king; Michael the envoy; the treaty with Trimumpara |
| L2.18 | p. 36.21 | *Dum hęc* | Envoys from Quilon and Cannanore; Cannanore described |
| L2.19 | p. 36.42 | *Ab eo* | Cabral's return to Lisbon |
| L2.20 | p. 36.54 | *Eodem anno,* | João da Nova: Conceição, the fight off Cannanore, St Helena; Coelho |
| L2.21 | p. 37.28 | *Interea Emmanuel* | Gama's second voyage: Kilwa tributary, the Mecca ship, Cannanore; the Christians' envoys |
| L2.22 | p. 37.47 | *Is Indiam* | St Thomas's mission: Socotra, Cranganore, Quilon, Coromandel, China |
| L2.23 | p. 38.4 | *Coromandelis caput* | Meliapor and the miracle of the log |
| L2.24 | p. 38.26 | *Verum ab* | The Brahmin who killed his son; the boy speaks |
| L2.25 | p. 38.44 | *Sagamus propenso* | The king converts; Thomas's martyrdom and tomb |
| L2.26 | p. 39.9 | *Hæc ferme* | The sources of the story and the other tradition |
| L2.27 | p. 39.22 | *nec dubium* | The St Thomas Christians and their rites |
| L2.28 | p. 39.40 | *Consilio inter* | Their embassy to Gama and his answer; Sodré left to guard the coast |
| L2.29 | p. 40.6 | *Interea Zamorinus* | The Zamorin presses Trimumpara, who refuses |
| L2.30 | p. 40.17 | *Rebus iam* | Gama beats the Zamorin's fleet; the golden idol |
| L2.31 | p. 40.34 | *Gamma, rebus* | Gama's return to Lisbon; the pyx from Kilwa's tribute |
| L2.32 | p. 40.47 | *At Zamorinus* | The Zamorin's council resolves on war; his army at Ponnani |
| L2.33 | p. 41.13 | *Cuius tantæ* | Panic at Cochin; Trimumpara stands firm; the nobles and two Europeans desert |
| L2.34 | p. 41.30 | *Dum hæc* | Sodré will not fight on land; his wreck at Kuria Muria; Barros's account; the rest of his ships |
| L2.35 | p. 42.7 | *Interea Lusitani,* | Trimumpara keeps the Portuguese and fortifies Cochin |
| L2.36 | p. 42.25 | *Zamorinus per* | The ford at Repelim: the bribed treasurer, the crossing, Naramuinus falls |
| L2.37 | p. 42.50 | *Postridie, tam* | Trimumpara beaten again; he takes refuge on Vypin |
| L2.38 | p. 43.12 | *At Zamorinus,* | The Zamorin burns Cochin; Francisco de Albuquerque restores the king |
| L2.39 | p. 43.34 | *Ab ea* | The first fort and church at Cochin |
| L2.40 | p. 44.3 | *Post hæc,* | Raids and a peace with the Zamorin |
| L2.41 | p. 44.12 | *Eadem fama* | The treaty with Quilon; Zanzibar, Brava and Malindi |
| L2.42 | p. 44.35 | *Cùm terra* | The seized pepper ship breaks the peace; the sources differ |
| L2.43 | p. 45.3 | *Cæterum Zamorinus,* | The Zamorin arms; Pacheco left with three ships; the Albuquerques sail home |
| L2.44 | p. 45.23 | *Post eorum* | The Zamorin's host; Cochin's desertions; Pacheco's defences |
| L2.45 | p. 45.42 | *At Zamorinus,* | The stakes in the ford; assassins, poison, rumours; plague in the Zamorin's camp |
| L2.46 | p. 46.12 | *Iamque susceptæ* | Coje Ali's floating towers; Pacheco's counter-measures |
| L2.47 | p. 46.30 | *Ardentes primum* | The battle in the harbour |
| L2.48 | p. 46.53 | *quinque circiter* | The war's toll; the Zamorin withdraws; the Brahmins' excuses |
| L2.49 | p. 47.17 | *At Lusitanorum,* | Pacheco's praise; thanksgiving; Trimumpara's gratitude |
| L2.50 | p. 47.32 | *Interea multorum* | Soares's fleet; Cranganore burned |
| L2.51 | p. 47.46 | *Per idem* | Tanur; the Arab fleet burned at Pantalayini |
| L2.52 | p. 48.9 | *Inde, relicto* | Soares and Pacheco home; Pacheco honoured |

## Settled without you

No change to the read lines in any of these. "Both copies" means Rome and Granada.

- **Words the draft or another printing has otherwise, confirmed on the page:** *eæ plantę* 32.4; *manticę* 32.46 (plural,
  with *duę*); *viæ laborem* 33.27; *huic, de gentis more* 33.32; *illacque* 34.49 (a c with a blot); *ea de re* 40.17;
  *incurreret* 40.28; *sustulisset* 41.16; *petiit* 43.35; *Barptolemæo* 43.45 (Maffei's form, decided 10); *testimonium* 48.12.
- ***neque* 37.14:** the Rome copy looks like *nequq*; Granada has a clear e.
- ***consertis* 45.43:** ſ in both copies, and it makes sense (boats joined in a long line). Not a misprint.
- ***Brachmanas* 38.27 is not a misprint:** *deficere* takes the accusative of the person failed (*Brachmanas auctoritas,
  sagina deficeret*), and all three printings have it.
- ***publice* 48.15:** no hook under the e in Granada; the hook in the Rome copy is show-through. No stop after
  *aduenienti* either.
- ***ornauitque Regis iussu* 48.17:** the point belongs to the abbreviation *-q.*; the bishop is the subject.
- **Letters that did not ink in the Rome copy**, clear or clearer in Granada: *insulam* 42.6, *regno* 42.17, *Chiriuaipinum*
  43.31, *dimittit* 45.5, *quoad* 45.8, *amplius* 46.19, *Aluarengam* 48.4, *ager* 35.53. Still faint in both, read from the
  space and the sense: *excelsę* 32.6, *numero* 32.24, *citer* 47.6.
- **Stops confirmed:** *dictus:* 30.19; *fluminis,* 35.51; *captis,* 35.41; *armis,* 35.23; *demersæ:* 36.50; *patefecit,*
  37.21; *coguntur.* 39.39; *respondendo,* 40.50; *animum,* 40.52; *respondit,* 42.11; *verò,* 42.19; *Naramuino,* 42.44;
  *vulneribus,* 42.47; *occisique:* 45.51; *formam,* 46.33. *Capti,* 35.30 is unclear in both; the comma stands with Venice.
- **Accents confirmed in both:** *gentèmque* 31.15, *pòst* 35.21, *antequàm* 35.32, *ritè* 39.30, *verò* 42.19, *ipsiùs* 44.43.
- **Stray marks rightly left out:** *pomiferas* 32.21, *Oceano* 36.48, *repentina* 41.46, *repeteret* 43.16, *opere* 43.41,
  *cognomen* 43.43, *perdomandam* 44.3, *calamitas* 47.10.
- **Abbreviations written out:** *&*, *-q.*, the tilde for *m* or *n*, p with a stroke for *per* (38.31).
- **Left out:** running heads (p. 41 prints *SECVNVS*), catchwords, signatures, ornaments, *Libri secundi Finis.*
- **Native names** (*Ananazes*, *Tamendoas*, *mandiocam*, *Iogue*) are inflected or used as Latin, so not marked (decided 4).

## Likely misprints kept in the printed text (for phase 2)

- p. 32.30 *reliquum cinereæ corpus* (the sense wants *cinereum* or *cinereo*; all three printings have *cinereæ*)
- p. 36.10 *logue* (*Iogue*), if item 4 is accepted
- p. 36.18–19 *na-/ue squàmprimum* (*naues quàmprimum*); p. 36.32 *gerendasmerces* (*gerendas merces*)
- p. 43.31 *cæcidit* (*cecidit*, from *cædo*)
- p. 45.3 *institueram acri, dolore* (*institueram, acri dolore*, as the three printings)
- p. 45.11 *namis* (*nam is*)
- p. 46.49 *integrara* (*integrata*, as the three printings). The Rome copy has a clear r. Granada has a heavy blot shaped
  like a t, with a stroke under the next word: a reader's pen or a correction in the press, I cannot tell which.
- Punctuation against the sense: p. 37.31 *Arabici; Persici*; p. 43.51 *prælatum. pompa*, if item 5 is accepted

## Unverified

- **The Granada copy was used for doubtful places only.** Commas, semicolons and colons nobody had doubted were not compared, so
  a few small slips like those in item 1 may remain; the phase 2 proofread should use both copies.
- The other printings are cited from OCR, not from their page images.
- p. 32.30 *sunt. non* and p. 32.54 *prodeat. Victitat*: the stop has a slight tail in Granada and none in Rome; kept as a
  full stop.
- Three more stops have a slight tail in Granada: p. 33.50 *putant. ergo*, p. 38.52 *uerat. in*, p. 42.10 *permitteret. ibi*. All are kept
  as full stops. The Rome copy has a round stop at 38.52 (not compared at the other two), and the OCR of Cologne and Venice
  has a full stop at 42.10, Venice at 38.52, Cologne and Antwerp at 33.50; only Antwerp has a comma, at 42.10.
- p. 36.49 *nè Saraceni* has the accent in the Rome copy only, and p. 46.22 *talium* a mark over the a in both that I cannot
  call an accent. Both are left as read.
