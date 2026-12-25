# Books 4–11: words and layout, what needs a decision

*Prepared 2026-12-23* from the eight reports (`L4-phase2-report.md` … `L11-phase2-report.md`) and a comparison by script of every form in the eight drafts with each other and with
settled books 1–3. **Nothing here is applied.** The respellings the reports list are already in the drafts, by forms rows for each place; the changes the comparison found are in no file yet.

Everything recommended in groups 1, 4 and 5 was tried on a copy of the repository: `propose` ran on books 4–11, `check` passed, and only the places named here changed (*carō*, 6.12, was added after the trial). Books 1–3 were not re-proposed.
No page image was read for this page or for any of the reports. "Gaffiot" means what `python -m pipeline latin macron` answered.

F = `data/decisions/maffei.forms.tsv`, L = `data/decisions/maffei.layout.tsv`, M = `data/rules/macrons.tsv`, O = `rules/orthography.tsv`.

**The five that matter most:** *Cambaja* and *Raja* with *j* (5a); *Aroezius* in all three books (5b); the plain macron errors, 14 of them in settled books (5e, 5f); *aliquamdiū* and the prefixes, which reach back into books 1–3 (1, 4); and the
places where the page should be looked at before the wording is settled (2: 4.55, 6.11, 10.27).

## 1. Spelling rules

None is covered by a row today (checked by script; *collacrym-* is half covered). **Bold** sections still have the printed spelling in the reading text: the reports missed them, and the rule would change them.
In the settled column bold means the same: the word would change there. A stem is shown with a hyphen.

**Compounds of -cumque, -que and umquam (as the approved *quicunque*, *utrinque*, *nunquam*)**

| Printed | Reading text | Books 4–11 | Settled books | Why |
|---|---|---|---|---|
| *quemcunque* | *quemcumque* | 9.7 |  | Gaffiot |
| *quamcunque* | *quamcumque* | 10.69 |  | same |
| *quocunque* | *quōcumque* | 4.38, **6.13** |  | same |
| *quandocunque* | *quandōcumque* | 11.57 |  | same |
| *utranque* | *utramque* | 8.41, 8.60, 10.13 |  | Gaffiot *uterque* |
| *utrunque* | *utrumque* | 6.17 |  | same |
| *nonnunquam* | *nōnnumquam* | 6.42, 8.70 |  | Gaffiot |

**Diphthongs**

| Printed | Reading text | Books 4–11 | Settled books | Why |
|---|---|---|---|---|
| *cœlo* | *cælō* | 4.36, 4.38, 5.35 |  | Gaffiot; as elsewhere in the books |
| *cœcus* | *cæcus* | 10.10 |  | Gaffiot |
| *cœnum* | *cænum* | 11.55 |  | Gaffiot |
| *cœmentitias* | *cæmentīciās* | 10.57 |  | Gaffiot *cæmentīcius* |
| *mœr-* | *mæror, mærentibus* | 5.15, 7.13, 7.19, 8.33, 8.49, 9.32, **10.17**, 11.48, 11.61, 11.81 | 2.14, 2.48 | Gaffiot; as *mœrorque* |
| *ceruleas* | *cæruleās* | 5.31 |  | Gaffiot |
| *septus* | *sæptus* | 7.50 |  | as *septa* → *sæpta* |
| *sepser-* | *sæpserant* | 9.21 |  | as *sepsi* → *sæpsi* |
| *trophæ-* | *tropæum, tropæa* | 4.28, 5.42, **11.43**, **11.50** | **1.14** | Gaffiot *tropæum* |
| *læuigata* | *lēvigāta* | 6.7 |  | Gaffiot |
| *fræn-* | *frēnō, frēnātī* | 5.57, **6.28**, 7.69, 8.11, 9.58, 11.77 |  | Gaffiot *frēnum*; leaves *frendēns* alone |
| *fœneratores* | *fēnerātōrēs* | 6.16 |  | Gaffiot; as *fœnore* |
| *pænos* | *Pœnōs* | 4.27 |  | Gaffiot *Pœnus* |
| *teter* | *tæter* | — | **2.18** | Gaffiot's commoner headword; as *tetrum* → *tætrum* |
| *tetra* | *tætra, tætrā* | 6.42, **7.11**, **9.34** |  | same |
| *tetro* | *tætrō, tætrōque* | **8.54**, **8.65**, **9.55**, **11.46** | **2.9** | same |
| *teterrim-* | *tæterrimam* | 4.31, 5.8, 5.58, 5.62, 7.6, 7.44, **10.29**, 11.33 | 1.44 | same; most forms already come out so |

**Other letters**

