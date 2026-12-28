# Vowel lengths of common words: the evidence

*2026-12-27. Nathan: "shouldn't deesse have a long e in the first syllable? Let's double check all of these against the best evidence." Every general stem rule of Maffei was looked up again: Gaffiot 2016 (G), Wiktionary (W), Macronizer (M) and Lewis & Short (LS) through the local tool; Wiktionary's articles; and C. E. Bennett, The Latin Language (1907), ch. 3, "Hidden quantity" (B; alatius.com/latin/bennetthidden.html, read as far as *gignō* in §53, so not *norma*). The rules are in `rules/macrons.tsv`.*

**What metre can show** (Nathan: "use that to help disambiguate vowel lengths, and make sure your results scan correctly"): the length of a vowel before a vowel or one consonant. Before two consonants the syllable is long either way, so *vēndere, quōrsum, palūstris, favīlla* rest on formation, inscriptions and the Romance languages. The lines were read in the corpus (`latin attest`) and scanned both ways (`pipeline/tests/test_scansion.py`).

**What Gaffiot's silence means.** Before one consonant or a vowel Gaffiot marks short vowels too (*fŭrĭa*, *dĕorsum*), so the unmarked vowels of *deesse* and *tridŭum* say nothing about the length. The rules made of them read the silence as "short". Before two consonants an unmarked vowel may fairly be read as short.

## Long, against the rule we had (Nathan, 2026-12-27: "Apply all")

| Word | G | Others | Evidence |
|---|---|---|---|
| *dēesse, dēest, dēerat* | unmarked; notes that the poets count *-ee-* as *ē* (quoted on latindiscussion.org) | W, M long | **The metre.** Statius has it in two syllables, the first long: *Harmoni\|am: nūl\|līs dē\|est sua \| fābula \| mēnsīs* (Theb. 8, 236) and *dēest ser\|vitiō …* (11, 276); neither line scans with *dĕest* or *dēst*. Elsewhere the two vowels are one long syllable (Lucr. 1, 44; Catull. 64, 151; Verg. Aen. 7, 262, listed in LS) |
| *trīduum* | unmarked | W, M, LS long | **The metre.** Martial 2, 6: *sī tōtus tibi trīduō legātur*, a hendecasyllable only with *trī-*. The like *bīduum* is long in G itself |
| *vēndere, dīvēndere* | *vend-* | W, M, B long | from *vēnum dō*, and G has *vēnumdō*; Spanish *vender*, without *ie*, points to a long *e* |
| *quōrsum, retrōrsum* | *-orsum* | W, M long; B *quōrsum* | *quō-vorsum*; G itself has *prōrsus, rūrsus, sūrsum, intrōrsum, dextrōrsum* |
| *palūstris* | *palust-* | W, M, B long | from *palūs, palūdis* |
| *favīlla* | *favilla* | M, B long; W, LS short | an inscription, FAVILLA with the tall I (CIL V 3143), and the Romance forms (both in B) |

*Icaria* already has the last four long.

## Disputed, and Gaffiot kept

| Word | For the other view |
|---|---|
| *nuptiæ* | *nūpt-* in B and Lewis; de Vaan and the Romance forms have it short |
| *ūsurpō* | *ūsūrpō* in W, M, B; the second vowel is attested nowhere |
| *axilla* | *āxilla* in W and B, on Priscian |
| *circumvallō* | *vāll-* in W, M and B, on one inscription for *vallum* and one name |
| *crispus* | long in one inscription; the Romance forms have it short |
| *aspernor* | *āsp-* in W and B, by etymology only |
| *narrō* | long in M and in one inscription, NÁRREM (B); W has both. **Nathan, 2026-12-27: "Yes, always use narr-."** |
| *laterīcius* | short in W and M; long in G and LS |

## Confirmed

*mātrōna, īnfēstus* (inscription INFÉSTI), *īnstīllō* (Romance), *vāstus, vībīcēs, ācris, sēcius, sējūnctus, ējūrō, cōnspīrō, periocha, norma, astūtus, chīrurgus, cōmīssābundus*.
