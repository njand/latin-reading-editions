# Hist. Ind. Ded (Ded.1–Ded.3): spelling and macrons proposed

Made by `python -m pipeline propose maffei Ded` on 2026-12-24 from `text/orig/Ded.xml`. The draft `text/draft/Ded.xml` already holds every proposal here; each **Apply** line is a sentence or more as printed (lines joined) → as proposed, so `python -m pipeline review check` finds it applied. Not listed one by one: u/v and i/j (the dictionaries' and the i/j rule's), the print's accents dropped, and the dictionaries' one marking of a word. To change a call, write it in `data/decisions/maffei.forms.tsv` (`id word form note`, one occurrence: `L1.12#2` the word's second copy in the section) or in the work's rules (`data/rules/`), then propose again: this file is kept once its Decision is filled in. Totals and every word no source marks: `Ded-propose.md`.

## Ded.1–Ded.3

**Decision:**

0. **Ded.0** (heading) · 3 words
   - small capitals set as a capitalized word: PHILIPPO → Philippō, REGI → Rēgī, CATHOLICO → Catholicō
   **Apply:** `maffei:Ded.0` text: `PHILIPPO REGI CATHOLICO.` → `Philippō Rēgī Catholicō.`

1. **Ded.1** · 77 words
   - small capitals set as a capitalized word: SVPERIORIBVS → Superiōribus
   - decided (forms.tsv): compōnendās, vēnissēs, Catholice, hortāta, tua, est, Hēnrīcī, parī, tōtumque, ā, Jōannis, eō, meā, intervallīs, intercīsa, neglēcta
   - stem marked by a work rule (data/rules/macrons.tsv): narrātiōnis
   **Apply:** `maffei:Ded.1` text: `SVPERIORIBVS annis, cum ad componendas Lusitaniæ res, Olisiponem ipse venisses, Catholice Rex, hortata me tua est Maiestas, vt inchoatam Henrici Regis nomine auunculi tui rerum Indicarum historiam, pari alacritate studioque persequerer.` → `Superiōribus annīs, cum ad compōnendās Lūsītāniæ rēs Olisīpōnem ipse vēnissēs, Catholice Rēx<note place="foot" n="1">Philippus II, Hispāniārum rēx 1556–1598, Lūsītāniæ 1580–1598.</note>, hortāta mē tua est Majestās, ut inchoātam Hēnrīcī<note place="foot" n="2">Lūsītāniæ rēx 1578–1580.</note> Rēgis nōmine, avunculī tuī, rērum Indicārum historiam parī alacritāte studiōque persequerer.`
   **Apply:** `maffei:Ded.1` text: `Feci quod iusseras: totumque contextum narrationis, à primo nauigationum exordio, ad vsque Soceri tui Ioannis eo nomine tertij Regis obitum, pro mea tenuitate perduxi.` → `Fēcī, quod jusserās, tōtumque contextum narrātiōnis ā prīmō nāvigātiōnum exōrdiō ad usque socerī tuī Jōannis<note place="foot" n="3">Lūsītāniæ rēx 1521–1557.</note> eō nōmine tertiī Rēgis obitum prō meā tenuitāte perdūxī.`
   **Apply:** `maffei:Ded.1` text: `Quo longius ne progrederer, annalium exinde series, vt in tantis et rerum motibus, et locorum interuallis, partim intercisa, partim etiam neglecta, prohibuit.` → `Quō longius nē prōgrederer, annālium exinde seriēs, ut in tantīs et rērum mōtibus et locōrum intervallīs, partim intercīsa, partim etiam neglēcta, prohibuit.`

2. **Ded.2** · 92 words
   - spelling, approved rules: qualecunque → quālecumque, Idipsum → Id ipsum
   - spelling, the only known form one alternation away (check): syncera → sincēra
   - decided (forms.tsv): vērō, opus, hoc ×2, quālecumque, receptā, sē, nostra, ūniversa, ā, tua, dē, meaque, summa, ipsa, esse, prīmīs, opibusque, Chrīstiāna, fēlīcibusque, ūnā, ultima, loca, sī, fācunda, splendidave, certē, sincēra, accūrāta
   **Apply:** `maffei:Ded.2` text: `Neque vero mihi diutius deliberandum fuit, cuinam opus hoc qualecunque, recepta iam consuetudine, destinarem.` → `Neque vērō mihi diūtius dēlīberandum fuit, cuinam opus hoc quālecumque, receptā jam cōnsuētūdine, dēstinārem.`
   **Apply:** `maffei:Ded.2` text: `Debebat hoc tuis erga se meritis nostra Societas vniuersa.` → `Dēbēbat hoc tuīs ergā sē meritīs nostra Societās<note place="foot" n="4">Societās Jēsū.</note> ūniversa.`
   **Apply:** `maffei:Ded.2` text: `Idipsum nominatim à me tua de me iudicia, meaque summa in te pietas exigebant.` → `Id ipsum nōminātim ā mē tua dē mē jūdicia meaque summa in tē pietās exigēbant.`
   **Apply:** `maffei:Ded.2` text: `Postremo res loquebatur ipsa, æquum esse, vt cuius in primis virtute opibusque Christiana res nititur, huic potissimum, explorati pijs felicibusque maiorum suorum armis Oceani;` → `Postrēmō rēs loquēbātur ipsa æquum esse, ut cujus in prīmīs virtūte opibusque Chrīstiāna rēs nītitur, huic potissimum explōrātī piīs fēlīcibusque majōrum suōrum armīs Ōceanī;`
   **Apply:** `maffei:Ded.2` text: `aditarum quæ auditæ non erant, gentium; propagatæ vna cum imperio in vltima loca rectæ in Deum fidei, si minus facunda splendidave;` → `aditārum, quæ audītæ nōn erant, gentium; prōpāgātæ ūnā cum imperiō in ultima loca rēctæ in Deum fideī, sī minus fācunda splendidave,`
   **Apply:** `maffei:Ded.2` text: `certe, quoad eius fieri potuit, syncera atque accurata explicatio dicaretur.` → `certē, quoad ejus fierī potuit, sincēra atque accūrāta explicātiō dicārētur.`

3. **Ded.3** · 57 words
   - spelling, Gaffiot's headword (check): cæteris → cēterīs, fœtus → fētūs
   - decided (forms.tsv): Optime, utī, meārum, fētūs, eōs, tūtēlāque, est, immortālis, suī
   **Apply:** `maffei:Ded.3` text: `Quæ me, Rex Optime et Maxime, perpulerunt causæ, vti præ cæteris offerre tibi mearum lucubrationum fœtus auderem;` → `Quæ mē, Rēx Optime et Maxime, perpulērunt causæ, utī præ cēterīs offerre tibi meārum lūcubrātiōnum fētūs audērem,`
   **Apply:** `maffei:Ded.3` text: `eædem, opinor, Clementiam istam fastigio tam excelso parem adducent, vt eos in lucem, sub Augusti nominis tui præsidio tutelaque prodijsse patiare.` → `eædem, opīnor, Clēmentiam istam fastīgiō tam excelsō parem addūcent, ut eōs in lūcem sub augustī nōminis tuī præsidiō tūtēlāque prōdiisse patiāre.`
   **Apply:** `maffei:Ded.3` text: `Quod reliquum est, Maiestatem tuam Deus immortalis ad sui nominis gloriam, et Ecclesiæ catholicæ firmamentum, quam diutissime tueatur incolumem.` → `Quod reliquum est, Majestātem tuam Deus immortālis ad suī nōminis glōriam et Ecclēsiæ catholicæ firmāmentum quam diūtissimē tueātur incolumem.`
