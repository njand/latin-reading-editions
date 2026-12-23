# Book 3: spelling and macrons, what needs a decision

*Prepared 2026-12-23.* The reading draft is `text/draft/L3.xml`; the word-by-word lists are `L3-01.md` and following. Each of the 1,965
ambiguous words was decided in its own sentence (rows `L3.*` of `data/decisions/maffei.forms.tsv`), and the forms were compared with those of
books 1 and 2. The proofread is still to come.

## 1. Spelling rules

Those marked "set" are in the draft for these places only. The others need a rule. Recommended: make them all rules.

| Printed (section) | Reading text | Why |
|---|---|---|
| *quotiescunque* (6), set | *quotiēnscumque* | Gaffiot |
| *septa* (13), set | *sæpta* | Gaffiot *sæptum*; "fence" |
| *cariophylli* (22), set | *caryophyllī* | Gaffiot *caryophyllon* |
| *careotis* (24), *careotæ* (41), set | *caryōtīs*, *caryōtæ* | Gaffiot *caryōta* |
| *subreptitium* (27), set | *subreptīcium* | Gaffiot *subreptīcius* |
| *diuersandum* (49), set | *dēversandum* | Gaffiot *dēversor*, "to lodge" |
| *benemeritos* (52), set | *bene meritōs* | the dictionaries have no such single word |
| *assuetus* (52), set | *adsuētus* | Gaffiot |
| *tentatæ* (34), set | *temptātæ* | Gaffiot *temptō*; as *temptāre* elsewhere |
| *existeret* (49), set | *exsisteret* | Gaffiot *exsistō* |
| *mœrorque* (27), set | *mærorque* | Gaffiot *mæror*; as in book 2 |
| *iurisiurandi* (54), set | *jūrisjūrandī* | both *i*'s are consonants |
| *ipsi met* (13), *ipsis met* (52) | *ipsīmet*, *ipsīsmet* | one word everywhere else in books 1–11 |
| *verumetiam* (45) | *vērum etiam* | two words the other 28 times in books 1–11 |

**Apply:** append to `rules/orthography.tsv`: word rows `quotiescunque quotienscumque`, `diuersandum deversandum`, `verumetiam verum etiam`;
word row `septa sæpta`; stem rows `cariophyll caryophyll`, `careot caryot`, `subreptiti subreptici`; word row `benemeritos bene meritos`;
word rows `assuetus adsuetus`, `tentatae temptatae`, `existeret exsisteret`, `moerorque maerorque`, `iurisiurandi jurisjurandi`;
phrase rows `ipsi met ipsimet`, `ipsis met ipsismet`. Remove the forms row `L3.45#1 uerumetiam`, and in the layout rows L3.13, L3.45 and L3.52 make the same three joins and splits. A trial of the three unset ones changed only those three places.

**Decision:** 2026-12-23, Nathan: "Accept as recommended". Applied.

## 2. Printer's slips corrected in the reading text

The printed text keeps them: *præteriro* → *præteritō* (10), *duodecjm* → *duodecim* (10), *Qnam* → *Quam* (13), *ttaduceret* → *trādūceret* (21),
*co præsidio* → *eō præsidiō* (35), *præterinsitum* → *præter īnsitum* (44), *Zeifaidinus* → *Zeifadinus* (48).
- **44 *calida tergiuersatione* → *callidā***: "crafty delay", not "hot"; section 7 has *callidè tergiversantem*.
- **3 *Babilone* → *Babylōne***, Gaffiot's spelling; it may be Maffei's own.

**Decision:** 2026-12-23, Nathan: "Accept as recommended". Applied.

## 3. Abbreviations written out

*Pont. Max.* → *Pontificem Maximum* (4, 5) and *Kalen.* → *Kalendās* (7), as `brief.md` wants words written out. The numeral *VIII.* stays, as *V.* does in book 1.

**Decision:** 2026-12-23, Nathan: "Accept as recommended". Applied.

## 4. Places where the grammar allows two readings

| Section | Draft | The other reading |
|---|---|---|
| 2, 28 | *commeātūs* (2), "provisions", plural beside *portūs*; *aqua modica* (28), subject of *cōnstāret* | *commeātus*; *aquā modicā* |
| 14 | *in patriam revertēre*, "they went home" | *revertere*, no sense seen |
| 26 | *ad pedēs Tristānī … accidērunt*, "fell at his feet" | *accīdērunt*, "cut down" |
| 33, 36, 38, 47 | *vīdēre*, "they saw" | *vidēre*, the infinitive |
| 54 | *Eā dīverberātiōne quamquam cīvibus lūctuōsā … cum … prōficeret* (Albuquerque the subject) | *Ea dīverberātiō* would be needed for a nominative |
| 54 | *ūnā sitūs opportūnitāte*, "by its position alone" | *ūna* does not construe |

**Decision:** 2026-12-23, Nathan: "Accept as recommended". Applied.
