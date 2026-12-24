# Book 15: the printed text, for approval (gate 1)

*Prepared 2026-12-23. All items accepted and applied the same day: `text/orig/L15.xml` is the approved text. As prepared: The draft, `data/review/L15-orig.xml`, is built from the read lines as they stand, with the section cuts of item 4,
and passes the TEI check. It does not have the corrections of items 1 and 2. A trial build with them also passes.*

**Five decisions.** Item 1 is eleven corrections to the read lines, item 2 three places where the two copies of Florence print different type, item 3 a misprint corrected in ink and the three numerals,
item 4 the sections, item 5 the text itself. "Accept as recommended" covers all five.

**What was read.** Florence 1588, pp. 294–311 (archive.org images 303–320, the "Rome copy"): 18 pages, 881 printed
lines, 54 margin letters, one printed paragraph, no „ in the margin, no marginal notes, no word marked as foreign.
The readers recorded 599 notes and doubts, most of them routine. For this summary I read the whole book for sense, compared its
words and its stops by script with the OCR of Cologne 1589, Venice 1589 and Antwerp 1605, and went through all 18 pages by eye once in the
**Granada copy**. I then looked at about 80 enlarged crops of the doubtful places, nearly all of them in both copies.

Places are given as page and row of the read file. All Apply lines are for `works/maffei/data/witnesses/read/L15/`; each was checked to match exactly once, in the line named. On acceptance the matching notes in the `.doubts.tsv`
files should be updated too.

## For your decision

### 1. Eleven corrections to the read lines

**Recommended: accept all eleven.** Nine are stops, one is a hook, one an accent.

| Place | Read line | Granada copy | Rome copy | Other printings (OCR) |
|---|---|---|---|---|
| p. 298.31 | *męnsis* | specks under the *e*, and the same under the letters beside it; no hook | a short stroke down from the *e*, without the curl of a real hook | *mensis* |
| p. 300.16 | *interueniunt; palam* | two round dots, among print from the other side | the lower dot has a short tail | colon in Cologne and Venice, comma in Antwerp |
| p. 300.47 | *alloquium: horum* | one heavy dot, a little ragged below; nothing above it | a heavy dot with a paler one above | full stop in Cologne and Antwerp; a full stop by the script in Venice too |
| p. 300.52 | *euolarent; sed* | two dots, a loose speck under the lower | two dots, the lower one a little long | colon in all three |
| p. 302.55 | *quadringentos; Vasæus* | a colon: two clean round dots | the lower dot has a short tail | colon in Cologne and Venice, comma in Antwerp |
| p. 304.11 | *cineris pumicumque* | a clear comma | a dot, which the reader took for a speck | comma in Venice, nothing in Cologne and Antwerp |
| p. 305.42 | *acceptus; quo* | a heavy comma; only specks above it | a heavy comma with a pale dot above | comma in all three |
| p. 306.54 | *visæ, et* | a round full stop | a dot with a trace of a tail, on a line with ink from the other side under it | full stop in all three |
| p. 309.25 | *tàm* | *tam*: nothing over the *a* | a small dark mark over the *a* | *tam* in all three |
| p. 309.48 | *integrum. solidumque* | a clear comma | a dot; no tail seen | comma in all three |
| p. 309.53 | *excipitur. et* | a dot with a broken tail under it | a faint dot | comma in all three |

- **The colons** (300.16, 300.52, 302.55) have the shape you accepted in book 13: two dots of one size, the upper level with the top of the small letters.
- ***mensis*:** the real hooks in both copies (*conditę* 303.41, *redditę* 303.42) curl to the right below the letter. This mark does not, and the word never has *æ*.
- ***integrum,* and *excipitur,*:** the sense wants commas too (*non modo integrum, solidumque, … inueniunt, sed etiam*). At 309.48 the two copies might print different type, but a comma whose tail failed to print in Rome explains it as well.
- ***cineris, pumicumque*:** against the sense, but plain in Granada, and Rome has something there as well.
- **The least certain are *alloquium.* 300.47**, which could be a comma in Granada or a colon in Rome, ***tam* 309.25**, where Rome's mark does look like an accent, **and *excipitur,* 309.53.**