| Printed | Reading text | Books 4–11 | Settled books | Why |
|---|---|---|---|---|
| *amphiteatri* | *amphitheātrī* | 5.36 |  | Gaffiot |
| *naphta* | *naphtha* | 4.36, 8.69 |  | Gaffiot heads *naphta*, but the corpus has *naphtha* 13 times to 1 (Pliny, Sallust), and the drafts have it |
| *thura* | *tūra* | 6.38 |  | Gaffiot *tūs* (*thūs* also) |
| *saccarum* | *saccharum* | 7.48 |  | as *saccari*, *saccaro* |
| *sulthano* | *Sultānō* | 7.13 |  | the word's form everywhere else |
| *succum* | *sūcum* | 5.35, 7.48, **8.11** |  | as *succo* → *suco* |
| *arcto* | *artō* | 4.9, 4.44, 5.13, 5.57, 9.57, 10.4 |  | Gaffiot *artus*; as *arctum*, *arctior*. Words, not a stem, to spare *Arcticus* |
| *arctas* | *artās* | 6.14 |  | same |
| *arctam* | *artam* | 5.20 |  | same |
| *arctis* | *artīs* | 4.53 |  | same |
| *arctius* | *artius* | 5.26, 5.48 |  | same |
| *arctissimo* | *artissimō* | 9.30 |  | same |
| *cupedia* | *cuppēdia* | 6.8 |  | Gaffiot |
| *balthe-* | *balteum, balteō* | 6.9, 6.24 |  | Gaffiot |
| *comess-* | *cōmissantis, cōmissābundī* | 5.5, 6.42 |  | Gaffiot *cōmissor* |
| *hybern-* | *hīberna* | 4.54, 7.12, 8.56, 9.59, 11.27, 11.36 |  | Gaffiot; as *hyems* |
| *induciæ* | *indūtiæ* | 9.33 |  | Gaffiot |
| *inducias* | *indūtiās* | **8.99**, 9.36 |  | same |
| *induciis* | *indūtiīs* | 7.19, **8.34** |  | same |
| *diversori-* | *dēversōria, -ī, -iīs* | 6.8, 7.30, 8.14, 8.45 |  | Gaffiot; as *diversorium* |
| *delini-* | *dēlēnītus, dēlēnīmentīs* | **6.27**, **6.39**, 7.3, 7.70, **8.2** | **1.16** | Gaffiot heads both, *dēlēniō* the common one. Book 7 has *e*, book 6 *i* |
| *suppellex* | *supellex* | 7.51, 10.4 |  | Gaffiot |
| *undevigesimi* | *ūndēvīcēsimī* | 8.10 |  | Gaffiot |
| *precium* | *pretium* | 10.45 |  | Gaffiot |
| *inclyta* | *inclita* | 11.26, 11.54 |  | Gaffiot *inclitus* |
| *fastigiatur* | *fastīgātur* | 11.73 |  | Gaffiot |
| *iusiurandum* | *jūsjūrandum* | 7.38, 10.15 |  | Gaffiot; as *jurisjurandi* |
| *quinimo* | *quīnimmō* | — | **1.21**, **1.44** | Gaffiot; *quīnimmō* 5 times in books 1, 2 and 9 |

**Prefixes**

| Printed | Reading text | Books 4–11 | Settled books | Why |
|---|---|---|---|---|
| *collacrym-* | *conlacrimantibus* | 11.50 |  | *con-* kept before *l*, and *i*: today's row leaves *y* |
| *excindere* | *exscindere* | 8.99, 9.10 |  | Gaffiot heads both, *exscindō* with the forms |
| *extirpare* | *exstirpāre* | 4.61 |  | Gaffiot |
| *existit* | *exsistit* | **5.31** |  | as *existat*, *existens*, *existeret*. A stem would catch *exīstimō* |
| *existunt* | *exsistunt* | **4.52**, **4.53** |  | same |
| *existerent* | *exsisterent* | **8.80** |  | same |
| *assuet-* | *adsuētī, adsuētūdō* | **5.11**, **5.45**, 6.19, 6.37, **8.17**, **8.32**, **9.4**, **9.41**, 11.17 |  | Gaffiot; as *assuetus* |
| *assueu-* | *adsuēverant* | 10.27 |  | same |
| *assolet* | *adsolet* | **9.2** |  | Gaffiot |
| *asserebant* | *adserēbant* | **9.33** |  | Gaffiot. Not a stem: *asserēs*, "planks" |
| *asserere* | *adserere* | **8.80** |  | same |
| *assereret* | *adsereret* | — | **1.17** | same |
| *allectos* | *adlectōs* | **10.23** |  | Gaffiot *adliciō*; as the rows *allic*, *allex* |
| *allid-* | *adlīditur* | **9.45**, **11.45** |  | as *allis* → *adlis* |
| *allusione* | *adlūsiōne* | **11.21** |  | Gaffiot |
| *agglutinato* | *adglūtinātō* | **6.29** |  | Gaffiot |
| *adscribit* | *ascrībit* | **4.3** |  | Gaffiot; as *adscript* → *ascript* |
| *tentar-* | *temptārat, temptāre* | **9.10**, 11.7 |  | Gaffiot *temptō* |
| *tentat-* | *temptātam* | 7.55, **8.45** |  | same. The four stems leave *tentōrium* alone |
| *tentand-* | *temptandam* | 10.53, 11.44 |  | same |
| *tentet-* | *temptētur* | **8.1** |  | same |
| *illab-* | *inlābitur* | 7.30, 7.51 |  | `brief.md`: *in-* kept before *l*, *r*; as *inlatus*, *inlectus*. Gaffiot heads *ill-*, *irr-* |
| *illucesc-* | *inlūcēscente* | 7.51 |  | same |
| *illaqueant* | *inlaqueant* | **6.9** |  | same |
| *illiberalem* | *inlīberālem* | — | **2.2** | same; the corpus has *inliber-* 8 times in Cicero to 4 |
| *illiciendos* | *inliciendōs* | — | **3.30** | same; *inlectī* is settled |
| *illibatum* | *inlībātum* | — | **1.9** | same |
| *irruunt* | *inruunt* | **4.43**, **4.60** |  | same; as *irruentibus*, *irruerent* |
| *irrevocabilis* | *inrevocābilis* | **7.13** |  | same |

One-off respellings, for their places only: *heri* → *erī*, "of his master" (4.13); *lęui* → *lēvī*, "smooth" (6.14). *Repperit*, the perfect, stays as printed (5.22).

**Apply:** append to O, with status `approved` and a note naming this page:

