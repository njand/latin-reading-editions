# The dedication and Lectori: the reading text, for approval (gate 2)

*Prepared 2026-12-25. Drafts: `text/draft/Ded.xml` and `Lect.xml`, built by `propose` with everything below in them; both pass the TEI check.*

**Six decisions.** "Accept as recommended" covers all six.

**How it was made.** About 1,450 words. I read both pieces through against the print and decided 336 forms in context (`data/decisions/icaria.forms.tsv`) and the punctuation of all 23 sections and the two headings (`icaria.layout.tsv`). One proofreader who had not seen my reasoning then
read the draft against the print, word by word: no word omitted, added or changed in sense; one macron and eight punctuation points, all taken.

## For your decision

### 1. A misprint corrected: *Tuæ* → *tua* (Ded.8)

*Intervenerunt his, Tuæ Tuorúmque in Me, ac meos, beneficia*: *tuæ* is clear in both copies, but only *tua* agrees with *beneficia*. **Recommended: correct, with the note *Ed. 1637: tuæ.***

**Decision:** accepted (Nathan, 2026-12-25: "Accept all six").

### 2. The printed text's heading: one mark

The dedication's heading breaks *Austriæ* over two lines (*Au-* / *striæ*). The approved printed text has the hyphen and a line break, but not the mark that the word runs on, because `orig` did not handle a broken word in a heading. No letter changes. `pipeline/orig.py` now does it (test added; rebuilding `Lect`, `Ic` and
three of Maffei's books gives the same files). **Recommended: accept.**

**Apply:** `icaria:Ded.0` orig: `Inferioris Au-<lb/>striæ` → `Inferioris Au<lb break="no" rend="hyphen"/>striæ`

**Decision:** accepted (Nathan, 2026-12-25: "Accept all six").

### 3. Capitals

Bissel capitalizes for emphasis throughout (*Nunc meus hic Labor, Carminum abstinentior*). The style rules capitalize nothing for emphasis. **Recommended: lower them**, as drafted, for the whole work, keeping names, *Societās* and *Cūria*. The printed text keeps every capital.
*Alternative:* keep those that seem to carry a joke or a personification, which would need a judgment at almost every line.

**Decision:** accepted (Nathan, 2026-12-25: "Accept all six").

### 4. Spelling of a few words

**Recommended:**
- *cui*, *huic* for the printed *cuj*, *hujc*;
- *Hannibal* for *Annibal* (the classical form, as in Maffei); it is Bissel's name for the king of Sweden and will recur;
- *satyram* kept, not *satiram*, for the echo of *Satyricon* in the next section (Gaffiot lists both);
- *Lovenstainius* for *Lövvenstainius* (*vv* for w);
- *jūre cōnsultī* and *jūris prūdentiā* as two words for the hyphened *IVRE-CONSVLTI*, *IVRIS-PRVDENTIA*;
- *Kalend.* for *Calend.*

**Decision:** accepted (Nathan, 2026-12-25: "Accept all six").

### 5. Twenty notes

Brief and in Latin. A name from the author's key is explained by the formula ***Vēlum: Servius.*** (to be explained once in the front matter).

