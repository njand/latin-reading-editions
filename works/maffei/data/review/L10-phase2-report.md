# L10: words and layout (report)

Part 1 (words) and part 2 (layout) are done for all 71 sections. `propose --force` runs, `check maffei L10` is ok, 0 homographs. Books 1–3 still check ok and the 87 tests pass with the pipeline changes below.
The whole draft was read through once after layout. No page image was opened: evidence is the approved printed text, the dictionaries and the sense.

## 0. Pipeline changes in this copy (needed for these results; nothing else depends on the copy)
- `pipeline/propose.py` `apply_stems`: a stem row that is the whole name keeps a long ending (ā Malācā, ab Gōā). Same fix as wL6 (wL4, 5, 7, 11 have variants of it).
- `pipeline/propose.py`, decided forms: `ë` in a decided form means two vowels, no ligature (Aroëzius → Aroezius, Aërium → Aerium).
- `pipeline/macrons.py` `jv`: jūsjūrandum (same line as wL7), and *per-* + *iuc-* (perjūcunda).
The versions before are in `L10/before/`.

## 1. Questions, with recommendations
**Spelling not covered by a rule (set through extra.py, each to Gaffiot's form or books 1–3's)**
1. arcto → artō (4); suppellex, suppellectili → supellex, supellectilī (4, 70); cœcus → cæcus (10); utranque → utramque (13); iusiurandum → jūsjūrandum (15); assueverant → adsuēverant (27); precium → pretium (45); tentandæ → temptandæ (53); cœmentitias → cæmentīciās (57); Periucunda → Perjūcunda (61); quamcunque → quamcumque (69); nequid → nē quid (41, 60); idipsum → id ipsum (12, 45); millequingenti → mīlle quīngentī (10). Recommend all.
2. aliquandiu kept as in books 1–3 (Gaffiot has only aliquamdiū). peracerbe → peracerbē (18): Gaffiot gives only the adjective.
3. **Aroezius** (19×): the printed text always writes *oe* apart here, though it uses the œ ligature elsewhere (cœcus, mœnia), so I set two vowels, not Arœzius. Recommend; other books with the name should agree.
4. **Aerius** (39, 49, 55–57; the king Hairun): set as two vowels, no macrons. The page's *Ae* proves nothing (it prints Aegypti too). Recommend.
5. eīque (10, 36): book 3 (L3.6) has settled *eique* unmarked, books 1–3 otherwise eī. Recommend eīque, and a proposal for L3.6.

**Printer's slips corrected**
6. Pæcipuum → Præcipuum (2), præcipti → præcipitī (28), difficulatibus → difficultātibus (68), vestigalium → vectīgālium (71); *alter,, alter* loses its doubled comma (61).
7. L10.27 *certam … partem … convehendum curavit*: convehendam is expected. Left as printed; not checked on the page. Recommend checking the page first.

**Two readings possible**
8. L10.70 late cecīdit "cut down" (printed *cæcidit*). L10.5 cæsaque māteriā, abl. with onustæ (could be nom., a further thing burnt).
9. L10.13 inter eōs tumultūs (plural after inter). L10.65 opīmī et propinquī reditūs, gen. of quality (or nom. pl. in apposition: the same letters and marks).
10. L10.35 pūblicī pecūlātūs pāverant, from pāscō. L10.40 sævā … coortā procellā, abl. absolute.
11. L10.23 allectōs "lured" but L10.63 adlēctōs "chosen". L10.67 excitus with short i (Gaffiot gives both).
12. L10.11 cis Cōrī prōmunturium: marked as in books 1–3.