```
quemcunque	quemcumque	word
quamcunque	quamcumque	word
quocunque	quocumque	word
quandocunque	quandocumque	word
utranque	utramque	word
utrunque	utrumque	word
nonnunquam	nonnumquam	word
cœlo	cælo	word
cœcus	cæcus	word
cœnum	cænum	word
cœmentitias	cæmenticias	word
mœr	mær	stem
ceruleas	cæruleas	word
septus	sæptus	word
sepser	sæpser	stem
trophæ	tropæ	stem
læuigata	levigata	word
fræn	fren	stem
fœneratores	feneratores	word
pænos	pœnos	word
teter	tæter	word
tetra	tætra	word
tetro	tætro	word
teterrim	tæterrim	stem
amphiteatri	amphitheatri	word
naphta	naphtha	word
thura	tura	word
saccarum	saccharum	word
sulthano	sultano	word
succum	sucum	word
arcto	arto	word
arctas	artas	word
arctam	artam	word
arctis	artis	word
arctius	artius	word
arctissimo	artissimo	word
cupedia	cuppedia	word
balthe	balte	stem
comess	comiss	stem
hybern	hibern	stem
induciæ	indutiæ	word
inducias	indutias	word
induciis	indutiis	word
diversori	deversori	stem
delini	deleni	stem
suppellex	supellex	word
undevigesimi	undevicesimi	word
precium	pretium	word
inclyta	inclita	word
fastigiatur	fastigatur	word
iusiurandum	jusjurandum	word
quinimo	quinimmo	word
collacrym	conlacrim	stem
excindere	exscindere	word
extirpare	exstirpare	word
existit	exsistit	word
existunt	exsistunt	word
existerent	exsisterent	word
assuet	adsuet	stem
assueu	adsuev	stem
assolet	adsolet	word
asserebant	adserebant	word
asserere	adserere	word
assereret	adsereret	word
allectos	adlectos	word
allid	adlid	stem
allusione	adlusione	word
agglutinato	adglutinato	word
adscribit	ascribit	word
tentar	temptar	stem
tentat	temptat	stem
tentand	temptand	stem
tentet	temptet	stem
illab	inlab	stem
illucesc	inlucesc	stem
illaqueant	inlaqueant	word
illiberalem	inliberalem	word
illiciendos	inliciendos	word
illibatum	inlibatum	word
irruunt	inruunt	word
irrevocabilis	inrevocabilis	word
```

In F, set or append: `L4.3#1 adscribit ascrībit`; `L5.45#1 assueta adsuēta`; `L6.27#1 delinitis dēlēnītīs`; `L6.39#1 delinimentis dēlēnīmentīs`; `L7.11#1 tetra tætrā`; `L7.13#1 irreuocabilis inrevocābilis`;
`L8.80#1 asserere adserere`; `L9.2#1 assolet adsolet`; `L9.4#1 assuetudinem adsuētūdinem`; `L9.34#1 tetra tætra`; `L10.23#1 allectos adlectōs`; `L11.21#1 allusione adlūsiōne`; `L11.43#1 trophaea tropæa`; `L11.50#1 trophaea tropæa`. Remove `L11.50#1 conlacrymantibus`.
In L, respell the same words in the rows of the bold sections; `propose` stops until they agree.

In the settled books: `text/L1.xml` *licentiā illībātum* → *inlībātum* (1.9), *Crucis trophæum* → *tropæum* (1.14), *beneficiīs dēlīnītī* → *dēlēnītī* (1.16), *lībertātem assereret* → *adsereret* (1.17), *quæreret. Quīnimō* → *Quīnimmō* (1.21), *“Quīnimō Bonæ* → *“Quīnimmō* (1.44);
`text/L2.xml` *dūrum et illīberālem* → *inlīberālem* (2.2), *lapillōs, tētrō* → *tætrō* (2.9), *tēter* → *tæter* (2.18); `text/L3.xml` *īnsidiās illiciendōs* → *inliciendōs* (3.30).

**Decision:** 2026-12-24, Nathan: "Accept as recommended". Applied.

## 2. Printer's slips corrected in the reading text

The printed text keeps them.

| Book | Slips |
|---|---|
| 4 | *hastisqeu* → *hastīsque* (21); *exaltero euripiostio* → *ex alterō eurīpī ōstiō* (25); *finitomox* → *fīnītō mox* (26); *Lusitanornm* → *Lūsītānōrum* (27); *stamno* → *stannō* (36); *frustra* → *frusta* (55) |
| 5 | *multj* → *multī* (21); *aluco* → *alveō* (35; Venice has *alueo*) |
| 6 | *petoristæ* → *petauristæ* (11); *munenere* → *mūnere* (22) |
| 7 | none |
| 8 | *Caletutano* → *Cālecūtānō* (84) |
| 9 | *auimorum* → *animōrum* (8); *proprius* → *propius* (13); *eum* → *cum* (32); *vtruisque* → *utrīusque* (39); *mllium* → *mīllium* (51); *iusidiis* → *īnsidiīs* (58) |
| 10 | *Pæcipuum* → *Præcipuum* (2); *præcipti* → *præcipitī* (28); *difficulatibus* → *difficultātibus* (68); *vestigalium* → *vectīgālium* (71); a doubled comma, *alter,, alter* (61) |
| 11 | *matitimæ* → *maritimæ* (59) |

Three are more than a letter out of place. I recommend looking at the page first:
- **4.55 *in frustra dissectos* → *in frusta***: horses "cut in pieces". A change of word.
- **6.11 *petoristæ* → *petauristæ***, "tumblers": all four printings have *petoristæ*, so it may be Maffei's own. (Seen again on the Rome copy, 2026-12-24.) The draft has *petauristæ*; recommended, with a note.
- **10.27 *certam … partem … convehendum curavit***: one expects *convehendam*. The draft leaves it as printed. **Looked at 2026-12-24:** the Rome copy has *conuehendũ*, so *-um* is Florence's reading, and Cologne (its OCR) has *conuehendum* too. Recommended: keep it, with a short note.

*Rē rum* → *rērum* (11.79) is item 6 of `series-fixes-2026-12-23.md`. *Mitylenæus* (7.3, 7.7) is not a slip: the draft keeps it, though the classical spelling is *Mytilēnæus*. Recommended: keep.

Abbreviations written out as in book 3: *VII. Kal. Decembris* → *VII kalendās Decembrīs* (4.60), *rempub.* → *rempūblicam* (9.38). Not yet written out: *Pontificī Max.* (5.44), *viii. Kal. Quīntīleis* (8.61). Recommended: *Maximō* and *VIII kalendās Quīntīlīs* (accusative plural, like the settled *VIII kalendās Aprīlīs* in book 3 and *Decembrīs* above; -*eis* is an old spelling of the same ending).

**Apply:** nothing for the slips, which are in the drafts. For 5.44 and 8.61, forms rows for *Max*, *Kal* and *Quintileis*, and the same words in L.

**Decision:** 2026-12-24, Nathan: "Accept as recommended". Applied: *Maximō* (5.44) and *VIII kalendās Quīntīlīs* (8.61). Notes to draft with the books: 4.55 *frusta*, 6.11 *petauristæ*, 10.27 *convehendum*.