**Apply:**
- `n0307.tsv` line 31: `męnsis` → `mensis`
- `n0309.tsv` line 16: `ueniunt; palam` → `ueniunt: palam`
- `n0309.tsv` line 47: `alloquium:` → `alloquium.`
- `n0309.tsv` line 52: `euolarent; sed` → `euolarent: sed`
- `n0311.tsv` line 55: `quadringentos; Vasæus` → `quadringentos: Vasæus`
- `n0313.tsv` line 11: `cineris pumicumque` → `cineris, pumicumque`
- `n0314.tsv` line 42: `acceptus;` → `acceptus,`
- `n0315.tsv` line 54: `visæ, et` → `visæ. et`
- `n0318.tsv` line 25: `tàm` → `tam`
- `n0318.tsv` line 48: `integrum. solidumque` → `integrum, solidumque`
- `n0318.tsv` line 53: `excipitur. et` → `excipitur, et`

**Decision:** 2026-12-23, Nathan: "Accept all three" (books 15, 16, the dedication). Applied the same day.

### 2. Three places where the two copies print different type

Something was changed here while the sheets were being printed, as in books 8, 9 and 12.

| Place | Rome copy (read line) | Granada copy | Other printings (OCR) | Recommended |
|---|---|---|---|---|
| p. 308.43 | *etiam num* | *etiamtum* | *etiamtum* in Cologne and Venice, *etiam tum* in Antwerp | Granada |
| p. 296.43 | *medullis, eius* | *medullis: eius* | colon in all three | Granada |
| p. 297.26 | *Ioannes Rex* | *Ioannes. Rex* | full stop in Venice, nothing in Cologne and Antwerp | keep Rome |

- ***teterrimo etiamtum carcere tenerentur* 308.43** is the only difference of wording between the two copies that I found in this book. Both words are Maffei's: *etiamtum* 301.10 and 311.50 in this book, *etiamnum* also of the past in
  book 8 (160.11, 168.44). So both make sense. Which one is the correction cannot be told from these two copies, but all three later printings have *tum*. The alternative is to keep *etiam num*, as the copy the text is read from has it, and note the other; the reading text would then differ.
- ***medullis:* 296.43:** a new clause begins there (*eius rei Deum et conscientiam testes inuocat*), as at *Mecam. ibi* in book 12.
- ***Ioannes Rex* 297.26:** the stop in Granada cuts the king's name in two.

**Apply:**
- `n0305.tsv` line 43: `medullis, eius` → `medullis: eius`
- `n0317.tsv` line 43: `etiam num` → `etiamtum`

**Decision:** 2026-12-23, Nathan: "Accept all three" (books 15, 16, the dedication). Applied the same day.

### 3. A misprint corrected in ink, and the numerals: no change

- **p. 305.16 *Amangustiano*:** a slanting stroke of ink runs through the long *ſ*, **in Rome and in Granada alike**, to make *Amangutiano*. That is the form of all three other printings here, and of Florence elsewhere (*Amangutij* 311.42, *Amangutianorum* in book 14).
  It is the same case as *habebatur* and *seditisos* in book 12: the ink was probably put in before the books were sold, but two copies do not prove it. **Recommended: the printed text keeps *Amangustiano*, as the type has it; the reading text will have the corrected name.**
- **The numerals.** The printer sets all three days in letters of the same small height. *IV.* 309.36 and *XV.* 311.33 are small capitals, spaced (the *I* has serifs and no dot), and are written as capitals, like *XIV.* in book 13. *xv. Kal. Maij* 307.21 is set close, like
  *xiij.* 305.32 and *iij.* 297.28, and nothing in *x* or *v* tells a small capital from a small letter. **Recommended: leave all three as read.** If you want the days alike, 307.21 becomes *XV.*

