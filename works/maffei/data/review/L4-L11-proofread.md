# Books 4–11: the proofread (proposals)

*Prepared 2026-12-24.* Each draft was read against `text/orig/` by a reader who had not seen how it was made (one reader per book), and compared word by word by script. **No word is missing or added in any of
the eight books.** Then every form of books 1–11 was compared by script with Gaffiot's headwords. Each find was looked at again in its sentence. All of this was tried on a copy: `propose` leaves no homograph open, `check` passes for books 1–11,
the tests pass, and only the words below change. O = `rules/orthography.tsv`, M = `data/rules/macrons.tsv`, F and L = the forms and layout rows.

## 1. Stems where Gaffiot has a different quantity (23 stems)

`brief.md`: Gaffiot decides stems and hidden quantities. In these the draft had taken Wiktionary's or Morpheus's: *nārrāre, nūptiæ, trīduum, vēndere, dēesse, ūsūrpāre, favīlla, palūstris, quōrsum, retrōrsum,
āxilla, sejūnctus, ejūrāre, acrior, mātrona, īnfestus, secius*. The rows also hold for books 12–16. (The Castellio Bible has *trīduum, nūptiæ, vēndere, dēesse*; that is not changed here. *Usque* keeps its short *u*, as `brief.md` says.)

**Apply:** append to M, `approved`:
```
narr	narr
enarr	ēnarr
nupti	nupti
tridu	tridu
deer	deer
deess	deess
vend	vend
divend	dīvend
usurp	ūsurp
favill	favill
palustr	palustr
quorsum	quorsum
retrorsum	retrorsum
axill	axill
sejunct	sējūnct
ejurat	ējūrāt
crisp	crisp
matron	mātrōn
infest	īnfēst
laterici	laterīci
vibic	vībīc
secius	sēcius
acr	ācr
comissabund	cōmīssābund
```

**Decision:** 2026-12-24, Nathan: "Accept all". Applied.

## 2. Spellings and words to join or divide

*Cēnāculum, prēlum, ræda, fētor, factīcius, pædor, pirum* are Gaffiot's headwords; *aspersit* follows *aspersus*, *trīcēsimus* follows *trīcēsimō*, *simul atque* follows *simul ac*, *sī quid* follows *nē quid*.
*Tamdiū*: a rule carried over from the Castellio Bible writes a printed *tamdiu* apart, while our own rule joins a printed *tandiu*; Gaffiot has one word.

**Apply:** O: remove the row `tamdiu → tam diu`; append, `approved`:
```
cænaculi	cenaculi	word
prælo	prelo	word
rhedæ	rædæ	word
foetor	fetor	stem
fætor	fetor	word
adspersit	aspersit	word
factitias	facticias	word
factitii	facticii	word
pedore	pædore	word
pyri	piri	word
pyro	piro	word
trigesimus	tricesimus	word
siquid	si quid	word
simulatque	simul atque	word
nescioquem	nescio quem	word
tam diu	tamdiu	phrase
iam diu	jamdiu	phrase
haud quaquam	haudquaquam	phrase
præter quam quod	præterquam quod	phrase
```
In L, the same words.

**Decision:** 2026-12-24, Nathan: "Accept all". Applied.

## 3. Wrong forms (sense, case or quantity)

| Section | Draft | Proposed | Why |
|---|---|---|---|
| 4.43 | *īnsciō Sequeria* | *Sequeriā* | ablative absolute |
| 4.59 | *ab Timoja* | *Timojā* | ablative |
| 5.31 | *cæruleās luteāsque* | *lūteāsque* | "yellow", among colours; *luteus* is "muddy" |
| 5.40 | *“O Crux”* | *“Ō Crux”* | as *ō signum* after it |
| 7.2 | *ingentī … lætitia* | *lætitiā* | ablative |
| 7.47 | *residente rūrsus* | *resīdente* | "sinking back", against *ēlātō* |
| 7.47 | *in summō læve* | *lēve* | "smooth" |
| 7.49 | *Æthiopās* | *Æthiopas* | Greek accusative, as in books 1–3 |
| 7.56 | *ægrē servātā* | *servāta* | neuter plural with *quæ* |
| 7.72 | *supervenisset* | *supervēnisset* | pluperfect |
| 8.28 | *quī suā seque ipsum tuērī* | *sua sēque* | "his own possessions and himself" |
| 8.69 | *sarmentōrum facēs, oblitōs naphthā* | *fascēs oblitōs* | *oblitōs* is masculine: "bundles of brushwood smeared with naphtha". Florence and Cologne (its OCR) have *faces*; corrected with a note |
| 9.52, 55 | *Rafi* | *Rafī* | genitive |
| 10.5 | *cæsaque māteria* | *cæsāque māteriā* | the reading accepted in `L4-L11-questions.md` 3, which the draft did not have |
| 10.5 | *cottiæ* | *cotiæ* | a boat; one *t*, as printed |
| 10.51 | *rompheam* | *romphæam* | printed with *æ* |
| 11.25 | *relegātur in Indiam* | *relēgātur* | "is banished" |
| 11.53 | *Lūsītānīs … līberātis* | *līberātīs* | dative participle |
| 4.10, 4.13, 7.71, 8.28, 8.57, 9.6, 11.77, 11.79 | *seque* | *sēque* | *sē* + *-que* |