| Section | Word | Note | Source |
|---|---|---|---|
| Ded.1 | *domine* | Jōachīmus Enzmiller, jūriscōnsultus, 1600–1678. | German Wikipedia, *Joachim Enzmilner* (born at Babenhausen, 21 Feb. 1600; died 21 May 1678; "Jurist"). Bissel was born there too: *patriæ commūnis* |
| Ded.4 | *Labeōnī* | Jūriscōnsultus Rōmānus, obiit circā annum 10. | Wikipedia, *Marcus Antistius Labeo* (died AD 10 or 11) |
| Ded.8 | *tua* | Ed. 1637: tuæ. | the page, both copies |
| Ded.8 | *ārīs* | In summō Olympō scrīpta in cinere trāduntur annōs mānsisse. | Wikipedia, *Mount Olympus*, reporting Plutarch: writing left in the ashes was found intact years later |
| Ded.8 | *Jūstīniānus* | Jūris studium. | sense of the passage: he left law for the Jesuits, Enzmiller for the court |
| Ded.9 | *Īcariam* | Palātīnātus Superior (hodiē Oberpfalz). | `editions.md` (the survey) |
| Ded.9 | *Vacūnās* | Vacūna, dea ōtiī; hīc fēriæ. | Wikipedia, *Vacuna* |
| Ded.10 | *Ilibessum* | Nōmen auctōris litterīs trānspositīs: BISSELIVM. | the letters themselves; the *Velum* says only *Quidam homo* |
| Lect.1 | *Lusiniam* | Patria Euphormiōnis, quī in Satyricō Jōannis Barclaii nārrat. | Wikipedia, *John Barclay (poet)* (*Euphormionis Lusinini Satyricon*). **Inference:** that *Lusinia* is taken from *Lusininus* |
| Lect.2 | *Rutiliō* | Rutilius Namatiānus, quī sæculō quīntō iter suum in Galliam versibus nārrāvit. | Wikipedia, *Rutilius Claudius Namatianus* |
| Lect.2 | *Syncērō* | Jūstus Zinzerling, cujus Itinerārium Galliæ annō 1616 ēditum est. | search extracts: ADB *Zinzerling* (Jodocus Sincerus), catalogue records of 1616 |
| Lect.3 | *Versium* | Vēlum: Servius. | the *Velum* |
| Lect.4 | *Polaltum* | Vēlum: Th. Pallotus. | the *Velum* |
| Lect.4 | *Theangelum* | Vēlum: Ph. Marius. | the *Velum* |
| Lect.5 | *Alitophilī* | Sub hōc nōmine continuātiō Satyricī Barclaii annō 1624 ēdita est. | search extracts: Deutsche Digitale Bibliothek (*Alitophili Veritatis lacrymae, sive Euphormionis Lusinini continuatio*), Eton College catalogue (1624) |
| Lect.6 | *Bennōne* | Episcopus Misnēnsis, quī fertur clāvēs templī in Albim jacī jussisse. | Wikipedia, *Benno of Meissen* (keys thrown into the Elbe) |
| Lect.7 | *pēdiculōs* | Fertur Homērus ænigma dē pēdiculīs nōn solvisse et mærōre periisse. | search extracts (the lives of Homer) |
| Lect.7 | *Eurīpum* | Fertur Aristotelēs, cum Eurīpī æstum explicāre nōn posset, in eum sē jēcisse. | search extracts (a legend, doubted already in the 17th century) |
| Lect.9 | *Brigenorma* | Vēlum: Alcorus est Carolus, Therulānī Lutherānī, Lūciānus Calvīnus, Histor Belgicus, Brigenorma Norimberga. | the *Velum* |
| Lect.12 | *Tampierius* | Henrīcus Duval, comes Dampierre, obiit 1620. | search extracts: Wikipedia, *Henri Duval, Count of Dampierre* (died Oct. 1620) |

Left out, because I found no source or the reader can do without: *comes Lovenstainius*, *Hypogææ*, *Anemonis*, *Tamiam* (probably people in the 1624 continuation of Barclay: not checked), Tilly and Pappenheim, *secundum et alterum Plīnium*. *Omnī algā prōjectius* echoes Virgil, *Ecl.* 7.42 (*prōjectā vīlior algā*, found in the corpus): no
note proposed.

**Decision:** accepted (Nathan, 2026-12-25: "Accept all six").

### 6. The text

**Recommended: settle both** (*approved for now*).

**Decision:** accepted (Nathan, 2026-12-25: "Accept all six").

## Calls worth a look