## 3. Places with two readings

The draft has the first; recommended: keep them all.

| Section | Draft | The other reading |
|---|---|---|
| 4.1 | *suæ uterque gentis ac sectæ populōs Rēgēsque*: genitive with *populōs* | the printer's comma after *Arabs* |
| 4.13 | *Catum*, a byname (Gato) | the adjective *catus* |
| 4.42 | *resīdere*, "sit down", against *cōnsurgere* | *residēre*, "remain seated" |
| 4.47, 52, 55 | *aditūs*, *prōspectūs*, *commeātūs*: genitives | the short *-us* |
| 4.61 | *ex ipsāmet … fōrmulā*: ablative | *ipsamet* |
| 5.14, 38, 55 | *vertēre*, *cōnfūgēre*: perfects | historical infinitives |
| 5.20 | *nōn sine causā* with *datam* | with *interpretābantur* |
| 5.27 | *versa*, nominative with *uxor* | *versā* with *dōte* |
| 5.35, 40 | *alterō quōque annō*, *prīmō quōque tempore*: from *quisque* | *quoque*, "also" |
| 5.48; 7.5 | *novō decore*, from *decus*, "glory" | *decōre*, from *decor*, "beauty" |
| 5.49 | *magistrātum exercentī*, as Florence | *præturam*, as Cologne, Venice (on a pasted slip) and Antwerp. Keep, with a note |
| 5.63 | *quandō*, "since", with *aliqua … posuisse* | "when" |
| 6.2 | *Mēdica citreaque … māla*, "Median", citrons | *medica*, as printed |
| 6.3, 10 | *mīrō colōrum decōre*, *decōris ac fōrmæ laudem*: from *decor* | *decore*, *decoris*, from *decus* |
| 6.40 | *diīs mānibus*, the Manes, lower case | *Mānibus* |
| 6.44 | *cum quīnā ex intervallīs adōrātiōne*: "a fivefold obeisance at intervals" | none that construes better |
| 7.7 | *fidē … Ægyptiā*, read as irony | |
| 7.10; 7.20, 70 | *dēcurrēre*, perfect; *cingere*, *crēdere*, historical infinitives | the opposite in each |
| 7.45 | *cōnfodit*, present, with *præcipitat* | *cōnfōdit*, perfect |
| 7.50 | *initā … amīcitiā*: ablative absolute | nominative, with *est* understood |
| 7.63 | *haud contemnendā … accessiōne* | *rem … contemnenda* |
| 8.2 | *nāvibus … præficitur*: dative | ablative |
| 8.45 | *onerāria Lūsītāna … retenta … suffēcit*: the ship "supplied" cargo and planks | ablative absolute, which leaves *suffēcit* without a subject |
| 8.48 | *duce et trīgintā virīs āmissīs*: "their leader and thirty men" | |
| 8.72, 78 | *exorta … flamma*, *rēgīna … ēlāpsa*: nominatives | ablatives absolute |
| 8.72 | *bolī magnitūdine*: the charge of powder (Gaffiot does not give the sense) | |
| 8.90 | *ipsa, quā labōrāre … solent, paucitās* | *ipsā* |
| 9.4 | *in ea cōnspecta*: the boats, accusative plural | |
| 9.9 | *vindicāre*, historical infinitive | depends on *cōnstituit* |
| 9.20 | *pulsus quondam ab Alodinō dynasta*: a prince whom Alodinus had driven out | *dynastā*: Alodinus the prince |
| 9.24 | *grātulātiō facta*, nominative | with *cum*, one expects *esset* |
| 9.50 | *hūmānīs laudibus adficta*, as all four printings | *adfecta*, which one expects |
| 9.58 | *Lūsītānī fistulātōrēs … effūsō … equī*: no verb for the pipers | a gap in the print |
| 10.5 | *cæsāque māteriā*, ablative with *onustæ* | nominative, one more thing burnt |
| 10.35 | *pāverant*, from *pāscō* | from *paveō* |
| 10.40 | *sævā … coortā procellā*: ablative absolute | |
| 10.63 | *adlēctōs*, "chosen" (but *adlectōs*, "lured", in 10.23) | |
| 10.67 | *excitus*, short *i* | *excītus*: Gaffiot has both |
| 10.70 | *lātē cecīdit*, "cut down" (printed *cæcidit*) | *cecidit*, "fell" |
| 11.3 | *īnsulā excēdere*, "leave the island" | *īnsula* |
| 11.5 | *abscīdit femur*, "cut off" | *abscidit*, "tore away" |
| 11.8 | *majōribus … bolīs*, "shots" (Gaffiot *bolus*) | *bōlīs*, "balls" (Wiktionary) |
| 11.9, 24, 26, 36 | *ēversā Gogā*, *fāmā … auctā*, *dēflōrātā … grātiā*, *custōdiā … commissā*: ablatives absolute | nominatives |
| 11.24 | *dēseruēre*, "deserted" | *dēservēre*, which makes no sense |
| 11.29 | *in prætōriā Nonnium accessit*: "Nonnius on his flagship" | *prætōria* |
| 11.63 | *recidit*, present (so too *subsīdit*, 11.32) | *reccidit*, the usual spelling of the perfect. Looked at again 2026-12-24: *vixdum abierat …, cum … recidit* takes a historical present, and Morpheus gives *recidit* as a perfect too, so the printed spelling can stand |
| 11.78 | *supervēnit*, perfect | *supervenit* |

**Decision:** 2026-12-24, Nathan: "Accept as recommended". The drafts already have these readings; nothing to apply. Note to draft with book 5: 5.49 *magistrātum*.

## 4. Words to join or divide

The drafts already divide where the reports say so, and cannot join two printed words without a phrase rule. Bold as in group 1.

**Words to write apart**