**Apply:** in F, set or append (and `sēque` wherever the drafts have `seque`):
```
L4.43#1	sequeria	Sequeriā
L4.59#1	timoia	Timojā
L5.31#1	luteasque	lūteāsque
L7.56#1	seruata	servāta
L7.2#1	laetitia	lætitiā
L7.72#1	superuenisset	supervēnisset
L7.49#1	aethiopas	Æthiopas
L7.47#1	residente	resīdente
L7.47#1	laeue	lēve
L8.28#1	sua	sua
L8.28#1	seque	sēque
L8.57#1	seque	sēque
L9.52#1	rafi	Rafī
L9.55#1	rafi	Rafī
L10.5#1	caesaque	cæsāque
L10.5#1	materia	māteriā
L10.5#1	cotiae	cotiæ
L10.51#1	rompheam	romphæam
L8.69#1	faces	fascēs
L11.53#1	liberatis	līberātīs
L11.25#1	relegatur	relēgātur
L4.45#1	iamdiu	jamdiū
L9.22#1	iamdiu	jamdiū
L5.40#1	o	Ō
L9.32#1	nescioquem	nesciō quem
```

**Decision:** 2026-12-24, Nathan: "Accept all". Applied.

## 4. Punctuation

**Apply:** in L:
```
L5.40	conditam Crucem, sine fine defixis in cælum oculis, Lusitanorum → conditam Crucem sine fine defixis in cælum oculis Lusitanorum
L5.30	Persona, præcipue regio quæstore → Persona præcipue, regio quæstore
L5.30	extremo spiritu, Persona → extremo spiritu Persona
L5.32	Gens aeneo colore, fuso capillo robur → Gens, aeneo colore, fuso capillo, robur
L4.40	ut, primus quisque → ut primus quisque
L6.47	egressi primo, ne → egressi, primo, ne
L6.35	sectæ Mahometanæ totius → sectæ Mahometanæ, totius
L8.64	terram quadratum, primo lateri → terram, quadratum primo lateri
L8.64	postremo lapideæ structuræ, sæptum → postremo lapideæ structuræ sæptum
L8.26	“Quandoquidem viri nobiles,” → “Quandoquidem, viri nobiles,”
L8.10	conloquia conscripti → conloquia, conscripti
L9.24	jubetque, appropinquanti → jubetque appropinquanti
L10.66	defuncto marito sese → defuncto marito, sese
L8.69	sarmentorum faces, oblitos → sarmentorum fasces oblitos
L10.5	cottiæ → cotiæ
```

**Decision:** 2026-12-24, Nathan: "Accept all". Applied.

## 5. The same corrections in settled books 1–3 (27 places)

They follow from 1–3 above; not yet in a release.

**Apply:** in `text/L1.xml`, `L2.xml`, `L3.xml`, each matched once:
```
L1	nārrātiō nostra → narrātiō nostra
L1	conquīsītiōne tam diū → conquīsītiōne tamdiū
L1	persevērantia nōn dēesset → persevērantia nōn deesset
L1	nē dēesset → nē deesset
L1	lætitiam dēesset → lætitiam deesset
L1	palūstris et → palustris et
L1	saltūs retrōrsum → saltūs retrorsum
L1	seque celerī → sēque celerī
L2	lātēque dīvēnditur → lātēque dīvenditur
L2	Cajusia pyra → Cajusia pira
L2	īmō pyrō → īmō pirō
L2	Pyrō prætereā → Pirō prætereā
L2	Trīduum ipsum → Triduum ipsum
L2	fēminīs ūsūrpantur → fēminīs ūsurpantur
L2	et ūsūrpandī → et ūsurpandī
L2	manūs seque → manūs sēque
L2	expōneret seque → expōneret sēque
L2	petīvit, seque → petīvit, sēque
L3	ac palūstrēs → ac palustrēs
L3	ejūrātā per → ējūrātā per
L3	auctōritāte sejūnctī → auctōritāte sējūnctī
L3	superstitiōnis ūsūrpant → superstitiōnis ūsurpant
L3	ruunt, seque → ruunt, sēque
L3	Simulatque ēvānēscente → Simul atque ēvānēscente
L3	per trīduum → per triduum
L3	passim seque → passim sēque
L3	Acriōre inde → Ācriōre inde
```

**Decision:** 2026-12-24, Nathan: "Accept all". Applied.

## 6. Looked at, and no change recommended

- *decimīs*, *decimās*, "tithes" (6.34): Gaffiot has *decima* and *decuma*; the rules leave the noun as printed. *Arabēs* beside *Arabas*: as the settled books.
- Capitals that vary in the print (*Occidente* / *occidente*, *Septentriō* / *septentriōne*, *Syrtim* / *syrtēs*): as printed.
- For the names list: *Persona* (5.30), *Pyrēneum* (8.10), *Chinacutiales* and *Cutiales* (9.43, 45), *Turotō* and *Turutum* (10.24, 45).