- **Ded.7** *epistulam dēbēre mē, nōn librum ante libellum scrībere*: "that I owe a letter, not a book before the booklet".
- **Ded.8** *nisi super illās etiam in pulvere scrīberētur*: impersonal, "were it not that even on those one writes in dust".
- **Lect.3** *Pāruī* ("I obeyed"), not *parvī*; **Lect.7** *pēdiculōs* ("lice"), not *pediculōs* ("little feet"); **Lect.6** *vidēris* ("you seem"), all from the sense, the last also from the print's accent.
- **Names:** invented names keep unmarked stems unless Greek or a rule marks them (*Lithōdia*, *Synandrōn*, *Neachillēs*, *Therulānus*).
- **Shared macron rules** gained *dējerō*, *Trajānus* and *Majīs*; no word of Maffei's settled text has any of these stems in the old form, and its EPUB and the PDF's source are unchanged.

## The text

### The dedication

> **Prænōbilī ac strēnuō dominō, dominō Jōachīmō Enzmillerō, dē et in Kirperg, Windhang, Pragtall et Saxenegg, S. Cæs. M. cōnsiliāriō et regiminis Īnferiōris Austriæ prōvinciārum assessōrī etc., Jōannēs Bisselius ē Societāte Jēsū s. d.**
>
> *1* Libellus iste, quī Viennam ad sinum tuum, prænōbilis domine<sup>1</sup>, tamquam in portum abnāvigat, sī poēta foret, tēcum multa fortasse loquerētur, quibus tū sēcūrā crēdulitāte numquam īnsisterēs. Nam quid vulgō vātem inter et figulum interest, quōrum ab utrōque quidvīs ex quōvīs, utcumque libuerit, fingitur et diffingitur?
>
> *2* Nunc meus hic labor, carminum abstinentior, plērumque prōsā simplice stilum dēdūcit, ac sī quid exspatiātur nōnnumquam rhētorum amplificātiōnibus, nihilōminus vulgō tam adstrictā vēritāte sē compescit, quam solūtā sermōnis lībertāte discurrit.
>
> *3* Et ut fideī, sub religiōne suā peccāre veritæ, specimen capiās in ipsā statim opusculī fronte, sēpōne, quæsō, tantisper, Jōachīme, Palātīnās cūrās et agnōsce, quæ tibi scrībō. Vidēbis etiam procul Apolline mē Delphica tamen ac certa fārī, dum accessūs ad tē meī causās ac merita tua dēlībō.
>
> *4* Tū nostræ Societātī jam inde propemodum ā puerō studuistī, nōn litterīs tantum et disciplīnārum haustū, sed adfectūs cujusdam interiōris penitusque combibitī sūcō, quī frequenter (namque meminī) familiāribus etiam conloquiīs exundāns amīcissimē sē profunderet ac sapōre quōdam efficācī etiam audientēs imbueret. Tū ejusdem īnstitūtī collēgiīs aliquot fortūnīsque domesticīs sollertī Themide prōmovendīs prūdentis jūstitiæ tuæ sīc rudīmenta exercuistī, ut jam tunc ēmeritō veterānōque Labeōnī<sup>2</sup> pār essēs.
>
> *5* Tuæ tunc doctrīnæ dexteritās etiam Cæsareās aurēs ac mox Viennæ oculōs implēvit. Quārē Majestātis, quæ in forō terrārum summa est, cōnsiliīs admōtus et Austriacōrum regiminum dīversīs immissus cūrīs, sīc ērudītiōnem et occupātiōnēs mōribus immiscuistī, ut pietātis interim ac cælī recordārēris et mortālēs dē jūris prūdentiā male sentientēs crēdere cōgerēs in hominis jūre cōnsultī sacrāriō Astræam hodiē nōn fābulam esse, sed vēritātem. Ideō neque nunc Viennæ nec ōlim Linziī, quamdiū illīc erās, prætermittēbās sacrīs ac religiōnibus et inter hās Societātī bene impēnsēque velle.
>
> *6* Quæ mihi sī vel sōla darētur, colendī tuī causa grandis offerrētur atque ponderōsa: ab homine Societātis virum religiōnis hujus eximium amātōrem impēnsius honōrārī.
>
> *7* Prīvātī vērō titulī ad tē (etiam ē longinquō) observandum longē plūrēs et in cumulum nūllō numerō castīgandum excursūrī, nisi meminissem epistulam dēbēre mē, nōn librum ante libellum scrībere.
>
> *8* Quotiēns equidem tuōrum decorum recordātiōne (quod sæpe fit) mulceor, semper fortūnæ tuæ, magis tamen indolī grātulor, quā nōn tibi sōlī prælūsistī, sed mihi quoque prōfuistī. Vetus et ab unguiculīs adhūc cēreīs repetīta nōtitia, tum patriæ commūnis aura, convīctūs atque contuberniī societās indīvulsa, studiōrum propemodum frāterna (et hōc ipsō dulcior) æquālitās, ōtiōrum perinde ac negōtiōrum familiāris mixtūra, majorque quam inter Pyladem Orestemque arcānōrum fidēs, dēnique vītæ tōtīus prōrsus Acadēmicum cōnsortium vix mē quidquam ōrnāmentōrum tuōrum ignōrāre sinunt. Iīsdem diū in hortīs eāsdem spīnās, eandem rosam tractāvimus. Intervēnērunt hīs tua<sup>3</sup> tuōrumque in mē ac meōs beneficia, dignissima vel Olympicīs ārīs<sup>4</sup>, nisi super illās etiam in pulvere scrīberētur. Quōrum omnium tamen meritōrum semper apud mē prīnceps pūnctum tulit tua vīta, quæ adulēscentiæ meæ lūbricum (fortassis aliōquin in præceps itūrum) salūberrimīs exemplīs et vīvō virtūtum retināculō validē coercuit, dōnec ita nūmine placidum dispōnente, tē Jūstīniānus<sup>5</sup> ac post hæc Cūria, mē S. Ignātius (tē ipsō currentem stimulante) ad sē pertrāxit, in superīs ōlim, quod spērō, recompōnendōs. Ac nē post ista quidem epistulārum innocēns ac sincēra inter nōs alternātiō quiēvit, cum tū tantōrum ā tribūnālium diphtherīs nōn gravārēris ad cōdicillōrum meōrum vīlitātem dēscendere, cum nēminem hinc ad vōs euntium temere prætermitterēs, cui nōn rērum meārum dēsīderium sollicitā indāgātiōne testātum relinquerēs.
>
> *9* Vidē proinde, Jōachīme, quot nōdīs Gordiō intrīcātiōribus obstrictus tibi, quot nōminibus domī nātīs peregrīnæ gentis Īcariam<sup>6</sup> meam tibi dēbeam. Genus scrīptī fortassis nec grātum omnibus ideōque patrōnō fulciendum, nec omnibus ingrātum propter hūmānī geniī cūriōsitātem, quæ sæpe nebulās aliquās māvult quam merīdiem et errāre nōn fastīdit, dummodo dīvīnandī campum per vōcum ignōtārum ambāgēs occupet. Nōn semel inter nōs per sollemnēs Jūliī mēnsis Vacūnās<sup>7</sup> (nam probē recordor) istum clāvis indigum ac pæne mysticum scrībendī rītum agitābāmus. Is ergō nunc dēmum ex adytīs suīs, sed timidē fortasseque nōn ad vōtum, prōcēdit. Quantuluscumque tamen labor ad alium nōn dēbuit ab auctōre quam ad tē ipsum rēctō dēdicātiōnis trāmite proficīscī, ut prīmōs stilī frūctūs ille præcerperet, quī pæne rādīcem illī vītamque et (sī quis esset) sūcum dictāsset.
>
> *10* Admittēs proinde fronte nōn āversā pudīcam neque sine verēcundō vēlō appārēre audentem Īcariam. Numquam tū nec ab istīs quidem Mūsīs aliēnum supercilium portāstī. Et quid aliēnum dīcō? Etiam in penetrālia quondam intrāstī, nec Latiō tantum, sed etiam Hellade cōnspicuus, Marōnis Hippocrēnēn et Tulliī fluenta usque ad corōnam et laurum bibistī. Quis scit, an nōn etiamnum ā Trajānō tuō dīgredientem tē, secundum et alterum Plīnium, possint subinde pugillārēs et silvæ nostræ redivīvā voluptāte vellicāre, ut sānctum cēnseās fūrtum aliquid interdum negōtiīs ēreptum bonīs litterīs dare, quod mox fortiōre nervō Cūriæ restituās? Certē quidem vel ideō nōmen tuum Īcariæ vestibulō præfīxī, ut scīrent intrantēs ista gestōrum breviāria doctīs potissimum et occupārī suētīs lēctōribus, id est tibi tuīque similibus, esse scrīpta, quippe quī nōssent intellegere plūra quam legere. Ilibessum<sup>8</sup> igitur tuum, sī volvere vacābit, cognōsce; sī nōn vacābit, saltem nē oblīvīscere. Satis tibi lēctus erō, sī animō vetere commendātus ac dīlēctus. Valē.
>
> Ingolstadiī, Kalend. Majīs, annō M DC XXXVII.