**Apply:** nothing changes in the read lines. (For the alternatives: `n0314.tsv` line 16, *Amangustiano* to *Amangutiano*; `n0316.tsv` line 21, *xv. Kal.* to *XV. Kal.*)

**Decision:** 2026-12-23, Nathan: "Accept all three" (books 15, 16, the dedication). Applied the same day.

### 4. The 80 sections

Florence prints book 15 as one paragraph, so every cut after the first is ours. There was no list of cuts for this book; the one
below is my proposal. The sections run from 63 to 256 words, 116 on average. Every one begins with a capital after a full stop, but for one after a question mark (308.46 *Deinde, vt*). **Recommended: accept the
80 as listed below.** Once approved, the numbers are fixed. The doubtful ones:

- **310.50 *Hoc maxime*, keep whole** (256 words, the longest): the body on view and the people's praise. There is no capital after a stop inside it. It could be cut at a small letter, 311.4 *in eo sacello*.
- **309.52 *Inde Malacam*, keep whole** (224 words): from the arrival at Malacca to the opening of the second grave. No capital after a stop inside it either.
- **305.14 *At Xauerius*, keep whole** (222 words): Xavier leaves Japan, and the later story of the king of Bungo. It could be cut at 305.18 *Rex erat*, which leaves about 35 words before it.
- **302.48 *Tum illis*, keep whole** (190 words): the mission in the Congo and its failure. It could be cut at 303.10 *Accessit ad*, which leaves about 45 words after it.
- **297.5 *Aduersus hæc*, keep whole** (172 words): it could be cut at 297.12 *Decem ferme*, with about 65 words before it.
- **311.36 *Sub hæc*, keep whole** (172 words): it could be cut at 311.41 *Ingens dudum*, with about 50 words before it.
- **306.51 *Obnitente*, keep** (63 words, the shortest): Pereira named envoy, between the healing of the sick brother and Xavier's orders to the fathers.
- **300.11 *Inter cætera* and 300.18 *Non eadem*:** two sections of 73 and 75 words for the rescue of the body; together they would have 148.
- **Eight more have 69 to 77 words** (295.31, 298.6, 298.12, 299.47, 300.26, 300.52, 306.20, 306.45), **and 308.12 and 309.24 have 73**: each is a step of its own in the story.

**Apply:** `L15-sections.tsv` holds the list (page, row, first words, what); the draft has all 80 cuts. Some rows give only
part of the opening word, because the line ends there (294.22 *Pau-*, 295.22 *Simili-*, 308.33 *Huic pa-*, 309.10 *Sina lem-*, 311.23 *Inte-*).
The first line of the book already has its paragraph mark (`par`), so nothing is to be added there.

**Decision:** 2026-12-23, Nathan: "Accept all three" (books 15, 16, the dedication). Applied the same day.

### 5. The printed text

**Recommended: approve it, with items 1–4 as decided** (*approved for now*). Then the corrections go into the read lines, the 18
page files and the cuts are gathered into `read/L15.read.tsv`, and `python -m pipeline orig maffei L15` writes `text/orig/L15.xml`.

**Decision:** 2026-12-23, Nathan: "Accept all three" (books 15, 16, the dedication). Applied the same day.

## The sections