**Layout calls that could go the other way**
13. Titles lowered: prætor, præfectus, quæstor, and vicārius (34, 47; a church title, so the least certain), sēminārium (63), deōrum of idols (61). Kept: Episcopus, Episcopāle, Omnipotentem, Rēx, Rēgīna. Raised: Chrīstō Dominō (52).
14. L10.39 *quæ … cum tenderet … satellites*: the relative has no verb; left as Maffei's.
15. L10.28 ends with a full stop although the reported speech of L10.29 follows (a colon could stand).
16. L10.41 Vaigamanō, Vaigeō as two names (no comma in the print).
17. L10.59 *præcipua ejus lītoris habent oppida*: taken in apposition to the three names.
18. L10.68 the speech is direct, in one paragraph with its frame. L10.44 the allusion to Matthew 7 has no quotation marks.
The rest are marked `edge:` in the layout rows.

## 2. New proper names without marks (stems unmarked, endings marked)
Identifications marked * are from general knowledge or the context, unverified.
- Portuguese: Nonnius Acunia (governor, Nuno da Cunha*); Antonius, Hector, Didacus, Jacobus Silveria; Garzia; Georgius Castrius, Franciscus Castrius; Menesius; Gomezius Arius; Petrus Fernandus; Consalvus Pereria, Joannes Pereria; Fernandus Lupius (vicar); Vincentius Fonseca; Tristanus Ataidius (Tristão de Ataíde*); Velosus; Franciscus Alvarus, Simon Vasæus (priests); Pintus; Simon Sodreus; Antonius Galvanus (António Galvão*); Fernandus Vinagrius (priest); Jacobus Lupius Azevedius; Joannes Focatia; Jordanes Freita. Arius and Focatia are names, not Arīus or Focātia as the dictionaries read them.
- Castilians: Fernandus (15). 
- Moluccan rulers and nobles: Almansor, Rades (Cacil Rades), Boleifes, Boahates, Aialus, Tabaria, Aerius, Aroezius (regent of Ternate), Vaiacus, Vaidua, Tamaranus, Bojus (Boium: a man, not the Boii), Catabrunus, Geilolius. *Cacil* is a title*.
- Others: Solimanus, Mustafa, Sofar, Nizamalucus, Azedecan, Idalcan, Zufolarinus, Carnabecus.
- Places, Moluccas and east: Ternate, Tidor, Bacianius (king of Bacan*), Geilolum, Maurica and Morum (the Moro coast; not mōrum), Zamafum, Maquienum, Tolocum, Turotum, Tabona, Momoja, Turutum, Palatia, Calamata, Gicum, Banda, Amboinum, Ativa, Mantelum (not mantēlum), Nucivelis, Papuæ, Vaigamanum, Vaigeum, Quibibium, Mincimbum, Macazar, Celebii, Cetiganum, Siliganum, Mindanaum, Siriagum, Butuanius, Pimilaranus, Camiguinus, Borneum, Java.
- Places, India and west: Cambaia, Ciaulum, Rainelum, Surratum, Damanum, Agazinum, Bombainum, Tanahensis, Naiteæ (a people), Mangalor, Narsinga, Meca, Adenum, Camaranum, Ponda, Bardes-, Salset-, Raciolum, Bardor, Decanii.
- Suffixes marked: Ciaulānus, Rainelānus, Raciolānus, Momojānus, Bardesiānus, Salsetānus, Tanahēnsis, Ternatēnsis, Tidorēnsis, Macazarēnsis.

## 3. Paragraph splits (none of the sections is over 250 words)
L10.8 Hīsce rēbus; 10 Cēterum; 15 Ad ea; 17 Quæ rēs; 24 Eō cāsū; 33 Intereā; 39 Cēterum Ataidius; 44 Hāc ōrātiōnis; 52 Ibi Galvanus; 53 Eam occāsiōnem; 56 Hāc maximē; 60 Hōc tam secundō; 63 Intereā Galvanus.

## 4. Not finished or not checked
- Notes to the text (names, places, events) are not drafted.
- No page image was read, so the slips in 6 and 7 rest on the approved printed text alone.
- The section word lists in `data/review/L10-NN.md` carry the dictionary's spelling respellings; I looked down their lists (all look right) but did not look each one up.
