# Īcaria Ded (Ded.1–Ded.9): spelling and macrons proposed

Made by `python -m pipeline propose icaria Ded` on 2026-12-25 from `text/orig/Ded.xml`. The draft `text/draft/Ded.xml` already holds every proposal here; each **Apply** line is a sentence or more as printed (lines joined) → as proposed, so `python -m pipeline review check` finds it applied. Not listed one by one: u/v and i/j (the dictionaries' and the i/j rule's), the print's accents dropped, and the dictionaries' one marking of a word. To change a call, write it in `data/decisions/icaria.forms.tsv` (`id word form note`, one occurrence: `L1.12#2` the word's second copy in the section) or in the work's rules (`data/rules/`), then propose again: this file is kept once its Decision is filled in. Totals and every word no source marks: `Ded-propose.md`.

## Ded.1–Ded.9

**Decision:**

0. **Ded.0** (heading) · 33 words
   - small capitals set as a capitalized word: PRAENOBILI → Prænōbilī, AC → ac, STRENVO → strēnuō, IOACHIMO → Jōachīmō, ENZMILLERO → Enzmillerō, WINDHANG → Windhang, PRAGTALL → Pragtall, ET → et, SAXENEGG → Saxenegg, IOANNES → Jōannēs, BISSELIVS → Bisselius, IESV → Jēsū
   - decided (forms.tsv): Prænōbilī, Jōachīmō, Enzmillerō, dē, Kirperg, Windhang, Pragtall, Saxenegg, Īnferiōris, Bisselius, ē, Jēsū
   **Apply:** `icaria:Ded.0` text: `PRAENOBILI, AC STRENVO Domino, Domino IOACHIMO ENZMILLERO, De, et, In Kirperg, WINDHANG, PRAGTALL, ET SAXENEGG, S. Cæs. M. Consiliario, et, Regiminis Inferioris Austriæ Provinciarum, Assessori etc. IOANNES BISSELIVS, è Societate IESV, S. D.` → `Prænōbilī ac strēnuō dominō, dominō Jōachīmō Enzmillerō, dē et in Kirperg, Windhang, Pragtall et Saxenegg, S. Cæs. M. cōnsiliāriō et regiminis Īnferiōris Austriæ prōvinciārum assessōrī etc., Jōannēs Bisselius ē Societāte Jēsū s. d.`

1. **Ded.1** · 45 words
   - spelling, approved rules: tanquam → tamquam, nunquam → numquam, utcunque → utcumque
   - small capitals set as a capitalized word: QVIDVIS → quidvīs, EX → ex, QVOVIS → quōvīs
   - decided (forms.tsv): sinum, prænōbilis, abnāvigat, sī, poēta, multa, fortasse, sēcūrā, diffingitur
   - stem marked from Gaffiot against Wiktionary/Macronizer: tēcum
   **Apply:** `icaria:Ded.1` text: `Libellus iste, qui Viennam ad sinum Tuum (Prænobilis Domine) tanquam in Portum, abnavigat;` → `Libellus iste, quī Viennam ad sinum tuum, prænōbilis domine<note place="foot" n="1">Jōachīmus Enzmiller, jūriscōnsultus, 1600–1678.</note>, tamquam in portum abnāvigat,`
   **Apply:** `icaria:Ded.1` text: `si Poëta foret: Tecum multa fortasse loqueretur; quibus Tu securâ credulitate nunquam insisteres.` → `sī poēta foret, tēcum multa fortasse loquerētur, quibus tū sēcūrā crēdulitāte numquam īnsisterēs.`
   **Apply:** `icaria:Ded.1` text: `Nam, quid vulgò, Vatem inter, et Figulum, interest?` → `Nam quid vulgō vātem inter et figulum interest,`
   **Apply:** `icaria:Ded.1` text: `quorum ab utroque, QVIDVIS EX QVOVIS, utcunque libuerit, fingitur et diffingitur?` → `quōrum ab utrōque quidvīs ex quōvīs, utcumque libuerit, fingitur et diffingitur?`

2. **Ded.2** · 29 words
   - spelling, approved rules: siquid → sī quid, nonnunquam → nōnnumquam
   - spelling, Gaffiot's headword (check): stylum → stilum
   - decided (forms.tsv): hic, labor, abstinentior, prōsā, adstrictā, sē, solūtā
   **Apply:** `icaria:Ded.2` text: `Nunc meus hic Labor, Carminum abstinentior, plerumque Prosâ simplice stylum deducit:` → `Nunc meus hic labor, carminum abstinentior, plērumque prōsā simplice stilum dēdūcit,`
   **Apply:** `icaria:Ded.2` text: `ac, siquid exspatiatur nonnunquam Rhetorum Amplificationibus; nihilominus vulgò tam adstrictâ Veritate se compescit, quàm Solutâ sermonis libertate discurrit.` → `ac sī quid exspatiātur nōnnumquam rhētorum amplificātiōnibus, nihilōminus vulgō tam adstrictā vēritāte sē compescit, quam solūtā sermōnis lībertāte discurrit.`

3. **Ded.3** · 46 words
   - spelling, approved rules: caussas → causās
   - small capitals set as a capitalized word: IOACHIME → Jōachīme, DELPHICA → Delphica
   - decided (forms.tsv): suā, ipsā, tantisper, Jōachīme, Delphica, certa, accessūs, meī, merita, tua
   **Apply:** `icaria:Ded.3` text: `Et, ut Fidei, sub religione suâ peccare veritæ, specimen capias, in ipsa statim opusculi fronte:` → `Et ut fideī, sub religiōne suā peccāre veritæ, specimen capiās in ipsā statim opusculī fronte,`
   **Apply:** `icaria:Ded.3` text: `Sepone, quæso, tantisper, IOACHIME, Palatinas curas: et agnosce, quæ Tibi scribo.` → `sēpōne, quæsō, tantisper, Jōachīme, Palātīnās cūrās et agnōsce, quæ tibi scrībō.`
   **Apply:** `icaria:Ded.3` text: `Videbis; etiam procul Apolline, me DELPHICA tamen, ac Certa, fari:` → `Vidēbis etiam procul Apolline mē Delphica tamen ac certa fārī,`
   **Apply:** `icaria:Ded.3` text: `dum accessûs ad Te mei caussas, ac Merita Tua, delibo.` → `dum accessūs ad tē meī causās ac merita tua dēlībō.`

4. **Ded.4** · 64 words
   - spelling, approved rules: affectûs → adfectūs, Succô → sūcō, colloquiîs → conloquiīs, solertî → sollertī
   - small capitals set as a capitalized word: TV → Tū ×2, SOCIETATI → Societātī
   - decided (forms.tsv): inde, ā, sed, adfectūs, interiōris, penitusque, amīcissimē, sē, sapōre, prūdentis, essēs
   **Apply:** `icaria:Ded.4` text: `TV nostræ SOCIETATI, iam indè propemodum à puero, studuisti;` → `Tū nostræ Societātī jam inde propemodum ā puerō studuistī,`
   **Apply:** `icaria:Ded.4` text: `non litterîs tantùm et disciplinarum haustu: sed affectûs cuiusdam interioris, penitúsque combibiti, Succô;` → `nōn litterīs tantum et disciplīnārum haustū, sed adfectūs cujusdam interiōris penitusque combibitī sūcō,`
   **Apply:** `icaria:Ded.4` text: `qui frequenter (namque memini) familiaribus etiam colloquiîs exundans, amicissimè se profunderet, ac sapore quodam efficacî etiam audientes imbueret.` → `quī frequenter (namque meminī) familiāribus etiam conloquiīs exundāns amīcissimē sē profunderet ac sapōre quōdam efficācī etiam audientēs imbueret.`
   **Apply:** `icaria:Ded.4` text: `TV eiusdem Instituti Collegiîs aliquot, fortunísque domesticis, solertî Themide, promovendis;` → `Tū ejusdem īnstitūtī collēgiīs aliquot fortūnīsque domesticīs sollertī Themide prōmovendīs`
   **Apply:** `icaria:Ded.4` text: `Prudentis Iustitiæ Tuæ sic Rudimenta exercuisti, ut iam tunc Emerito veteranóque Labeoni par esses.` → `prūdentis jūstitiæ tuæ sīc rudīmenta exercuistī, ut jam tunc ēmeritō veterānōque Labeōnī<note place="foot" n="2">Jūriscōnsultus Rōmānus, obiit circā annum 10.</note> pār essēs.`

5. **Ded.5** · 82 words
   - spelling, approved rules: Cœli → cælī
   - small capitals set as a capitalized word: CAESAREAS → Cæsareās, VIENNAE → Viennæ ×2, IVRIS → jūris, PRVDENTIA → prūdentiā, IVRE → jūre, CONSVLTI → cōnsultī, ASTRAEAM → Astræam, LINZII → Linziī
   - decided (forms.tsv): Cæsareās, forō, summa, est, Austriacōrum, immissus, cūrīs, dē, jūris, prūdentiā, male, crēdere, Astræam, esse, sed, Linziī, illīc, sacrīs, bene, impēnsēque
   **Apply:** `icaria:Ded.5` text: `Tuæ tunc Doctrinæ dexteritas, etiam CAESAREAS aures; ac mox VIENNAE oculos implevit.` → `Tuæ tunc doctrīnæ dexteritās etiam Cæsareās aurēs ac mox Viennæ oculōs implēvit.`
   **Apply:** `icaria:Ded.5` text: `Quare Maiestatis, quæ in Forô Terrarum summa est, Consiliîs admotus;` → `Quārē Majestātis, quæ in forō terrārum summa est, cōnsiliīs admōtus`
   **Apply:** `icaria:Ded.5` text: `et Austriacorum Regiminum diversis immissus Curis, sic Eruditionem et occupationes Moribus immiscuisti;` → `et Austriacōrum regiminum dīversīs immissus cūrīs, sīc ērudītiōnem et occupātiōnēs mōribus immiscuistī,`
   **Apply:** `icaria:Ded.5` text: `ut Pietatis interim ac Cœli recordareris: et mortales, de IVRIS-PRVDENTIA malè sentientes, credere cogeres;` → `ut pietātis interim ac cælī recordārēris et mortālēs dē jūris prūdentiā male sentientēs crēdere cōgerēs`
   **Apply:** `icaria:Ded.5` text: `In Hominis IVRE-CONSVLTI Sacrario, ASTRAEAM hodie non Fabulam esse, sed Veritatem.` → `in hominis jūre cōnsultī sacrāriō Astræam hodiē nōn fābulam esse, sed vēritātem.`
   **Apply:** `icaria:Ded.5` text: `Ideo, neque nunc VIENNAE, nec olim LINZII, quamdiu illic eras, prætermittebas;` → `Ideō neque nunc Viennæ nec ōlim Linziī, quamdiū illīc erās, prætermittēbās`
   **Apply:** `icaria:Ded.5` text: `Sacris, ac Religionibus, et inter has, Societati, bene impenséque velle.` → `sacrīs ac religiōnibus et inter hās Societātī bene impēnsēque velle.`

6. **Ded.6** · 23 words
   - spelling, approved rules: caussa → causa
   - decided (forms.tsv): sī, sōla, causa, grandis, ponderōsa
   **Apply:** `icaria:Ded.6` text: `Quæ mihi, si vel sola daretur; colendi Tui caussa grandis offerretur, atque ponderosa;` → `Quæ mihi sī vel sōla darētur, colendī tuī causa grandis offerrētur atque ponderōsa:`
   **Apply:** `icaria:Ded.6` text: `ab homine Societatis, Virum, Religionis huius eximium amatorem, impensiùs honorari.` → `ab homine Societātis virum religiōnis hujus eximium amātōrem impēnsius honōrārī.`

7. **Ded.7** · 28 words
   - spelling, approved rules: Epistolam → epistulam
   - decided (forms.tsv): vērō, ē, longē, scrībere
   **Apply:** `icaria:Ded.7` text: `Privati verò tituli ad Te, (etiam è longinquo) observandum, longè plures;` → `Prīvātī vērō titulī ad tē (etiam ē longinquō) observandum longē plūrēs`
   **Apply:** `icaria:Ded.7` text: `et in cumulum, nullô numerô castigandum, excursuri: nisi meminissem;` → `et in cumulum nūllō numerō castīgandum excursūrī, nisi meminissem`
   **Apply:** `icaria:Ded.7` text: `Epistolam debere me, non, Librum ante Libellum, scribere.` → `epistulam dēbēre mē, nōn librum ante libellum scrībere.`

8. **Ded.8** · 203 words
   - spelling, approved rules: Quoties → Quotiēns, Adolescentiæ → adulēscentiæ, Teipso → tē ipsō, epistolarum → epistulārum
   - spelling, the only known form one alternation away (check): syncera → sincēra
   - small capitals set as a capitalized word: IGNATIVS → Ignātius
   - decided (forms.tsv): decorum, magis, quā, sōlī, sed, quoque, cēreīs, repetīta, nōtitia, commūnis, aura, convīctūs, indīvulsa, frāterna, hōc, familiāris, mixtūra, Pyladem, fidēs, tōtīus, Iīsdem, rosam, tua ×2, meōs, dignissima, Olympicīs, ārīs, vīta, fortassis, vīvō, validē, ita, Cūria, sē, recompōnendōs, ista, sincēra, alternātiō, ā, diphtherīs, meōrum, dēscendere, meārum, sollicitā
   **Apply:** `icaria:Ded.8` text: `Quoties equidem Tuorum décorum recordatione (quod sæpe fit) mulceor:` → `Quotiēns equidem tuōrum decorum recordātiōne (quod sæpe fit) mulceor,`
   **Apply:** `icaria:Ded.8` text: `semper Fortunæ Tuæ, magìs tamen Indoli, gratulor: quâ non Tibi soli prælusisti, sed Mihi quoque profuisti.` → `semper fortūnæ tuæ, magis tamen indolī grātulor, quā nōn tibi sōlī prælūsistī, sed mihi quoque prōfuistī.`
   **Apply:** `icaria:Ded.8` text: `Vetus, et ab unguiculis adhuc cereis, repetita notitia:` → `Vetus et ab unguiculīs adhūc cēreīs repetīta nōtitia,`
   **Apply:** `icaria:Ded.8` text: `tum, Patriæ communis aura: convictus atque contubernij societas indivulsa:` → `tum patriæ commūnis aura, convīctūs atque contuberniī societās indīvulsa,`
   **Apply:** `icaria:Ded.8` text: `Studiorum propemodum fraterna (et hôc ipso dulcior) æqualitas:` → `studiōrum propemodum frāterna (et hōc ipsō dulcior) æquālitās,`
   **Apply:** `icaria:Ded.8` text: `Otiorum perinde, ac negotiorum, familiaris mixtura: maiórque, quàm inter Pyladem Orestémque, Arcanorum fides:` → `ōtiōrum perinde ac negōtiōrum familiāris mixtūra, majorque quam inter Pyladem Orestemque arcānōrum fidēs,`
   **Apply:** `icaria:Ded.8` text: `Denique, Vitæ totius prorsus Academicum consortium; vix me quidquam Ornamentorum Tuorum ignorare sinunt.` → `dēnique vītæ tōtīus prōrsus Acadēmicum cōnsortium vix mē quidquam ōrnāmentōrum tuōrum ignōrāre sinunt.`
   **Apply:** `icaria:Ded.8` text: `Iisdem diu in Hortis, easdem Spinas, eandem Rosam, tractavimus.` → `Iīsdem diū in hortīs eāsdem spīnās, eandem rosam tractāvimus.`
   **Apply:** `icaria:Ded.8` text: `Intervenerunt his, Tuæ Tuorúmque in Me, ac meos, beneficia, dignissima vel Olympicîs Arîs;` → `Intervēnērunt hīs tua<note place="foot" n="3">Ed. 1637: tuæ.</note> tuōrumque in mē ac meōs beneficia, dignissima vel Olympicīs ārīs<note place="foot" n="4">In summō Olympō scrīpta in cinere trāduntur annōs mānsisse.</note>,`
   **Apply:** `icaria:Ded.8` text: `nisi super illas, etiam in Pulvere, scriberetur. Quorum omnium tamen Meritorum, semper apud me princeps punctum tulit, Tua Vita:` → `nisi super illās etiam in pulvere scrīberētur. Quōrum omnium tamen meritōrum semper apud mē prīnceps pūnctum tulit tua vīta,`
   **Apply:** `icaria:Ded.8` text: `quæ Adolescentiæ meæ lubricum (fortassis alioquin in præceps iturum) saluberrimis Exemplîs, et Vivo virtutum retinaculô, validè coërcuit.` → `quæ adulēscentiæ meæ lūbricum (fortassis aliōquin in præceps itūrum) salūberrimīs exemplīs et vīvō virtūtum retināculō validē coercuit,`
   **Apply:** `icaria:Ded.8` text: `donec, ità Numine placidùm disponente, Te Iustinianus, ac post hæc, Curia:` → `dōnec ita nūmine placidum dispōnente, tē Jūstīniānus<note place="foot" n="5">Jūris studium.</note> ac post hæc Cūria,`
   **Apply:** `icaria:Ded.8` text: `Me S. IGNATIVS, (Teipso currentem stimulante) ad se pertraxit:` → `mē S. Ignātius (tē ipsō currentem stimulante) ad sē pertrāxit,`
   **Apply:** `icaria:Ded.8` text: `in Superis olim, quod spero, recomponendos. Ac ne post ista quidem, epistolarum innocens ac syncera, inter Nos, alternatio quievit:` → `in superīs ōlim, quod spērō, recompōnendōs. Ac nē post ista quidem epistulārum innocēns ac sincēra inter nōs alternātiō quiēvit,`
   **Apply:** `icaria:Ded.8` text: `cùm Tu, tantorum à Tribunalium diphtheris, non gravareris, ad Codicillorum Meorum vilitatem descendere:` → `cum tū tantōrum ā tribūnālium diphtherīs nōn gravārēris ad cōdicillōrum meōrum vīlitātem dēscendere,`
   **Apply:** `icaria:Ded.8` text: `cùm neminem hinc ad vos euntium, temerè prætermitteres, cui non rerum mearum desiderium, sollicitâ indagatione, testatum relinqueres.` → `cum nēminem hinc ad vōs euntium temere prætermitterēs, cui nōn rērum meārum dēsīderium sollicitā indāgātiōne testātum relinquerēs.`

9. **Ded.9** · 121 words
   - spelling, approved rules: TEIPSVM → tē ipsum, siquis → sī quis, Succum → sūcum
   - small capitals set as a capitalized word: IOACHIME → Jōachīme, TIBI → tibi, ICARIAM → Īcariam, CLAVIS → clāvis, TEIPSVM → tē ipsum
   - decided (forms.tsv): Jōachīme, intrīcātiōribus, obstrictus, nātīs, gentis, Genus, fortassis, mēnsis, Vacūnās, probē, clāvis, Is, ergō, suīs, sed, timidē, fortasseque, Quantuluscumque, labor, stilī, frūctūs, sī quis, esset
   **Apply:** `icaria:Ded.9` text: `Vide proinde, IOACHIME; quot nodîs, Gordiô intricatioribus, obstrictus TIBI;` → `Vidē proinde, Jōachīme, quot nōdīs Gordiō intrīcātiōribus obstrictus tibi,`
   **Apply:** `icaria:Ded.9` text: `quot Nominibus, Domi natîs, Peregrinæ gentis ICARIAM meam, Tibi debeam?` → `quot nōminibus domī nātīs peregrīnæ gentis Īcariam<note place="foot" n="6">Palātīnātus Superior (hodiē Oberpfalz).</note> meam tibi dēbeam.`
   **Apply:** `icaria:Ded.9` text: `Genus scripti, fortassis nec Gratum omnibus, ideóque Patronô fulciendum:` → `Genus scrīptī fortassis nec grātum omnibus ideōque patrōnō fulciendum,`
   **Apply:** `icaria:Ded.9` text: `nec omnibus Ingratum, propter humani genij Curiositatem; quæ sæpe Nebulas aliquas mavult, quàm, Meridiem:` → `nec omnibus ingrātum propter hūmānī geniī cūriōsitātem, quæ sæpe nebulās aliquās māvult quam merīdiem`
   **Apply:** `icaria:Ded.9` text: `et, Errare non fastidit, dummodo Divinandi campum, per Vocum ignotarum ambages, occupet.` → `et errāre nōn fastīdit, dummodo dīvīnandī campum per vōcum ignōtārum ambāgēs occupet.`
   **Apply:** `icaria:Ded.9` text: `Non semel inter nos, per sollemnes Iulij mensis Vacunas (nam probè recordor) istum CLAVIS indigum, ac pæne Mysticum scribendi Ritum, agitabamus.` → `Nōn semel inter nōs per sollemnēs Jūliī mēnsis Vacūnās<note place="foot" n="7">Vacūna, dea ōtiī; hīc fēriæ.</note> (nam probē recordor) istum clāvis indigum ac pæne mysticum scrībendī rītum agitābāmus.`
   **Apply:** `icaria:Ded.9` text: `Is ergò nunc demum, ex adytis suis, sed timidè, fortasséque non ad votum, procedit.` → `Is ergō nunc dēmum ex adytīs suīs, sed timidē fortasseque nōn ad vōtum, prōcēdit.`
   **Apply:** `icaria:Ded.9` text: `Quantuluscunque tamen Labor; ad alium non debuit ab Auctore, quàm ad TEIPSVM, rectô Dedicationis tramite, proficisci:` → `Quantuluscumque tamen labor ad alium nōn dēbuit ab auctōre quam ad tē ipsum rēctō dēdicātiōnis trāmite proficīscī,`
   **Apply:** `icaria:Ded.9` text: `vt primos Styli fructus ille præcerperet, qui pæne radicem illi vitámque, et (siquis esset) Succum, dictâsset.` → `ut prīmōs stilī frūctūs ille præcerperet, quī pæne rādīcem illī vītamque et (sī quis esset) sūcum dictāsset.`