| Section | Starts | First words | What |
|---|---|---|---|
| L15.0 | p. 294 | *HISTORIARVM INDICARVM* | The book's title, with *LIB. QVINTVSDECIMVS.* as printed |
| L15.1 | p. 294.7 | *TALIS viri* | (printed paragraph) The king of Tanor, near Calicut, is secretly baptized |
| L15.2 | p. 294.22 | *Paulo post,* | His wife and two nobles follow; he hides his faith and writes to Goa asking to come |
| L15.3 | p. 294.35 | *Eiusmodi litteris* | Joy at Goa; the governor calls a council |
| L15.4 | p. 295.8 | *Ambigebat Prætor,* | Is he to be received as a Christian while he wears the thread? The bishop's precedents |
| L15.5 | p. 295.22 | *Similiter, huic* | The bishop asks for patience and wins the council |
| L15.6 | p. 295.31 | *Confestim Ioannes* | João Lobo's ships at Tanor; the king's people beg him to stay |
| L15.7 | p. 295.39 | *Ea monita* | Shut in the fort, he climbs down by night and reaches the ships |
| L15.8 | p. 295.52 | *Vixdum in* | He quiets his subjects and is met at sea near Goa |
| L15.9 | p. 296.9 | *Postera luce,* | His landing: the procession at the gate |
| L15.10 | p. 296.22 | *Rex vrbem* | Through the city to the cathedral; a private meeting |
| L15.11 | p. 296.33 | *Coram eo* | He explains his plan and asks for confirmation |
| L15.12 | p. 296.45 | *Ad ea* | They urge an open profession; he pleads the dangers |
| L15.13 | p. 297.5 | *Aduersus hæc* | Confirmed in secret; ten days of festivity; he goes home |
| L15.14 | p. 297.23 | *Hanc nos* | The news reaches Lisbon and Rome; was he sincere? |
| L15.15 | p. 297.36 | *Circa idem* | Two exiled princes baptized: Trincomalee and the Maldives |
| L15.16 | p. 297.47 | *Cæterum inter* | Death of the governor Garcia de Sá; Jorge Cabral succeeds |
| L15.17 | p. 298.6 | *Hoc rerum* | Brazil: the Franciscans who came first |
| L15.18 | p. 298.12 | *Successere igitur* | The first six Jesuits sail with Tomé de Sousa, 1549 |
| L15.19 | p. 298.21 | *Paucæ tum* | The colonies and the wandering natives |
| L15.20 | p. 298.29 | *Sosa comitesque* | The landing; the city of Salvador founded |
| L15.21 | p. 298.43 | *Accedebat extrema* | The fathers' poverty |
| L15.22 | p. 298.54 | *Sed non* | Their care for the natives; the move to Mount Calvary |
| L15.23 | p. 299.12 | *Alia longe* | Two sent to São Vicente; the language and the customs as obstacles |
| L15.24 | p. 299.25 | *Accedebat indomitum* | The settlers' bad example, the moving villages, the few workers |
| L15.25 | p. 299.35 | *Sed nequaquam* | The fathers learn the language |
| L15.26 | p. 299.47 | *Azpilcuetæ præsertim* | Azpilcueta; the prayers put into the language of Brazil |
| L15.27 | p. 299.53 | *Mirificos insolita* | The natives moved, but held by their customs |
| L15.28 | p. 300.11 | *Inter cætera* | A captive's body snatched from the feast |
| L15.29 | p. 300.18 | *Non eadem* | The old women rouse the young men; the body buried in the garden |
| L15.30 | p. 300.26 | *Nec vana* | The natives dig it up; the fathers take it back |
| L15.31 | p. 300.33 | *Patres quidem,* | Withdrawn into the city; the settlers complain, Sousa defends them |
| L15.32 | p. 300.42 | *Vera cecinit.* | Peace again; baptism of the captives before death |
| L15.33 | p. 300.52 | *Mali dæmonis* | The natives forbid it; the baptism by a wet cloth |
| L15.34 | p. 301.7 | *Per idem* | A Portuguese killed; the murderer shot from a cannon |
| L15.35 | p. 301.24 | *In iis* | The sorcerer who called himself a god |
| L15.36 | p. 301.34 | *Hanc Nobrega* | Nóbrega refutes and converts him; the first catechumens |
| L15.37 | p. 301.46 | *Cætera plebs* | The fathers turn to the children |
| L15.38 | p. 302.5 | *Parentes interea* | The parents won over; a hundred baptized at Easter |
| L15.39 | p. 302.13 | *Sub eiusmodi* | Sickness blamed on baptism; chapels, and villages gathered |
| L15.40 | p. 302.25 | *Circa idem* | The Congo under King Diogo; the bad example of the Europeans |
| L15.41 | p. 302.33 | *His rebus* | Four fathers sent; the litters of the Congo; the king's welcome |
| L15.42 | p. 302.48 | *Tum illis* | Soveral's school; thousands baptized; sickness and the king's coldness |
| L15.43 | p. 303.14 | *Haud paulo* | India: Cabral against the Zamorin; Afonso de Noronha takes over |
| L15.44 | p. 303.27 | *Interim ex* | The Moluccas: the Christians of Tolo fall away |
| L15.45 | p. 303.39 | *Neque impune* | Famine and plague; they arm for war |
| L15.46 | p. 303.46 | *Inde cum* | The Portuguese call on them to return |
| L15.47 | p. 304.3 | *Aduersus ea* | Their refusal; the mountain erupts |
| L15.48 | p. 304.17 | *Post triduum* | Tolo taken; the fall of the tyrant of Jailolo |
| L15.49 | p. 304.27 | *His cognitis* | João da Beira brings them back |
| L15.50 | p. 304.36 | *Inde noua* | The land recovers; the mice; Beira sails to India for helpers |
| L15.51 | p. 304.46 | *Interea Gaspar* | Gaspar Barzaeus called from Hormuz to Goa |
| L15.52 | p. 305.3 | *A Bazaino,* | The cave temples of Kanheri and Elephanta |
| L15.53 | p. 305.14 | *At Xauerius,* | Xavier leaves Yamaguchi; the king of Bungo, later baptized, and his envoys to Rome |
| L15.54 | p. 305.38 | *Cæterum Xauerius,* | The two Japanese companions, Matthew and Bernard |
| L15.55 | p. 305.48 | *Hisce ergo* | Xavier at Sancian with Diogo Pereira; the plan of an embassy to China |
| L15.56 | p. 306.10 | *Hac mente* | The storm carries off the boat |
| L15.57 | p. 306.20 | *Hoc ille* | Xavier has the sails lowered and prays |
| L15.58 | p. 306.27 | *Cum hæc* | The boat comes back; to Malacca and Goa, February 1552 |
| L15.59 | p. 306.45 | *Ibi Gasparem* | A sick brother healed |
| L15.60 | p. 306.51 | *Obnitente dein* | The governor names Pereira envoy |
| L15.61 | p. 307.6 | *Ante omnia* | Xavier assigns the fathers to their posts |
| L15.62 | p. 307.18 | *Hisce aliisque* | He sails in April; the storm |
| L15.63 | p. 307.29 | *Castellum dein* | The reliquary lowered into the sea; the ship aground |
| L15.64 | p. 307.39 | *Malacam deinde* | At Malacca the captain stops the embassy |
| L15.65 | p. 307.54 | *Neque vero,* | The captain's end and Pereira's reward |
| L15.66 | p. 308.12 | *Xauerius autem,* | Xavier goes on with Ferreira and two boys |
| L15.67 | p. 308.21 | *Hoc tantulo* | On Sancian; he looks for a way into China |
| L15.68 | p. 308.33 | *Huic patris* | The Portuguese try to hold him back |
| L15.69 | p. 308.46 | *Deinde, vt* | Their reasons go on: no ship will carry him |
| L15.70 | p. 309.3 | *Cum hæc* | He will wait until they have sailed; one Chinese agrees |
| L15.71 | p. 309.10 | *Sina lembum,* | The bargain with the Chinese merchant |
| L15.72 | p. 309.24 | *Inter hęc* | Alone and in a fever |
| L15.73 | p. 309.30 | *Ibi quinto* | Xavier's death, 1552 |
| L15.74 | p. 309.39 | *Ea de* | Buried in quicklime; found whole |
| L15.75 | p. 309.52 | *Inde Malacam* | At Malacca; the second grave opened; his clothes and Nunes in Japan |
| L15.76 | p. 310.21 | *Quo indignius* | The new coffin; the voyage to Goa |
| L15.77 | p. 310.36 | *Arca iterum* | The body received at Goa |
| L15.78 | p. 310.50 | *Hoc maxime* | Three days on view; the people's praise |
| L15.79 | p. 311.23 | *Interea exacto* | The coffin set by the altar; the death of Gaspar, 1553 |
| L15.80 | p. 311.36 | *Sub hæc,* | Letters from Japan; Nunes sets out; war and conversions there |

