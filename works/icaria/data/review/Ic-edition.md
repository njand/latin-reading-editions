# The main text of Icaria: the reading text, for approval (gate 2)

*Prepared 2026-12-26; accepted and settled the same day. Then the draft `text/draft/Ic.xml`, now `text/Ic.xml` (184 sections, about 31,500 words with the titles), built by `propose` with everything below in it; it passes the TEI check. As it would print: `build/icaria-Ic-specimen.pdf` (110 pages).*

**Six decisions.** "Accept as recommended" covers all six.

**How it was made.** I read all 184 sections through against the printed text and decided 7,345 forms in context (`data/decisions/icaria.forms.tsv`) and the punctuation of every section and title (`icaria.layout.tsv`). No homograph and no word that the sources leave unmarked is left without a decision. A second reader who had
not seen my reasoning then read the draft against the print, word by word, in five runs (1–15, 16–47, 48–81, 82–120, 121–153) and a sixth (154–184): **no word omitted, added or moved**. Its corrections were taken except where an approved rule or the sense went against them. The verse was scanned twice.

## For your decision

### 1. The printed text, section 172: a dash, not a hyphen

The page (323, canvas 355) has *Numina magna Deûm-* and, on the next page, *Tunc demum*. The mark is the dash that shows the quotation breaks off, as before *-Diræ* two lines above. The approved printed text took it for a hyphen and joined *Deûm* and *Tunc*. The reading text already has *deum. / Tunc*.
**Recommended: correct.**

**Apply:** `icaria:Ic.172` orig: `magna Deûm<pb n="324"` → `magna Deûm-<pb n="324"`
**Apply:** `icaria:Ic.172` orig: `<lb break="no" rend="hyphen"/>Tunc demum` → `<lb/>Tunc demum`

**Decision:** accepted (Nathan, 2026-12-26: "Accept all six").

### 2. Misprints corrected in the reading text

The printed text keeps every one. **Recommended: correct them silently**, as clear slips, except *divocata* (181), which has a note.

| Section | Printed | Reading text |
|---|---|---|
| 16 | *cpportunitatem* | *opportūnitātem* |
| 18 | *chlearium* | *cochleārium* |
| 35 | *parent abít* | *parentābit* |
| 51 | *fiammîs*, *cclonîs* | *flammīs*, *colōnīs* |
| 74 | *urtimque* | *utrimque* |
| 78 | *Disijecit* | *Disjēcit* (the metre) |
| 85 | *attententissimi* | *attentissimī* |
| 92 | *Immâ* | *Īmā* |
| 94 | *fiagitiosus* | *flāgitiōsus* |
| 118 | *Anninibal* | *Hannibal* |
| 120 | *insidiarur* | *īnsidiātur* |
| 138 | *alieenas* | *aliēnās* |
| 165 | *Napthophylacium* | *Naphthophylacium* |
| 172 | *Marinéo* | *Marianēō* |
| 176 | *utiqne* | *utique* |
| 181 | *divocata* | *dēvocāta* |

**Decision:** accepted (Nathan, 2026-12-26: "Accept all six").

### 3. Two long stories without outer quotation marks

Versius tells the story of Mehmed and Irene (94–117) and Ilibessus the lightning at Regensburg (138–175). Each runs for more than twenty sections. **Recommended: no quotation marks round the whole**, only a colon before it, so that the speeches inside keep the ordinary marks. Shorter speeches that cross a section keep them
(Versius's news 60–61, Mehmed's speech 111–114, the lament 118–120, Trebatius 163–171).
*Alternative:* marks at the head of every paragraph for some sixty sections, with single marks for the speeches inside.

**Decision:** accepted (Nathan, 2026-12-26: "Accept all six").

### 4. Capitals and names

**Recommended:**
- *druida*, *muphtī*, *synandrōn*, *essæarchus* small, as common nouns; *Essæī* capital;
- *Aquilō* and *Aquila* keep the capital where they stand for the Swede and the Emperor; *locus Quīdam* (69) keeps its capital as the town's other name;
- the hyphens Bissel puts into *Mont-amnanus*, *Inter-stagnia*, *Mīmo-Venetiæ* and *Gallō-Belga* are kept;
- quantities in his own names follow his accents and his verse (*Sebastēna*, *Paulinēum*, *Marianēum*, *Islēbidēs*, *Alemānia*, *Tibēriados*); otherwise such stems are left unmarked.

