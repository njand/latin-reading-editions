# Īcaria Lect (Lect.1–Lect.12): spelling and macrons proposed

Made by `python -m pipeline propose icaria Lect` on 2026-12-25 from `text/orig/Lect.xml`. The draft `text/draft/Lect.xml` already holds every proposal here; each **Apply** line is a sentence or more as printed (lines joined) → as proposed, so `python -m pipeline review check` finds it applied. Not listed one by one: u/v and i/j (the dictionaries' and the i/j rule's), the print's accents dropped, and the dictionaries' one marking of a word. To change a call, write it in `data/decisions/icaria.forms.tsv` (`id word form note`, one occurrence: `L1.12#2` the word's second copy in the section) or in the work's rules (`data/rules/`), then propose again: this file is kept once its Decision is filled in. Totals and every word no source marks: `Lect-propose.md`.

## Lect.1–Lect.12

**Decision:**

0. **Lect.0** (heading) · 4 words
   - small capitals set as a capitalized word: LECTORI → Lēctōrī, SALVTEM → salūtem, LVCEM → lūcem
   **Apply:** `icaria:Lect.0` text: `LECTORI SALVTEM, et, LVCEM!` → `Lēctōrī salūtem et lūcem!`

1. **Lect.1** · 28 words
   - small capitals set as a capitalized word: SATYRAM → satyram, DENTEM → dentem, LVSINIAM → Lusiniam, ICARIAM → Īcariam
   - decided (forms.tsv): operis, esse, Lusiniam
   **Apply:** `icaria:Lect.1` text: `Iam antè pręmoneo; Fore non paucos, qui ad primum hujus Operis aspectum, exclamaturi sint;` → `Jam ante præmoneō fore nōn paucōs, quī ad prīmum hujus operis aspectum exclāmātūrī sint`
   **Apply:** `icaria:Lect.1` text: `SATYRAM esse, vel, acerbum DENTEM! et; LVSINIAM, trans mare Britannicum volantem, in ICARIAM commigrâsse.` → `satyram esse vel acerbum dentem, et Lusiniam<note place="foot" n="1">Patria Euphormiōnis, quī in Satyricō Jōannis Barclaii nārrat.</note> trāns mare Britannicum volantem in Īcariam commigrāsse.`

2. **Lect.2** · 57 words
   - spelling, approved rules: unquam → umquam, caussas → causās
   - spelling, Gaffiot's headword (check): cęterísque → cēterīsque
   - small capitals set as a capitalized word: SATYRICON → Satyricon, HODOEPORICVM → Hodœporicum
   - decided (forms.tsv): intrōdūcere, rāvim, Satyricon, vēnisse, Rutiliō, Jodocō, Syncērō, licuisse, īdem, nostra, certē, sī
   **Apply:** `icaria:Lect.2` text: `Quibus equidem diffiteri nolim; subinde me sceleratum in sęculum stomachari:` → `Quibus equidem diffitērī nōlim subinde mē scelerātum in sæculum stomachārī`
   **Apply:** `icaria:Lect.2` text: `Novísque sub nominibus, Veterem Censorinum introducere. Nego tamen, et ad ravim usque dejero;` → `novīsque sub nōminibus veterem Cēnsōrīnum intrōdūcere. Negō tamen et ad rāvim usque dējerō`
   **Apply:** `icaria:Lect.2` text: `SATYRICON Auctori unquam in mentem venisse. HODOEPORICVM, nec aliud, scribebam:` → `Satyricon auctōrī umquam in mentem vēnisse. Hodœporicum, nec aliud, scrībēbam;`
   **Apply:** `icaria:Lect.2` text: `quod, qui Rutilio prisco, qui Iodoco Syncero, cęterísque recentibus, licuisse patienter fert;` → `quod quī Rutiliō<note place="foot" n="2">Rutilius Namatiānus, quī sæculō quīntō iter suum in Galliam versibus nārrāvit.</note> prīscō, quī Jodocō Syncērō<note place="foot" n="3">Jūstus Zinzerling, cujus Itinerārium Galliæ annō 1616 ēditum est.</note> cēterīsque recentibus licuisse patienter fert,`
   **Apply:** `icaria:Lect.2` text: `idem et Nostra ferat. quod certè faciet, si Consilij nostri caussas audierit.` → `īdem et nostra ferat. Quod certē faciet, sī cōnsiliī nostrī causās audierit.`

3. **Lect.3** · 103 words
   - spelling, approved rules: quotidie → cotīdiē, assecutus → adsecūtus
   - spelling, Gaffiot's headword (check): stylo → stilō
   - small capitals set as a capitalized word: VERSIVM → Versium, ITER → iter ×2, VERSII → Versiī
   - decided (forms.tsv): Versium, conturbātīs, tōtō, librō, Is, maximē, quodcumque, mediō, exāctā, viā, Pāruī, subsicīvæ, magis, Versiī, meum, cui, sed
   **Apply:** `icaria:Lect.3` text: `Fuit ante quinquennium inter amicos quidam, quem VERSIVM, conturbatîs legitimi Nominis elementîs, toto libro nuncupo.` → `Fuit ante quīnquennium inter amīcōs quīdam, quem Versium<note place="foot" n="4">Vēlum: Servius.</note> conturbātīs lēgitimī nōminis elementīs tōtō librō nuncupō.`
   **Apply:** `icaria:Lect.3` text: `Is, exactione multiplici, tunc maximè calamo intentum, rogavit:` → `Is exāctiōne multiplicī, tunc maximē calamō intentum, rogāvit,`
   **Apply:** `icaria:Lect.3` text: `ut ITER, quodcunque memoriæ insedisset, Romano stylo retractarem;` → `ut iter, quodcumque memoriæ īnsēdisset, Rōmānō stilō retractārem,`
   **Apply:** `icaria:Lect.3` text: `quod, mediô inter plenam Historiam, et strictos Commentarios incessu, specimen otiosis daret;` → `quod mediō inter plēnam historiam et strictōs commentāriōs incessū specimen ōtiōsīs daret,`
   **Apply:** `icaria:Lect.3` text: `quidnam, exactâ viâ longiore, per compendium in memores ceras referrent.` → `quidnam exāctā viā longiōre, per compendium in memorēs cērās referrent.`
   **Apply:** `icaria:Lect.3` text: `Parui tandem, multas inter occupationes: et, quantulum horæ subsecivæ permiserunt, obsecutus sum;` → `Pāruī tandem multās inter occupātiōnēs et quantulum hōræ subsicīvæ permīsērunt, obsecūtus sum,`
   **Apply:** `icaria:Lect.3` text: `non tam rerum necessitati, quàm Amicitiæ, quotidie aures obtundenti:` → `nōn tam rērum necessitātī quam amīcitiæ cotīdiē aurēs obtundentī,`
   **Apply:** `icaria:Lect.3` text: `ac proximum, quod susceperam, ITER consignandum arripui; magìs VERSII votum, quàm Iudicium meum, assecutus:` → `ac proximum, quod suscēperam, iter cōnsignandum arripuī, magis Versiī vōtum quam jūdicium meum adsecūtus,`
   **Apply:** `icaria:Lect.3` text: `cuj plura procul dubio, politioráque debebantur. Intrà Nominum quidem Tenebras, sed nihil extra Veritatem, incessi.` → `cui plūra procul dubiō polītiōraque dēbēbantur. Intrā nōminum quidem tenebrās, sed nihil extrā vēritātem incessī.`

4. **Lect.4** · 71 words
   - spelling, approved rules: negligerentur → neglegerentur
   - small capitals set as a capitalized word: QVOD → Quod, VIDIMVS → vīdimus, QVOD → quod, AVDIVIMVS → audīvimus, POLALTVM → Polaltum, THEANGELVM → Theangelum, SIC → sīc
   - decided (forms.tsv): suspicācēs, hōc, Polaltum, Theangelum, quoque, ā, notā, inde, prōtrītaque, gesta, sī
   **Apply:** `icaria:Lect.4` text: `Quare desinant suspicaces interrogare; Fictorémne potiùs, an Historicum, profitear?` → `Quārē dēsinant suspicācēs interrogāre, fictōremne potius an historicum profitear.`
   **Apply:** `icaria:Lect.4` text: `QVOD VIDIMVS, QVOD AVDIVIMVS, oculati auritíque testes produximus.` → `Quod vīdimus, quod audīvimus, oculātī aurītīque testēs prōdūximus.`
   **Apply:** `icaria:Lect.4` text: `Et leguntur in hoc Libello non pauci, præter POLALTVM et THEANGELVM superstites;` → `Et leguntur in hōc libellō nōn paucī præter Polaltum<note place="foot" n="5">Vēlum: Th. Pallotus.</note> et Theangelum<note place="foot" n="6">Vēlum: Ph. Marius.</note> superstitēs,`
   **Apply:** `icaria:Lect.4` text: `qui me, ad Scrupulum usque Veracem, confitebuntur. Vindicare me quoque, à figmentorum nota, possunt quædam hinc indè Vilia, protritáque, ac vix Narrationis molestiam promerentia.` → `quī mē ad scrūpulum usque vērācem cōnfitēbuntur. Vindicāre mē quoque ā figmentōrum notā possunt quædam hinc inde vīlia prōtrītaque ac vix nārrātiōnis molestiam prōmerentia.`
   **Apply:** `icaria:Lect.4` text: `Quæ tamen ideo non fastidivi: quoniam SIC, nec aliter, gesta;` → `Quæ tamen ideō nōn fastīdīvī, quoniam sīc nec aliter gesta`
   **Apply:** `icaria:Lect.4` text: `Veritatem, si negligerentur, jam aliquo fulcro destitutam reliquissent.` → `vēritātem, sī neglegerentur, jam aliquō fulcrō dēstitūtam relīquissent.`

5. **Lect.5** · 50 words
   - spelling, approved rules: siquid → sī quid
   - decided (forms.tsv): ipsa, abjectiōra, magisque, prōterenda, Anemonis, scabiōsissimī, Alitophilī, Tamiam, maris, ē, spūmā, algā, prōjectius, ita, conculcātius, esse
   **Apply:** `icaria:Lect.5` text: `Nolim tamen usque adeò hæc ipsa Vilia quisquam æstimet;` → `Nōlim tamen usque adeō hæc ipsa vīlia quisquam æstimet,`
   **Apply:** `icaria:Lect.5` text: `ut non abjectiora, magísque proterenda fateatur, Hypogææ antra, Anemonis adulterantem Vxorem, scabiosissimi Alitophili Tamiam et Amaryllidem, ac siquid aliud, Maris è spuma natum, nunc aut olim, omni algâ projectiùs sordescit.` → `ut nōn abjectiōra magisque prōterenda fateātur Hypogææ antra, Anemonis adulterantem uxōrem, scabiōsissimī Alitophilī<note place="foot" n="7">Sub hōc nōmine continuātiō Satyricī Barclaii annō 1624 ēdita est.</note> Tamiam et Amaryllidem, ac sī quid aliud maris ē spūmā nātum nunc aut ōlim omnī algā prōjectius sordēscit.`
   **Apply:** `icaria:Lect.5` text: `Libidinum enim argumentîs, ut nihil vulgatius, ità nihil conculcatius, esse potest.` → `Libīdinum enim argūmentīs ut nihil vulgātius, ita nihil conculcātius esse potest.`

6. **Lect.6** · 38 words
   - small capitals set as a capitalized word: CLAVEM → clāvem, ICARIAE → Īcariæ, BENNONE → Bennōne, ICARIAS → Īcariās
   - decided (forms.tsv): Vidēris, ā, poscere, Bennōne, sī, Īcariās, thalassographīs
   **Apply:** `icaria:Lect.6` text: `Vidéris, antequam Lectionem ordiaris, à me CLAVEM poscere, ad ICARIAE pandendas Fores.` → `Vidēris, antequam lēctiōnem ōrdiāris, ā mē clāvem poscere ad Īcariæ pandendās forēs.`
   **Apply:** `icaria:Lect.6` text: `Ignosce mihi, Lector: non habeo, non possum dare.` → `Ignōsce mihi, lēctor: nōn habeō, nōn possum dare.`
   **Apply:** `icaria:Lect.6` text: `cum BENNONE, in vndas projeci: ac, si roges, In quásnam illas?` → `Cum Bennōne<note place="foot" n="8">Episcopus Misnēnsis, quī fertur clāvēs templī in Albim jacī jussisse.</note> in undās prōjēcī; ac sī rogēs: “In quāsnam illās?”,`
   **Apply:** `icaria:Lect.6` text: `In ICARIAS; quę omnibus Thalassographis sunt notissimæ.` → `in Īcariās, quæ omnibus thalassographīs sunt nōtissimæ.`

7. **Lect.7** · 79 words
   - spelling, approved rules: assecutio → adsecūtiō
   - small capitals set as a capitalized word: ICARIAE → Īcariæ ×2
   - decided (forms.tsv): chōrographica, tabula, urbis, amnis, sī ×2, contuleris, tōtam, occupāveris, huic, Aristotelis, Ergō, fēlīx, est, adsecūtiō
   **Apply:** `icaria:Lect.7` text: `Superest unicum, quô te juvem: ICARIAE scilicet chorographica Tabula;` → `Superest ūnicum, quō tē juvem, Īcariæ scīlicet chōrographica tabula,`
   **Apply:** `icaria:Lect.7` text: `quam etiam adijcio, limitibus, urbibus, fluminibus, atque ipsîs adeò Gradibus, distinctissimam.` → `quam etiam adjiciō, līmitibus, urbibus, flūminibus atque ipsīs adeō gradibus distīnctissimam.`
   **Apply:** `icaria:Lect.7` text: `Vnicæ Vrbis, aut Amnis unici propriô deprehensô nomine, si deinceps situm situi, locúmque loco contuleris;` → `Ūnicæ urbis aut amnis ūnicī propriō dēprehēnsō nōmine, sī deinceps situm situī locumque locō contuleris,`
   **Apply:** `icaria:Lect.7` text: `jam totam Provinciam occupaveris. Quin, si Geographiam vel eminus salutâsti, Globum accedis terrestrem?` → `jam tōtam prōvinciam occupāveris. Quīn, sī geōgraphiam vel ēminus salūtāstī, globum accēdis terrestrem`
   **Apply:** `icaria:Lect.7` text: `et intrà Gradum 49. et 50. indagas, quæ Terrarum hujc ICARIAE respondeat?` → `et intrā gradum 49 et 50 indāgās, quæ terrārum huic Īcariæ respondeat?`
   **Apply:** `icaria:Lect.7` text: `Ego pro te Homeri Pediculos, et Aristotelis Euripum, depaciscor;` → `Ego prō tē Homērī pēdiculōs<note place="foot" n="9">Fertur Homērus ænigma dē pēdiculīs nōn solvisse et mærōre periisse.</note> et Aristotelis Eurīpum<note place="foot" n="10">Fertur Aristotelēs, cum Eurīpī æstum explicāre nōn posset, in eum sē jēcisse.</note> dēpacīscor,`
   **Apply:** `icaria:Lect.7` text: `nisi difficultatis nodum, adhuc ante Noctem, extríces. Ergò Tabulæ felix est assecutio.` → `nisi difficultātis nōdum adhūc ante noctem extrīcēs. Ergō tabulæ fēlīx est adsecūtiō.`

8. **Lect.8** · 17 words
   - decided (forms.tsv): alia, persōnārumque, nōmina, satis
   **Apply:** `icaria:Lect.8` text: `Sunt alia quædam, Locorum Personarúmque, extra Chorographiam, nomina;` → `Sunt alia quædam locōrum persōnārumque extrā chōrographiam nōmina,`
   **Apply:** `icaria:Lect.8` text: `quæ pæne vix ipse satìs teneo. vereor, ne effluant!` → `quæ pæne vix ipse satis teneō. Vereor, nē effluant.`

9. **Lect.9** · 34 words
   - spelling, Gaffiot's headword (check): duntaxat → dumtaxat
   - decided (forms.tsv): nōnnūlla, commūtātīs, disturbāta, sī, Polaltus, Ilibessus, Arcondus, Alcorus, Therulānus, Lūciānus, Histor, Pilsia, Brigenorma, Pilsiam, Līpsiam, Arcondum, Conradum, alia
   **Apply:** `icaria:Lect.9` text: `In his nonnulla, commutatìs duntaxat litterulìs disturbata, deprehendi possunt;` → `In hīs nōnnūlla commūtātīs dumtaxat litterulīs disturbāta dēprehendī possunt,`
   **Apply:** `icaria:Lect.9` text: `si scrutaberis. Ejusmodi sunt, Versius, Polaltus, Ilibessus, Arcondus, Alcorus, Therulanus, Lucianus, Histor, Pilsia, Brigenorma.` → `sī scrūtāberis. Ejusmodī sunt Versius, Polaltus, Ilibessus, Arcondus, Alcorus, Therulānus, Lūciānus, Histor, Pilsia, Brigenorma<note place="foot" n="11">Vēlum: Alcorus est Carolus, Therulānī Lutherānī, Lūciānus Calvīnus, Histor Belgicus, Brigenorma Norimberga.</note>.`
   **Apply:** `icaria:Lect.9` text: `Quid vetat, Pilsiam, tibi fieri Lipsiam? Arcondum, Conradum?` → `Quid vetat Pilsiam tibi fierī Līpsiam, Arcondum Conradum,`
   **Apply:** `icaria:Lect.9` text: `alia aliter reperiri?` → `alia aliter reperīrī?`

10. **Lect.10** · 27 words
   - decided (forms.tsv): mediæ, puta, Synandrōn, virōrum, Lithōdia, Saxonia, Tripolis, Praga, Laura, Athēnāis, Ingolstadium, Dilinga
   **Apply:** `icaria:Lect.10` text: `Sunt quædam, mediæ cujusdam molestiæ; Puta, Synandron; quem, Virorum sacram congregationem, licet interpreteris.` → `Sunt quædam mediæ cujusdam molestiæ: puta Synandrōn, quem virōrum sacram congregātiōnem licet interpretēris.`
   **Apply:** `icaria:Lect.10` text: `Sic Lithodia, Saxonia: Tripolis, Praga: Laura, Carthusia: Athenáis, Ingolstadium:` → `Sīc Lithōdia Saxonia, Tripolis Praga, Laura Carthusia, Athēnāis Ingolstadium,`
   **Apply:** `icaria:Lect.10` text: `Pelicani Lyceum, Dilinga, tibi fiant.` → `Pelicānī Lycēum Dilinga tibi fīant.`

11. **Lect.11** · 28 words
   - spelling, Gaffiot's headword (check): cætera → cētera
   - decided (forms.tsv): mōlis, operis, cētera, Sedē, dispexeris, pāgellā, sēparātā, sī, placet
   **Apply:** `icaria:Lect.11` text: `Vltimæ molis et operis sunt cætera: in quibus suadeo, Conjecturîs utaris;` → `Ultimæ mōlis et operis sunt cētera, in quibus suādeō conjectūrīs ūtāris`
   **Apply:** `icaria:Lect.11` text: `et Divinatorem agas. Sede, et unguem rode: cúmque omnia dispexeris;` → `et dīvīnātōrem agās. Sedē et unguem rōde, cumque omnia dispexeris,`
   **Apply:** `icaria:Lect.11` text: `sic in Pagella separata, si placet, scribe.` → `sīc in pāgellā sēparātā, sī placet, scrībe:`

12. **Lect.12** · 68 words
   - spelling, Gaffiot's headword (check): cæteris → cēterīs
   - decided (forms.tsv): Hannibal, Aquilōnāris, sī ×4, Suecus, fortasse, Vinariēnsis, alius ×5, Sudermannus, Leontarchus, comes, Lovenstainius, Neachillēs, Pappenhemius, Tampierius, Essæus, Fortasse, Essæarchus, Druida, Fortassis, nōn rēgulāris
   **Apply:** `icaria:Lect.12` text: `Annibal Aquilonaris. Quid si, Rex Svecus? aut fortasse Dux Vinariensis?` → `Hannibal Aquilōnāris. Quid sī rēx Suecus? Aut fortasse dux Vinariēnsis?`
   **Apply:** `icaria:Lect.12` text: `aut alius?Alaricus. Quid si, Gustavus Sudermannus? aut alius ex posteris Alarici?` → `Aut alius?</p> <p>Alarīcus. Quid sī Gustavus Sudermannus? Aut alius ex posterīs Alarīcī?`
   **Apply:** `icaria:Lect.12` text: `Leontarchus. Quid si, Rex Bohemiæ, propter Albi Leonis Insignia?` → `</p> <p>Leontarchus. Quid sī rēx Bohēmiæ propter albī leōnis īnsignia?`
   **Apply:** `icaria:Lect.12` text: `aut Comes Lövvenstainius? aut quivis alius?Neachilles. Quid si, Invictissimus Dux Tillius?` → `Aut comes Lovenstainius? Aut quīvīs alius?</p> <p>Neachillēs. Quid sī invictissimus dux Tillius?`
   **Apply:** `icaria:Lect.12` text: `aut Pappenhemius? aut Tampierius? aut alius?Essæus. Fortasse, Monachus, aut Religiosus alius.` → `Aut Pappenhemius? Aut Tampierius<note place="foot" n="12">Henrīcus Duval, comes Dampierre, obiit 1620.</note>? Aut alius?</p> <p>Essæus. Fortasse monachus aut religiōsus alius.`
   **Apply:** `icaria:Lect.12` text: `Essæarchus. Forsitan Religiosorum gubernator.Druida. Fortassis Canonicus. aut Sacerdos, nonregularis.` → `</p> <p>Essæarchus. Forsitan religiōsōrum gubernātor.</p> <p>Druida. Fortassis canonicus. Aut sacerdōs nōn rēgulāris.`
   **Apply:** `icaria:Lect.12` text: `Sic in cæteris.` → `</p> <p>Sīc in cēterīs.`