## Settled without you

No change to the read lines in any of these. "Both copies" means Rome and Granada.

- **Words clear in Granada where the readers were in doubt:** *Quæstores* 295.7 (an open *u*), *cænatione* 295.16, *Sabaianas* 296.16, *postmo-* 297.4 (*ſt*), *potissimum* 299.4, *aduentum* 299.42, *veneficorum* 301.23 (a clean *c*), *cœcis* 305.18, *legatumue* 307.47, *reserant* 310.34 (long *ſ*).
- **Misprints and odd forms that both copies have:** *promssis* 297.11, *petoristæ* 297.15–16, *Chrstianæ* 302.7.
- ***iurisdictione* 298.4:** the long *ſ* has lost its head in both copies. Read from the sense.
- ***cęremoniis* 295.38, *pęnas* 308.39:** the hook is there in both copies.
- ***ea de re* 295.10:** Granada has a long straight bar over the *a*, set to the right; Rome has nothing. It is not the printer's tilde, and *eam* would be wrong here. Left out.
- ***atque* 303.31:** both copies have a mark under the *e*, but without the curl of a hook, and in Granada the end of the line is blotted. Left out, not certain.
- ***lance* 296.14, *tetrum* 304.11, *tamen* 308.25:** marks under or over a letter in Granada only. Left out.
- ***impositum;* 298.7:** the semicolon stands in a stain in Rome and among specks in Granada. Kept.
- ***Brasilii.* 300.27:** a plain full stop in both copies, against the sense. ***inuocans.* 309.35, *Tertius.* 302.33** too.
- ***è corpore* 309.35:** the accent, only a trace in Rome, is plain in Granada.
- ***illata Geilolio is* 304.20:** no stop in either copy, though Cologne and Antwerp have a full stop.
- ***misit.* 304.28, *diem.* 306.48, *inferre.* 308.51, *est. ibi* 310.51, *allatæ.* 311.36, *cæsique.* 311.44:** full stops. In Granada the ones at 304.28, 311.36 and 311.44 have specks round them.
- ***die, dum* 309.30, *modestia,* 299.52, *formido,* 304.39:** commas with specks of other ink above them.
- ***est, gaudia* 311.26:** a comma in Granada. ***suscepta, publice* 311.27:** a dot in both copies, with a trace of a tail in Granada; Cologne and Venice have a comma. Kept as a comma, not certain.
- **Stops against two other printings, clear in Granada:** the semicolons 296.12 *populumque;*, 298.17 *MDXLIX;*, 300.50 *latice;*, 301.27 *efficiat;*, 303.31 *iniurijs;*, 304.7 *futuros;*, 308.44 *euenisset;*, 311.17 *traductos;*; the full stops 295.25 *tempus.*, 297.13 *fuere.*, 300.23 *restitere.*;
  no stop at 300.35 *condidere*, 306.49 *salutatione*, 308.24 *Sinis*.