| Printed | Reading text | Books 4–11 | Settled books | Why |
|---|---|---|---|---|
| *nequid* | *nē quid* | **6.27**, 7.8, 7.24, 7.64, **8.21**, **9.9**, **9.10**, 10.41, 10.60, 11.73 | **1.28** | *nē quid* 24 times printed so in books 1–13, against 12 |
| *idipsum* | *id ipsum* | **4.1**, **4.22**, **4.27**, **4.35**, **4.50**, **9.1**, **9.10**, **9.40**, 10.12, 10.45, **11.7**, **11.20**, **11.38** |  | 49 times printed so in books 1–14, against 19; `brief.md` has *sē ipsum* |
| *benemerendi* | *bene merendī* | 4.46 |  | as *benemeritos* |
| *acupingunt* | *acū pingunt* | 6.9 |  | no such single word |
| *quamoptimis* | *quam optimīs* | 6.40 |  | same |
| *præseferebant* | *præ sē ferēbant* | 7.59 |  | same |
| *quadragintaocto* | *quadrāgintā octō* | 9.43 |  | same |
| *millequingenti* | *mīlle quīngentī* | 10.10 |  | same |
| *affabrefactæ* | *adfabrē factæ* | 5.60 |  | two words in 1.72, 5.24, 6.9 |
| *affabrefactas* | *adfabrē factās* | 8.65 |  | same |

**Words to join**

| Printed | Reading text | Books 4–11 | Settled books | Why |
|---|---|---|---|---|
| *ut pote* | *utpote* | **6.16**, **7.59**, **11.23** |  | Gaffiot; one word in 4.14, 7.64, 10.43 |
| *vix dum* | *vixdum* | **4.7**, **7.45**, **8.72** |  | Gaffiot; one word in 11 places |
| *si quidem* | *sīquidem* | **7.4** |  | Gaffiot; one word in 36 places. Not wanted where it means "if indeed": the one other place is 12.35, to read then |
| *plus ne* | *plūsne* | **5.2** |  | `brief.md`: *-ne* joined to its word |

**A choice between two spellings**

| Printed | Reading text | Books 4–11 | Settled books | Why |
|---|---|---|---|---|
| *aliquandiu* | *aliquamdiū* | **5.3**, **5.4**, **5.14**, **5.30**, **5.40**, **5.52**, **7.18**, **7.45**, **8.3**, **8.18**, **8.24**, **8.48**, **8.76**, **8.92**, **9.4**, **9.35**, **9.37**, **9.55**, **10.4**, **10.5**, **10.22**, **10.24**, **10.51**, **10.69**, **11.17**, **11.20**, **11.30**, **11.32**, **11.79**, **11.80**, **11.82** | **1.35**, **2.3**, **3.24**, **3.37**, **3.42**, **3.44**, **3.47** | Gaffiot has only this; as *quandiu* → *quamdiu*. The reports kept *aliquandiū* because books 1–3 have it |

**Apply:** append to O:

```
nequid	ne quid	word
idipsum	id ipsum	word
benemerendi	bene merendi	word
acupingunt	acu pingunt	word
quamoptimis	quam optimis	word
præseferebant	præ se ferebant	word
quadragintaocto	quadraginta octo	word
millequingenti	mille quingenti	word
affabrefactæ	adfabre factæ	word
affabrefactas	adfabre factas	word
ut pote	utpote	phrase
vix dum	vixdum	phrase
si quidem	siquidem	phrase
plus ne	plusne	phrase
aliquandiu	aliquamdiu	word
```

In L, join and divide the same words in the bold sections. Remove from F the rows left without a word: `L5.2#1 ne`, `L5.60#1 adfabrefactae`, `L6.16#1 pote`, `L7.4#1 si`, `L7.59#1 pote`, `L8.65#1 adfabrefactas`, `L11.23#1 pote`.
In the settled books: *opus erat, nēquid* → *nē quid* (1.28), and *aliquandiū* → *aliquamdiū* (1.35, 2.3, 3.24, 3.37, 3.42, 3.44, 3.47).

If you prefer *aliquandiū*, leave out the last row and its places.

**Decision, *aliquamdiū*:** 2026-12-24, Nathan: "Accept all". Applied.

**Decision, the rest:** 2026-12-24, Nathan: "Accept all". Applied.

## 5. Treatments that must agree across the books

### 5a. *i* or *j* between vowels in names

*Sabajus*, *Sabajum* have *j* but *Sabaiī*, *Sabaiō* do not, in the same book (4.19, 20, 46, 50, 59). *Timoja*, *Momoja*, *Bojus* have *j*; *Cambaia*, *Raia*, *Beianus* have *i*. The only reason is a line in `macrons.py` that keeps *i* in Greek names like *Achāia*.
`brief.md` has *j* wherever it is pronounced. **Recommended: *j* in all of them**: *Cambaja*, *Cambajānus*, *Raja*, *Sabajī*, *Sabajō*, *Bejānus* (the suffix marked in 5.2 but not in book 8). *Cambaicus* keeps its *i*, a vowel.
*Gnaia* in book 3 would follow (3.11, 3.12, 3.15 and its heading note, and the label on `map_L3.py`).

**Apply:** append to M, with status `approved`: `cambaia cambaja`; `cambaiæ cambajæ`; `cambaian cambajān`; `raia raja`; `raiæ rajæ`; `sabaii sabajī`; `sabaio sabajō`; `beian bejān`. In `text/L3.xml` and on its map, *Gnaia* → *Gnaja*, *Gnaiam* → *Gnajam*.

**Decision:** 2026-12-24, Nathan: "Accept all". Applied.

### 5b. *Aroezius* and *Aerius*

The page prints *oe* apart in every *Aroezius* of books 8, 9 and 10, though it has the ligature elsewhere. Book 10 has *Aroezius*; books 8 and 9 have *Arœzius*. **Recommended: *Aroezius*.**
The king of Ternate is *Aerius* in book 10 and *Āerius* in book 11 (60, 61), where the dictionaries read *āerius*, "of the air". **Recommended: *Aerius*, unmarked, with *a* and *e* apart.** The page's *Ae* proves nothing.