### Lectori

> **Lēctōrī salūtem et lūcem!**
>
> *1* Jam ante præmoneō fore nōn paucōs, quī ad prīmum hujus operis aspectum exclāmātūrī sint satyram esse vel acerbum dentem, et Lusiniam<sup>1</sup> trāns mare Britannicum volantem in Īcariam commigrāsse.
>
> *2* Quibus equidem diffitērī nōlim subinde mē scelerātum in sæculum stomachārī novīsque sub nōminibus veterem Cēnsōrīnum intrōdūcere. Negō tamen et ad rāvim usque dējerō Satyricon auctōrī umquam in mentem vēnisse. Hodœporicum, nec aliud, scrībēbam; quod quī Rutiliō<sup>2</sup> prīscō, quī Jodocō Syncērō<sup>3</sup> cēterīsque recentibus licuisse patienter fert, īdem et nostra ferat. Quod certē faciet, sī cōnsiliī nostrī causās audierit.
>
> *3* Fuit ante quīnquennium inter amīcōs quīdam, quem Versium<sup>4</sup> conturbātīs lēgitimī nōminis elementīs tōtō librō nuncupō. Is exāctiōne multiplicī, tunc maximē calamō intentum, rogāvit, ut iter, quodcumque memoriæ īnsēdisset, Rōmānō stilō retractārem, quod mediō inter plēnam historiam et strictōs commentāriōs incessū specimen ōtiōsīs daret, quidnam exāctā viā longiōre, per compendium in memorēs cērās referrent. Pāruī tandem multās inter occupātiōnēs et quantulum hōræ subsicīvæ permīsērunt, obsecūtus sum, nōn tam rērum necessitātī quam amīcitiæ cotīdiē aurēs obtundentī, ac proximum, quod suscēperam, iter cōnsignandum arripuī, magis Versiī vōtum quam jūdicium meum adsecūtus, cui plūra procul dubiō polītiōraque dēbēbantur. Intrā nōminum quidem tenebrās, sed nihil extrā vēritātem incessī.
>
> *4* Quārē dēsinant suspicācēs interrogāre, fictōremne potius an historicum profitear. Quod vīdimus, quod audīvimus, oculātī aurītīque testēs prōdūximus. Et leguntur in hōc libellō nōn paucī præter Polaltum<sup>5</sup> et Theangelum<sup>6</sup> superstitēs, quī mē ad scrūpulum usque vērācem cōnfitēbuntur. Vindicāre mē quoque ā figmentōrum notā possunt quædam hinc inde vīlia prōtrītaque ac vix nārrātiōnis molestiam prōmerentia. Quæ tamen ideō nōn fastīdīvī, quoniam sīc nec aliter gesta vēritātem, sī neglegerentur, jam aliquō fulcrō dēstitūtam relīquissent.
>
> *5* Nōlim tamen usque adeō hæc ipsa vīlia quisquam æstimet, ut nōn abjectiōra magisque prōterenda fateātur Hypogææ antra, Anemonis adulterantem uxōrem, scabiōsissimī Alitophilī<sup>7</sup> Tamiam et Amaryllidem, ac sī quid aliud maris ē spūmā nātum nunc aut ōlim omnī algā prōjectius sordēscit. Libīdinum enim argūmentīs ut nihil vulgātius, ita nihil conculcātius esse potest.
>
> *6* Vidēris, antequam lēctiōnem ōrdiāris, ā mē clāvem poscere ad Īcariæ pandendās forēs. Ignōsce mihi, lēctor: nōn habeō, nōn possum dare. Cum Bennōne<sup>8</sup> in undās prōjēcī; ac sī rogēs: “In quāsnam illās?”, in Īcariās, quæ omnibus thalassographīs sunt nōtissimæ.
>
> *7* Superest ūnicum, quō tē juvem, Īcariæ scīlicet chōrographica tabula, quam etiam adjiciō, līmitibus, urbibus, flūminibus atque ipsīs adeō gradibus distīnctissimam. Ūnicæ urbis aut amnis ūnicī propriō dēprehēnsō nōmine, sī deinceps situm situī locumque locō contuleris, jam tōtam prōvinciam occupāveris. Quīn, sī geōgraphiam vel ēminus salūtāstī, globum accēdis terrestrem et intrā gradum 49 et 50 indāgās, quæ terrārum huic Īcariæ respondeat? Ego prō tē Homērī pēdiculōs<sup>9</sup> et Aristotelis Eurīpum<sup>10</sup> dēpacīscor, nisi difficultātis nōdum adhūc ante noctem extrīcēs. Ergō tabulæ fēlīx est adsecūtiō.
>
> *8* Sunt alia quædam locōrum persōnārumque extrā chōrographiam nōmina, quæ pæne vix ipse satis teneō. Vereor, nē effluant.
>
> *9* In hīs nōnnūlla commūtātīs dumtaxat litterulīs disturbāta dēprehendī possunt, sī scrūtāberis. Ejusmodī sunt Versius, Polaltus, Ilibessus, Arcondus, Alcorus, Therulānus, Lūciānus, Histor, Pilsia, Brigenorma<sup>11</sup>. Quid vetat Pilsiam tibi fierī Līpsiam, Arcondum Conradum, alia aliter reperīrī?
>
> *10* Sunt quædam mediæ cujusdam molestiæ: puta Synandrōn, quem virōrum sacram congregātiōnem licet interpretēris. Sīc Lithōdia Saxonia, Tripolis Praga, Laura Carthusia, Athēnāis Ingolstadium, Pelicānī Lycēum Dilinga tibi fīant.
>
> *11* Ultimæ mōlis et operis sunt cētera, in quibus suādeō conjectūrīs ūtāris et dīvīnātōrem agās. Sedē et unguem rōde, cumque omnia dispexeris, sīc in pāgellā sēparātā, sī placet, scrībe:
>
> *12* Hannibal Aquilōnāris. Quid sī rēx Suecus? Aut fortasse dux Vinariēnsis? Aut alius?
>
> Alarīcus. Quid sī Gustavus Sudermannus? Aut alius ex posterīs Alarīcī?
>
> Leontarchus. Quid sī rēx Bohēmiæ propter albī leōnis īnsignia? Aut comes Lovenstainius? Aut quīvīs alius?
>
> Neachillēs. Quid sī invictissimus dux Tillius? Aut Pappenhemius? Aut Tampierius<sup>12</sup>? Aut alius?
>
> Essæus. Fortasse monachus aut religiōsus alius.
>
> Essæarchus. Forsitan religiōsōrum gubernātor.
>
> Druida. Fortassis canonicus. Aut sacerdōs nōn rēgulāris.
>
> Sīc in cēterīs.
>
> *13* Jamque valē, benevole lēctor, et meō in hīs labōre tuōque intellēctū fēlīx perfruere.