- **Non-Latin words, none marked** (decided 4): *caturibus* 296.6, *Naires* 295.24 and *Caimalibus* 294.24 have Latin endings; *Tanor* 294.10 and *Itamaraca* 298.23 are names.
- **No „ marks:** I saw none in Granada either.
- **Page ends and margin letters:** no catchword was read as text; every page runs on to the next. D–F stand on the left-hand pages, A–C on the right-hand ones, 54 in all.
- **Abbreviations written out:** *&*, *-q.*, the tilde for *m* or *n*.
- **Left out:** running heads, catchwords, signatures, ornaments, and *Libri quintidecimi Finis.*

## Likely misprints kept in the printed text (for phase 2)

- *promssis* 297.11 for *promissis*, *Chrstianæ* 302.7 for *Christianæ*, *Amangustiano* 305.16 (item 3)
- *petoristæ* 297.15–16 for *petauristæ*
- *consaluum* 307.9–10 for *Consaluum*, the man's name; *Sancta fide* 308.18 for *Sancta Fide*
- *cineris, pumicumque* 304.11: a comma against the sense (item 1)
- *illata Geilolio is* 304.20: a stop is missing after *Geilolio*; *audiuimus) is* 310.9: none after the bracket
- *Ioannes Tertius. è Conimbrigensi* 302.33, *Brasilii. pertentatisque* 300.27, *inuocans. è corpore* 309.35, *cupiditate. et Capralius* 303.26: full stops inside a sentence
- *tenebat; hospiti Regi … offerendas, adstabant* 296.14: the semicolon and the comma have changed places
- æ or ę for œ: *cænatione* 295.16, *cæpta* 298.7, *cæptis* 298.19, *cæno* 299.25, *cæptum* 300.24, *cæpit* 301.19, *cælo* and *cæli* 301.29, 32, *cæpto* 308.16, *pęnas* 308.39; and œ for æ in *cœcis* 305.18, beside *cæcis* 299.5
- *pęne* 302.14, beside *pæne* 295.50
- u for v at the start of a word: *umbella* 296.23, *uenia* 304.30, *uis* 310.42
- *Cætera plebs … non poterant* 301.46–47: a plural verb with a collective
- Semicolons that cut a sentence in two, all through the book, as in books 10 to 14