**Apply:** in F, set or append: `L8.60#1 aroezius Aroëzius`; `L8.61#1 aroezio Aroëziō`; `L8.77#1 aroezium Aroëzium`; `L8.78#1 aroezio Aroëziō`; `L8.78#2 aroezio Aroëziō`; `L8.78#1 aroezii Aroëziī`; `L9.30#1 aroezio Aroëziō`; `L9.30#2 aroezio Aroëziō`;
`L9.30#1 aroezium Aroëzium`; `L9.38#1 aroezius Aroëzius`; `L9.41#1 aroezio Aroëziō`; `L11.60#1 aerii Aëriī`; `L11.61#1 aerius Aërius`. (The *ë* tells the code not to join the vowels; the draft prints *e*.)

**Decision:** 2026-12-24, Nathan: "Accept all". Applied.

### 5c. Names in *-ās*

Book 9 has *Garziās*, *Mexiās*, *Mascareniās*, as *Cotīās* in book 2 and Gaffiot's *Andrēās*; books 7 and 11 have *Garzias*. **Recommended: *-ās***, with the ablative in *-ā*.

**Apply:** in F, append or set `garzias Garziās` for `L7.42#1`, `L11.55#1`, `L11.56#1`, `L11.64#1`.

**Decision:** 2026-12-24, Nathan: "Accept all". Applied.

### 5d. The same name marked in one book and not in another

| Form | Books that mark it | Books that do not | Recommended |
|---|---|---|---|
| *Galvanus* | 11 | 7, 10 | *Galvānus* |
| *Alodinus* | 7 | 5, 8, 9 | *Alodīnus* |
| *Amirianus* | 7 | 5 | *Amiriānus* |
| *Benestarinum* | 7 | 5 | *Benestarīnum* |
| *Patalinus* | 7 | 5 | *Patalīnus* |
| *Zufolarinus* | 7 | 4, 10 | *Zufolarīnus* |
| *Narsinganus* | 5, 7 | 9, 10 | *Narsingānus* |
| *Ugentana* | 9 | 11 | *Ugentāna* |
| *Salsetanus* | 10 | 11 | *Salsetānus* |
| *Pacenus* | 8 | 5, 7 | *Pacēnus*, suffix *-ēnus* |
| *Armuzianæ* | everywhere else | 10.10 | *Armūziānæ* |
| *Molucensium* | everywhere else | 5.34, 37 | *Molūcēnsium* |
| *Borneum* | settled 1.46 | 9, 10 | *Bornēum* |
| *Curiatum* | settled 3.40 | 8.45 | *Curiātum* |
| *Dium*, *Dio*, *Dii* | everywhere else | 5.42, 11.12 | *Dīum*, for now: Gaffiot's mark is for the Macedonian town. *Diēnsis* keeps its short *i* |
| *Decani*, *Decanios*, *Decano* | 7.63, 64, 66 | settled 3.19; 4, 10 | *Decan-* unmarked (the Deccan, not a dean) |
| *Sionis* (Siam) | 7.26 | 4, 5 | *Sionis* (*Sīōn* is Zion) |
| *Anconinus* | 7.53 | settled 3.7 | *Anconinus* |
| *Melicus* | 4.3 | 11.11 | *Melicus*, a name, not the adjective |
| *lanciara* | 5, 9 | 7 | *lanciara*: no dictionary has it |
| *Michael*, *Raphael* | *-āēl* in 7, 10, 11.59 | *-aēl* in settled 1, 2; 11.76 | *Michaēl*, *Raphaēl* (Gaffiot) |
| *Petreii* | *Petrēiī* 6.48 | *Petrejus* elsewhere | *Petrejī* |

The first ten rest on Latin suffixes, step 2 of the names rule. Left for the names list, because no form is clearly right: *Arvanum* (7.71, 8.73–74); *Bacianum*, *Baciānō*, *Bactiānō* (8.58, 9.31–32, 10.13–15);
*Colānus Sabia* (11.60), a man, whom the row for the town *Colānum* marks.

**Apply:** append to M, with status `approved`: `galuan galvān`; `alodin alodīn`; `amirian amiriān`; `benestarin benestarīn`; `patalin patalīn`; `narsingan narsingān`; `ugentan ugentān`; `salsetan salsetān`; `lanciar lanciar`.
In F, set or append:
- `L4.52#1 zufolarinus Zufolarīnus`; `L10.65#1 zufolarini Zufolarīnī`; `L10.10#1 armuzianae Armūziānæ`; `L5.34#1 molucensium Molūcēnsium`; `L5.37#1 molucensium Molūcēnsium`; `L8.45#1 curiatum Curiātum`.
- *Pacēn-*: `L5.3#1 paceno Pacēnō`; `L5.21#1 paceni Pacēnī`; `L5.48#1 pacenum Pacēnum`; `L7.42#1 pacenorum Pacēnōrum`; `L7.42#1 pacenum Pacēnum`; `L7.42#2 pacenum Pacēnum`; `L7.43#1 paceno Pacēnō`; `L7.43#1 pacenorum Pacēnōrum`; `L7.45#1 paceni Pacēnī`;
  `L7.45#1 paceno Pacēnō`; `L7.62#1 paceno Pacēnō`; `L7.62#1 paceni Pacēnī`; `L7.71#1 pacenorum Pacēnōrum`; `L7.72#1 paceno Pacēnō`; `L7.72#2 paceno Pacēnō`.
- `L9.10#1`, `L9.34#1`, `L10.25#1`, `L10.25#2`, `L10.47#1 borneum Bornēum`; `L5.42#1 dium Dīum`; `L5.42#1 dio Dīō`; `L11.12#1 dii Dīī`; `L7.63#1 decani Decanī`; `L7.64#1`, `L7.64#2 decanios Decaniōs`; `L7.66#1 decano Decanō`; `L7.26#1 sionis Sionis`;
  `L7.53#1 anconino Anconinō`; `L4.3#1 melicum Melicum`; `L10.61#1`, `L11.59#1`, `L11.59#2 michael Michaēl`; `L7.21#1 raphael Raphaēl`; `L6.48#1 petreii Petrejī` (with the row `petreii petrejī` in M).
- *lanciar-* unmarked: `L5.51#1`, `L5.55#1`, `L9.13#1`, `L9.15#1`, `L9.16#1 lanciaras lanciarās`; `L9.13#1`, `L9.15#1`, `L9.16#1 lanciaris lanciarīs`.

**Decision:** 2026-12-24, Nathan: "Accept all". Applied.