**Decision:** accepted (Nathan, 2026-12-26: "Accept all six").

### 5. 89 notes

Brief and in Latin, in `data/decisions/icaria.notes.tsv`. 60 of them give a name from the author's key (*Vēlum: …*). The rest are places in Scripture and the poets, and a few on persons and things:

| Section | Note on | Seen where |
|---|---|---|
| 34 | *Ligātæ mīlitiæ*, the Catholic League, Tilly's army | Wikipedia and Encyclopedia.com, *Tilly* (search extracts) |
| 68 | *Blictrio*, *Scyndapsus*: words without sense | search extracts (Sextus Empiricus and Boethius on *blityri* and *skindapsos*) |
| 75 | *Agazarius*: Agostino Agazzari of Siena | Wikipedia (search extract). That he set this hymn was **not** found |
| 75 | the hymn *Ad perennis vītæ fontem*, "attributed to Peter Damian" | Encyclopedia.com and Hymnary.org (search extracts): the attribution is traditional and disputed |
| 44 | *Ammontium* = Amberg | **inference**: the key gives asterisks; the map and the name agree |
| 124, 135 | *Cetamnum* = KEMNATVM, *Dici-Ferrus* = FRIDERICVS, *Alpatīna* = *Palātīna* | the letters themselves |
| 95, 126, 128 | Constantine XI (died 1453), Loyola (canonized 12 March 1622), Breitenfeld (17 September 1631) | Wikipedia (search extracts) |
| 65, 75, 83–87, 107, 118, 135, 138, 146, 158, 162, 172 | Scripture, Virgil, Martial, Terence, Juvenal, Ovid | each quotation or its source found in the corpus (`latin attest`), 2026-12-26 |
| 29, 83, 113 | Murad (Murad III 1574–1595 or IV 1623–1640: *Amurath* in the 1911 Britannica), *sheva* and *qibbuts* (Wikipedia), Aisha (Wikipedia, Encyclopedia.com) | search extracts, looked up 2026-12-26 after approval |
| 145 | *Theophoria* = Corpus Christi | **inference** from the passage (*Sollemnibus, quæ nōs Theophoria nōmināmus*, beside Pentecost); the word was not found in a search or in the corpus |

**Recommended: accept them**, on condition that I look up the last row before release.

**Decision:** accepted (Nathan, 2026-12-26: "Accept all six").

### 6. The text

**Recommended: settle it** (*approved for now*), with the calls below open to your reading in depth.

**Decision:** accepted (Nathan, 2026-12-26: "Accept all six").

## Calls worth a look

- **12** *mē cum rāvī* ("me, with a hoarse voice"), three words. **66, 76, 89** *cōnsidēmus*, *cōnsideō*: the present of *cōnsideō* (Gaffiot). **18** *sūcidum* (butter) for *succidum*.
- **33** *Innocua et soliō dignissima*: the verse does not scan as printed; left.
- **36** *per fenestræ diaphanam speculam*, **74** *interlūsus*, **161** *in rūdera dispersam innumerābilia*: the sense is clear enough, the words unusual.
- **174** *Excēdimus urbe!* is given to the crowd, inside the quotation; the print's small capitals stop before it.
- **181** *miserta*, not the series' *miserita*, because the verse needs it.
- **Without a note, because I could not explain them:** *sēde Juliēnsī* in Peru (7), *famentī* (9), *Foconius* (11; the key has only asterisks), *fīcum* (61, perhaps a gun of Ingolstadt; a search found nothing), and *quis condera vōbīs* (67, plainly a joke on *contrā nōs*).
- **Hostile passages** stand whole, as decided (I5): the synagogue (82–85), the harem story (94–117), the preachers (*muphtī*) throughout. The front matter has still to name them.
- **Shared code:** `propose` now keeps a decided form's own *j* (*jentāculō*, *Majānum*) and sets a verse break that falls inside a joined word. Tests added; Maffei passes its checks.
