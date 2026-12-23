# Maffei book 2: the proofread (proposals)

*Prepared 2026-12-23. All thirteen items accepted and applied the same day; the draft came out identical to the trial.* The last step of phase 2 before gate 2: the draft
`text/draft/L2.xml`, with its 17 notes, read against the printed text `text/orig/L2.xml`. The brief is
`L2-proofread-brief.md`. Two readers took one half each (L2.1–26, L2.27–52), one after the other. Neither found a word
left out or added.

**Thirteen items: 29 changes in book 2 and 4 in settled book 1** (items 8–11). "Accept as recommended" covers all
thirteen.

**How it was checked.** All the changes were made on a copy of the project by one script (`proof2-apply.py`, in the
session scratchpad), which checks that each replaced string matches exactly once. On the copy `propose maffei L2 --force`
ran, `check` passed for books 1 and 2, and all 87 tests passed. The new draft differs from the present one in the 29
places named here and nowhere else, and no homograph is left undecided.

The evidence is the answer of `python -m pipeline latin macron`, which was run again on the readers' finds; Gaffiot's
text is not copied. Files: F = `data/decisions/maffei.forms.tsv` (`id word form note`),
L = `data/decisions/maffei.layout.tsv` (column 2 of the section's row), M = `data/rules/macrons.tsv`,
O = `rules/orthography.tsv`, B1 = `text/L1.xml`. Every new or changed row's note ends `(L2-proofread.md <item>)`; a
row of O has the note `Maffei L2 (Nathan, L2-proofread.md <item>): <reason>`.

## Wrong word or form

### 1. *rēgiō* → *regiō* (2.3, 2.4, 2.51)

The noun *regiō* "region". *Rēgiō* is a form of the town *Rēgium* or of the adjective *rēgius* "royal". The three places
are *ā quibus regiō sānctæ Crucis … dicta*, *Regiō fermē tōta … amœna est* and *ea quoque Malabārica est regiō*.

**Apply:** in F, the form of `L2.3#1 regio` and `L2.51#1 regio` from `rēgiō` to `regiō`, and of `L2.4#1 regio` from `Rēgiō` to `Regiō`.

**Decision:** 2026-12-23, Nathan: "Accept as recommended". Applied.

### 2. *solēsque* → *sōlēsque* (2.4)

"Suns", the object of *reddunt*. *Solēs* is "you are accustomed".

**Apply:** in F, `L2.4#1 solesque`: `solēsque` → `sōlēsque`.

**Decision:** 2026-12-23, Nathan: "Accept as recommended". Applied.

### 3. *interitūs* → *interitus* (2.19)

*tot vel cārōrum vel fortium virōrum interitus … compēnsārī minimē posse vidērētur*: the verb is singular, so the
subject is too, and *tot* goes with *virōrum*.

**Apply:** in F, `L2.19#1 interitus`: `interitūs` → `interitus`.

**Decision:** 2026-12-23, Nathan: "Accept as recommended". Applied.

### 4. *bellisque* → *bellīsque* (2.23)

*vetustāte bellīsque dīrutam*, "ruined by age and wars".

**Apply:** in F, `L2.23#1 bellisque`: `bellisque` → `bellīsque`.

**Decision:** 2026-12-23, Nathan: "Accept as recommended". Applied.

### 5. *dēcidere* → *dēcidēre* (2.47)

*tabulāta … in aquam magnō sonitū dēcidēre; partim … permultī ingentem pavōrem … intulēre*: a perfect, "fell", beside
*intulēre*, not an infinitive.

**Apply:** in F, `L2.47#1 decidere`: `dēcidere` → `dēcidēre`.

**Decision:** 2026-12-23, Nathan: "Accept as recommended". Applied.

### 6. Two commas (2.12)

- *ad summam, bēluīs quam hominibus propiōrēs*: "in short"; the print has the comma, and without it *summam* runs into *bēluīs*.
- *līberālium artium disciplīnās, in vīcōs et oppida contribūtī*: the print has a semicolon. *In vīcōs* belongs to
  *contribūtī*, not to *disciplīnās*.

**Apply:** in L, row `L2.12`: `ad summam beluis` → `ad summam, beluis`; `artium disciplinas in vicos` → `artium disciplinas, in vicos`.

**Decision:** 2026-12-23, Nathan: "Accept as recommended". Applied.

## Macrons only

### 7. Eight words

| Section | Draft | Proposed | Why |
|---|---|---|---|
| 2.3 | *concelēbrantibus* | *concelebrantibus* | Gaffiot *celebrō*, no long *e* |
| 2.8 | *tantīllum* | *tantillum* | the noun; Gaffiot marks only the adjective |
| 2.11 | *quīnimmo* | *quīnimmō* | Gaffiot; as in book 1 |
| 2.15 | *inlēcta* | *inlecta* | "enticed", from *inliciō*; book 1 has *inlectī*. *Inlēcta* is "unread" |
| 2.18 | *digerendās* | *dīgerendās* | Gaffiot *dīgerō* |
| 2.18 | *milviī* | *mīlviī* | the kite; Gaffiot *mīlvus* |
| 2.34, 2.40 | *vastātā*, *Vastātus* | *vāstātā*, *Vāstātus* | Gaffiot *vāstō*, *vāstātus*. Made a rule for the stem, so that later books get it too |
| 2.47 | *fulgetrīs* | *fulgētrīs* | Gaffiot *fulgētra* |

**Apply:** in F, change the form of `L2.18#1 digerendasmerces` to `dīgerendās mercēs`, `L2.15#1 inlecta` to `inlecta`,
`L2.47#1 fulgetris` to `fulgētrīs`; append to F `L2.3#1 concelebrantibus concelebrantibus`,
`L2.8#1 tantillum tantillum`, `L2.11#1 quinimmo quīnimmō`, `L2.18#1 miluii mīlviī`; append to M `uast vāst approved`.

**Decision:** 2026-12-23, Nathan: "Accept as recommended". Applied.

## Spelling and word division

These become series rules, so the same words come out right in the later books.

### 8. Words joined or divided (2.6, 2.10, 2.24, 2.32, 2.33; book 1 once)

- *quis nam* → *quisnam*, *nōn nūlla* → *nōnnūlla*, *nōn nihil* → *nōnnihil*, *nec nōn* → *necnōn*: each is one word in
  Gaffiot, and each is already printed as one word somewhere in books 1 and 2, except *quisnam*.
- *proculdubiō* → *procul dubiō*: the print of books 1–11 has it as two words the other six times.
- **Book 1**: *turbā quīdam ēlīsī, nōn nūllī etiam ē spectandī …* → *nōnnūllī*. Book 1 writes it joined the other four times.

**Apply:** append to O the phrase rows `quis nam → quisnam`, `non nulla → nonnulla`, `non nulli → nonnulli`,
`non nihil → nonnihil`, `nec non → necnon`, and the word row `proculdubio → procul dubio`. In L make the same changes in rows
`L2.24`, `L2.10`, `L2.32`, `L2.6`, `L2.33`. In F remove `L2.24#1 quis` (now part of *quisnam*) and replace
`L2.10#1 nulla nūlla ctx` with `L2.10#1 nonnulla nōnnūlla acc. pl. n.`
In B1: `nōn nūllī etiam ē spectandī` → `nōnnūllī etiam ē spectandī`.

**Decision:** 2026-12-23, Nathan: "Accept as recommended". Applied.

### 9. *mist-* → *mixt-* (2.19, 2.37; book 1 once)

*mistum* → *mixtum*, *mistāsque* → *mixtāsque*; in **book 1**, *admistīs Lūsītānīs* → *admixtīs*. Gaffiot has *mixtum* and
*mixtus*. In the corpus *mixtum* has 104 hits, Plautus, Horace and Livy among them; *mistum* has 4, none classical.

**Apply:** append to O the stem rows `mist → mixt`, `admist → admixt`, `immist → immixt`, `intermist → intermixt`,
`permist → permixt`. In L: `L2.19` `mistum` → `mixtum`; `L2.37` `mistasque` → `mixtasque`.
In B1: `admistīs Lūsītānīs` → `admixtīs Lūsītānīs`.

**Decision:** 2026-12-23, Nathan: "Accept as recommended". Applied.

### 10. *extīnct-* → *exstīnct-* (2.24; book 1 once)

*fīliī extīnctī* → *exstīnctī*; in **book 1**, *dūdum extīnctō* → *exstīnctō*. Gaffiot lists both and has *exstinguō* and
*exstīnctus* as full entries. The corpus finds *exstinctus* in Cicero 4 times. The edition already writes *exsul*, *exsistō*, *exserō*.

**Apply:** append to O the stem rows `extinct → exstinct`, `exting → exsting`. In L: `L2.24` `extincti` → `exstincti`.
In B1: `dūdum extīnctō` → `dūdum exstīnctō`.

**Decision:** 2026-12-23, Nathan: "Accept as recommended". Applied.

### 11. *pēnīnsula* → *pænīnsula* (2.17; book 1 once)

The least certain: Gaffiot lists both spellings. Wiktionary calls *pēnīnsula* an alternative form of *pænīnsula*, and Lewis &
Short has it under *pæn-*.

**Apply:** append to O the stem row `peninsul → pæninsul`. In L: `L2.17` `peninsulæ` → `pæninsulæ`.
In B1: `in modum pēnīnsulæ` → `in modum pænīnsulæ`.

**Decision:** 2026-12-23, Nathan: "Accept as recommended". Applied.

### 12. *alluī* → *adluī* (2.23)

The approved rule *allue-* → *adlue-* missed this form. Gaffiot *adluō*.

**Apply:** append to O the stem rows `allui → adlui`, `alluu → adluu`. In L: `L2.23` `allui` → `adlui`.

**Decision:** 2026-12-23, Nathan: "Accept as recommended". Applied.

### 13. *expīlant* → *expilant* (2.9)

*cēterās corporis partēs identidem expilant*, of the Brazilians: "pluck of hair", from *pilus* (Gaffiot *pilō*, *dēpilō*, both
short). The dictionaries know only *expīlō* "plunder". No source seen has this word in Maffei's sense, so the short *i* is an
inference from its origin.

**Apply:** append to F `L2.9#1 expilant expilant`.

**Decision:** 2026-12-23, Nathan: "Accept as recommended". Applied.

## Checked, no change proposed

- **2.4 *rēctā***: already decided (`L2-words.md` 3).
- **2.7 *sē sē* and *sēsē***: both are printed, about equally often through books 1–11, and settled book 1 has both.
- **2.10 *trīduum***: Wiktionary marks the *i*; Gaffiot leaves it unmarked, but marks *bīduum*.
- **2.14, 2.47 *nēquicquam*, 2.38 *nōnnūlla***: right.
- **2.15 *ā Caprāle*, 2.17 and 2.20 *Caprālī***: the ablative varies as printed.
- **2.18 *in præsentia repudiāvit***: "for the present". The dictionaries consulted do not settle *præsentia* or *præsentiā*, so the draft stands.
- **2.33 *trānsfugere***: a historical infinitive, as drafted. *Trānsfūgēre* "deserted" is also possible.
- **2.34 *Cūriam mūriam***, **2.46 *Cojesalles***: as in the accepted names.
- **2.51 *colligātās***: Gaffiot's spelling.