### 5e. Plain macron errors in books 4–11

Forms that are another word, or no word, or against Gaffiot; the other books have them right.

| Section | Draft | Should be | Why |
|---|---|---|---|
| 5.1, 5.12, 5.20 | *virēs* | *vīrēs* | "strength"; *virēs* is "you are green" |
| 7.20, 9.3, 9.47 | *pateret* | *patēret* | from *pateō* |
| 7.33, 7.64, 10.10 | *stīpendii* | *stīpendiī* | genitive |
| 4.5, 4.38, 5.44 | *Orientīs* | *Orientis* | genitive |
| 4.23, 7.60, 7.67 | *dūcentīs* | *ducentīs* | "two hundred", not "leading" |
| 10.58, 11.1, 11.57 | *componend-* | *compōnend-* | *compōnō* |
| 10.39, 11.50, 11.56 | *percītī* | *percitī* | Gaffiot *percĭtus* |
| 6.21, 6.30, 9.8, 10.38 | *āscrīpt-* | *ascrīpt-* | Gaffiot; settled 2.17 |
| 5.59, 11.50 (twice) | *vēxill-* | *vexill-* | Gaffiot |
| 8.94 (twice), 10.7 | *olla* | *ōlla* | Gaffiot, "pot" |
| 11.49, 11.61 | *caritās* | *cāritās* | Gaffiot |
| 9.43, 11.11 | *exūssit* | *exussit* | Gaffiot |
| 4.8, 4.33 | *supernē* | *superne* | Gaffiot; settled 3.28 |
| 4.14, 11.21 | *ēlatōs*, *elatē* | *ēlātōs*, *ēlātē* | *ēlātus* |
| 4.14 | *illā personā* | *persōnā* | *persōna* |
| 5.9 | *lītore planō* | *plānō* | *plānus* |
| 5.18 | *ā vicī nōmine* | *vīcī* | *vīcus* |
| 5.52 | *perque avia* | *āvia* | *āvius* |
| 5.62 | *leucarum* | *leucārum* | genitive plural |
| 6.3 | *vēndentibus* | *vendentibus* | Gaffiot *vendō*; settled 1.16 |
| 7.25 | *labem* | *lābem* | *lābēs* |
| 7.29 | *fidīs* | *fīdīs* | *fīdus* |
| 8.2 | *compactīs … nāvibus* | *compāctīs* | *compingō*; as 4.2, 7.38 |
| 8.15 | *dēducī* | *dēdūcī* | *dēdūcō* |
| 8.22 | *solvēre distulisset* | *solvere* | infinitive |
| 8.23 | *Si commeātū* | *Sī* | |
| 6.12 | *caro* | *carō* | Gaffiot, Wiktionary; as 7.48 |
| 8.83, 10.69 | *cornu* | *cornū* | as the other four |
| 10.56 | *alterius* | *alterīus* | as the other eleven |

**Apply:** in F, set or append: `L4.5#1 orientis Orientis`; `L4.8#1 superne superne`; `L4.14#1 persona persōnā`; `L4.14#1 elatos ēlātōs`; `L4.23#1 ducentis ducentīs`; `L4.33#1 superne superne`; `L4.38#1 orientis Orientis`; `L5.1#1 uiresque vīrēsque`; `L5.9#1 plano plānō`; `L5.12#1 uires vīrēs`; `L5.18#1 uici vīcī`; `L5.20#1 uires vīrēs`; `L5.44#1 orientis Orientis`; `L5.52#1 auia āvia`; `L5.59#1 uexilla vexilla`; `L5.62#1 leucarum leucārum`; `L6.3#1 uendentibus vendentibus`; `L6.12#1 caro carō`; `L6.21#1 ascriptis ascrīptīs`; `L6.30#1 ascripti ascrīptī`; `L7.20#1 pateret patēret`; `L7.25#1 labem lābem`; `L7.29#1 fidis fīdīs`; `L7.33#1 stipendii stīpendiī`; `L7.60#1 ducentis ducentīs`; `L7.64#1 stipendii stīpendiī`; `L7.67#1 ducentis ducentīs`; `L8.2#1 compactis compāctīs`; `L8.15#1 deduci dēdūcī`; `L8.22#1 soluere solvere`; `L8.23#1 si Sī`; `L8.83#1 cornu cornū`; `L8.94#1 olla ōlla`; `L8.94#1 ollam Ōllam`; `L9.3#1 pateret patēret`; `L9.8#1 ascripturum ascrīptūrum`; `L9.43#1 exussit exussit`; `L9.47#1 pateret patēret`; `L10.7#1 ollae ōllæ`; `L10.10#1 stipendii stīpendiī`; `L10.38#1 ascripti ascrīptī`; `L10.39#1 perciti percitī`; `L10.56#1 alterius alterīus`; `L10.58#1 componendas compōnendās`; `L10.69#1 cornu cornū`; `L11.1#1 componendam compōnendam`; `L11.11#1 exussit exussit`; `L11.21#1 elate ēlātē`; `L11.49#1 caritas cāritās`; `L11.50#1 perciti percitī`; `L11.50#1 uexillum Vexillum`; `L11.50#2 uexillum vexillum`; `L11.56#1 perciti percitī`; `L11.57#1 componendas compōnendās`; `L11.61#1 caritas cāritās`.

**Decision:** 2026-12-24, Nathan: "Accept all". Applied.

### 5f. The same errors in settled books 1–3

Not in `series-fixes-2026-12-23.md`, which has *actīs*, *Līber*, *miserat*, *Gōanōs* and *eique* (books 4, 5 and 10 have *eīque*, five places, all right).

