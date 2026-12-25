# The dedication to Philip II: the reading text and notes (proposals)

*Prepared 2026-12-24.* Words, layout and four notes for Ded.1–3. Tried on a copy: `propose` leaves no homograph open, `check` and the tests pass, and no word of the printed text is missing or added.
F, L, N as in the other review pages; O = `rules/orthography.tsv`.

## 1. Words and layout

- *qualecunque* → *quālecumque* (Gaffiot), a new series rule. *Idipsum*, *syncera*, *cæteris*, *fœtus* follow approved rules.
- *Augusti nominis tui* → *augustī*, an adjective here; *Soceri tui* → *socerī*, as the printed *auunculi*. *Rēx Optime et Maxime*, *Majestās*, *Clēmentiam* keep the printed capitals; *Ecclēsiæ catholicæ* as printed.
- In Ded.2 the printed semicolons stay between the three genitives that depend on *explicātiō* (*explōrātī … Ōceanī; aditārum … gentium; prōpāgātæ … fideī*).

**Apply:** O: `qualecunque	qualecumque	word	approved`. F and L: the rows below.

```
Ded.1#1	componendas	compōnendās	ctx
Ded.1#1	uenisses	vēnissēs	ctx
Ded.1#1	catholice	Catholice	ctx
Ded.1#1	hortata	hortāta	ctx
Ded.1#1	tua	tua	ctx
Ded.1#1	est	est	ctx
Ded.1#1	henrici	Hēnrīcī	ctx
Ded.1#1	pari	parī	ctx
Ded.1#1	totumque	totumque	ctx
Ded.1#1	a	ā	ctx: prep.
Ded.1#1	ioannis	Jōannis	ctx
Ded.1#1	eo	eō	ctx
Ded.1#1	mea	meā	ctx
Ded.1#1	interuallis	intervallīs	ctx
Ded.1#1	intercisa	intercīsa	ctx
Ded.1#1	neglecta	neglēcta	ctx
Ded.2#1	uero	vērō	ctx
Ded.2#1	opus	opus	ctx
Ded.2#1	hoc	hoc	ctx
Ded.2#1	qualecunque	quālecumque	Gaffiot quālecumque; as quemcunque, quamcunque → -cumque (no rule yet)
Ded.2#1	recepta	receptā	ctx
Ded.2#2	hoc	hoc	ctx
Ded.2#1	se	sē	ctx
Ded.2#1	nostra	nostra	ctx
Ded.2#1	uniuersa	ūniversa	ctx
Ded.2#1	a	ā	ctx: prep.
Ded.2#1	tua	tua	ctx
Ded.2#1	de	dē	ctx: prep.
Ded.2#1	meaque	meaque	ctx
Ded.2#1	summa	summa	ctx
Ded.2#1	ipsa	ipsa	ctx
Ded.2#1	esse	esse	ctx
Ded.2#1	primis	prīmīs	ctx
Ded.2#1	opibusque	opibusque	ctx
Ded.2#1	christiana	Chrīstiāna	ctx
Ded.2#1	felicibusque	fēlīcibusque	ctx
Ded.2#1	una	ūnā	ctx: adv. or prep.
Ded.2#1	ultima	ultima	ctx
Ded.2#1	loca	loca	ctx
Ded.2#1	si	sī	ctx
Ded.2#1	facunda	fācunda	ctx
Ded.2#1	splendidaue	splendidave	ctx
Ded.2#1	certe	certē	ctx: adv.
Ded.2#1	sincera	sincēra	ctx
Ded.2#1	accurata	accūrāta	ctx
Ded.3#1	optime	Optime	ctx
Ded.3#1	uti	utī	ctx
Ded.3#1	mearum	meārum	ctx
Ded.3#1	fetus	fētūs	ctx
Ded.3#1	eos	eōs	ctx
Ded.3#1	tutelaque	tūtēlāque	ctx
Ded.3#1	est	est	ctx
Ded.3#1	immortalis	immortālis	ctx
Ded.3#1	sui	suī	ctx
```
```
Ded.1	Superioribus annis, cum ad componendas Lusitaniæ res Olisiponem ipse venisses, Catholice Rex, hortata me tua est Majestas, ut inchoatam Henrici Regis nomine, avunculi tui, rerum Indicarum historiam pari alacritate studioque persequerer. Feci, quod jusseras, totumque contextum narrationis a primo navigationum exordio ad usque soceri tui Joannis eo nomine tertii Regis obitum pro mea tenuitate perduxi. Quo longius ne progrederer, annalium exinde series, ut in tantis et rerum motibus et locorum intervallis, partim intercisa, partim etiam neglecta, prohibuit.	edge: avunculi tui between commas (apposition to Henrici, parted from it by nomine); edge: Feci, quod jusseras, : the relative clause marked off (2.4); jusseras: → , (two verbs, one subject); edge: soceri lower case, printed Soceri (avunculi is printed lower case); Majestas as printed, the form of address. One paragraph
Ded.2	Neque vero mihi diutius deliberandum fuit, cuinam opus hoc qualecumque, recepta jam consuetudine, destinarem. Debebat hoc tuis erga se meritis nostra Societas universa. Id ipsum nominatim a me tua de me judicia meaque summa in te pietas exigebant. Postremo res loquebatur ipsa æquum esse, ut cujus in primis virtute opibusque Christiana res nititur, huic potissimum explorati piis felicibusque majorum suorum armis Oceani; aditarum, quæ auditæ non erant, gentium; propagatæ una cum imperio in ultima loca rectæ in Deum fidei, si minus facunda splendidave, certe, quoad ejus fieri potuit, sincera atque accurata explicatio dicaretur.	edge: the printed semicolons kept between the three genitives of explicatio (Oceani; … gentium; … fidei), since the second has commas of its own (2.3); certe; → , (si minus … certe). One paragraph
Ded.3	Quæ me, Rex Optime et Maxime, perpulerunt causæ, uti præ ceteris offerre tibi mearum lucubrationum fetus auderem, eædem, opinor, Clementiam istam fastigio tam excelso parem adducent, ut eos in lucem sub augusti nominis tui præsidio tutelaque prodiisse patiare. Quod reliquum est, Majestatem tuam Deus immortalis ad sui nominis gloriam et Ecclesiæ catholicæ firmamentum quam diutissime tueatur incolumem.	edge: augusti lower case, printed Augusti (an adjective, not the title); Optime et Maxime, Clementiam and Majestatem as printed (forms of address); catholicæ as printed. One paragraph
```

**Decision:** accepted and applied 2026-12-24 (Nathan: "Accept all").

## 2. Four notes

The heading cannot carry a note, so Philip's stands at *Catholice Rēx* in Ded.1. The kings then need no note in books 1–16. Dates: the openings of the English Wikipedia articles, read 2026-12-24.

| Copy | Word | Note | Source |
|---|---|---|---|
| Ded.1#1 | *Rēx* | *Philippus II, Hispāniārum rēx 1556–1598, Lūsītāniæ 1580–1598.* | https://en.wikipedia.org/wiki/Philip_II_of_Spain |
| Ded.1#1 | *Hēnrīcī* | *Lūsītāniæ rēx 1578–1580.* | https://en.wikipedia.org/wiki/Henry,_King_of_Portugal |
| Ded.1#1 | *Jōannis* | *Lūsītāniæ rēx 1521–1557.* | https://en.wikipedia.org/wiki/John_III_of_Portugal |
| Ded.2#1 | *Societās* | *Societās Jēsū.* | the title page |

**Apply:** append to N: the rows of the table (copy, word, note). In `places.tsv`, `first` of *Olisīpō* → `Ded.1`.

**Decision:** accepted and applied 2026-12-24 (Nathan: "Accept all").