## Wording: nothing like *Præturam* in this book

Apart from *etiamtum* 308.43 (item 2), *Amangustiano* and the misprints above, the script found no place where two of the other printings agree on a different word. These differ in the OCR of one printing. **No decision needed now**; Florence gives good sense in all of them.

- p. 296.17 *probe*: *propè* in Antwerp
- p. 300.39 *euentum*: *aduentum* in Antwerp
- p. 305.29 *ac duodetrigesimo*: *ab* in Antwerp
- p. 306.8 *diuina*: *diuino* in Antwerp (may be the OCR)

## Unverified

- **The Granada pages were gone through by eye once**, not letter by letter against the Rome copy, and the two copies were not otherwise compared for changes made in the press. A small slip in a stop is the likeliest thing to have been missed; the full stops before small letters were looked at in passing only. The phase 2 proofread should use both copies.
- The least certain readings are *alloquium.* 300.47, *tam* 309.25 and *excipitur,* 309.53 (item 1), *suscepta,* 311.27 and *atque* 303.31. A third copy of Florence would settle them, and might show which of *etiam num* and *etiamtum* is the correction.
- The other printings are cited from OCR, not from their page images. That OCR prints ſ as f and loses tildes, so it is no evidence for either. Accents, hooked e and *ii* / *ij* were not compared with them. The script could compare the stops with all three printings for about three quarters of the words.
- *ii* and *ij* were read in Granada in passing, and no difference was seen.
- If accepted, item 2 and the ink of item 3 should also go into `editions.md` (changes made in the press; corrections by hand). I did not write there.
- The modern names in the section list (Trincomalee, Tomé de Sousa, São Vicente, Kanheri, Elephanta, Sancian and the rest) are from general knowledge, for orientation only.