| Section | Settled text | Should be |
|---|---|---|
| 1.24 | *in lātum decem pateret* | *patēret* |
| 1.52 | *rēgnī virēs* | *vīrēs* |
| 2.3 | *Crucis vēxilla* | *vexilla* |
| 2.4 | *volātūs fatīgāre dicantur* | *dīcantur* |
| 3.1 | *rērum Emmanuēl, Orientīs* | *Orientis* |
| 3.3 | *dēmum compactīs* | *compāctīs* |
| 3.5 | *exōrnanda Orientīs* | *Orientis* |
| 3.13 | *dē rē festīne* | *festīnē* |
| 3.17 | *pulveris ollæ* | *ōllæ* |
| 3.19 | *ūberiōris stīpendii* | *stīpendiī* |
| 3.29 | *cum dēlectā manū* | *dēlēctā* |
| 3.35 | *Dēlectā vērō* | *Dēlēctā* |
| 3.36 | *incitātō remōrum* | *rēmōrum* |
| 3.36 | *interim stratī* | *strātī* |

**Apply:** in `text/L1.xml`, `text/L2.xml`, `text/L3.xml`, each as the table says (each matches once), and the forms rows of the same words.

**Decision:** 2026-12-23, Nathan: "Approve the fixes". Applied.

### 5g. Looked at, and no change recommended

- *decoris* and *decōris*: two words, *decus* and *decor*, used by sense (group 3).
- *hūmor*: long in all four places. *Tæterr-* and *sūc-* are settled by group 1.
- *miserat*, *venīret* / *vēnīret* (10.47, "be sold"), *mālō* / *malō*, *dēcidit* / *dēcīdit*, *levī* / *lēvī*, *lātus* / *latus* and the like differ by sense.

## 6. Layout

1. **Speeches over several sections.** Only Almeida's (4.17–19). The draft opens each section with “ and closes only at the end of 19. Recommended: accept, as the rule for later books.
2. **Rubrum mare.** Raised in 3.3, 7.13, 7.55, 7.57; lower case in 4.2 (*maris rubrī*) and 5.3 (*mare rubrum*). Recommended: raise both.
3. **Titles.** *prætor*, *præfectus*, *quæstor*, *imperātor*, *comes* and *prætōria* (the flagship) are lower case everywhere; *Rēx* stays as printed. Compared with the print on 2026-12-24: *Rēgīna* and *Episcopus* are raised or lowered as Florence prints them, in the settled books too (*rēgīna* lower case in 1.21 and 1.28, as printed), except one: 11.56 *episcopī jussū*, printed *Episcopi*.
   Recommended: both as printed, like *Rēx*, so that one place is raised. (An earlier version of this page proposed raising both throughout, which would also change 1.21 and 1.28.) *Vicārius* is raised only for the Pope (5.26, 8.102) and otherwise lowered: keep.
4. **Heavens and quarters.** *sōl*, *lūna* and *merīdiēs* lower case; *Oriēns*, *Occidēns*, *Septentriō*, *Auster* raised as printed. Book 4 keeps *Merīdiēs* as printed. Recommended: keep.
5. **Printer's stops inside a sentence**, removed or softened: 4.34, 50; 5.6, 9, 13; 6.12, 14; 7.3, 46, 52, 73; 9.3, 13, 52, 56; 11.14, 17, 42, 52, 57, 66, 78. Commas made full stops: 4.17, 18, 48. Stops supplied where the print has none: 7.41, 51, 56 (looked at on the Rome copy, 2026-12-24: no stop is printed in any of them). Recommended: accept.
6. **Direct speech**: 4.10, 17–19, 42; the prayer *O Crux* in a paragraph of its own (5.40); 7.18, 24, 60, 61, and the verse of Ecclesiastes (7.38); 8.26, 33, 79; 10.68; 11.43, 48. Reported speech has no marks. Recommended: accept. By `brief.md` the verse (7.38) should be in italics, not quotation marks.
7. **Words named.** Counted on 2026-12-24: the settled books never put such a word in quotation marks when it is declined as Latin (*quam mandiōcam appellant* 2, *quōs Amōcōs vocant* 1), nor do books 4, 5, 7, 8 and 9. Book 6 does so five times: “martās”, “sabellinās”, “juncōs”, “Lanteās”, “Banconēs”.
   Recommended: plain in these five, and *zalam* (4.14) and *aquās vīvās* (11.46) stay plain. Marks stay on a word cited in its foreign form or as spoken (“Li”, “Pù”, “ychan”, “Valē” in book 6; “tampoi” in book 10; “Citor” in book 11) and on the two titles translated in book 11 (“Mundī umbella”, “Tigrem mundī”).
   (An earlier version of this page proposed marks on *zalam* and *aquās vīvās*.)
8. **Sentences left as Maffei has them**, though the grammar does not close: 6.48 (no verb before *sæva tempestās*), 9.58, 10.39, 11.51. Recommended: keep.
9. **Paragraphs.** About 180 sections are split, none over 250 words; the reason for each is in the rows' notes. Recommended: accept.

The other close calls are marked `edge:` in L.

**Apply:** in L, row L4.2 `maris rubri` → `maris Rubri`, L5.3 `mare rubrum` → `mare Rubrum`; L11.56 `episcopi jussu` → `Episcopi jussu`; take the marks off `martas`, `sabellinas`, `juncos`, `Lanteas`, `Bancones` in book 6; the verse in L7.38 as an italic quotation (`quote`). The rest is in the drafts.

**Decision:** 2026-12-24, Nathan: "Accept as recommended". Applied.

## 7. What was not checked

- **The page.** No page image and no other printing was opened for the reports, beyond the readings already in the transcription summaries.
- **A second reader.** Each draft was read through by the reader who made its calls. The proofread is still to come.
- **Words with one dictionary reading** were read in context, not looked up one by one; books 5 and 9 found wrong ones that way, and the comparison for this page found more. It catches only words that occur elsewhere in another form, so a word wrong everywhere, or met once, still gets through.
- **New names**, for the names list later, counted from the reports' lists: about 60 in book 4, 60 in book 5, 20 in book 6, 100 in book 7, 80 in book 8, 60 in book 9, 105 in book 10 and 90 in book 11, many of them in more than one book. Their identifications are unverified.
- **Notes, places and maps** for these books are not done.
- **The code.** The small pipeline fixes the reports ask for (*Gōā*, *cœnobium*, *jūsjūrandum*, *adjūdicātā*, the *LIB.* headings) are in the working copy already, uncommitted. The headings of books 7–9 read rightly.
- **Later books.** Several rules in group 1 also reach books 12–14; those places were not read.
