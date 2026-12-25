# Book 16 (L16): words and layout, report

State: 104 sections, 11,327 words, 0 homographs left; `propose` and `check` pass. The draft was read once straight through for sense after the layout. No page image and no other printing was opened.
Rows: `L16/forms-rows.tsv` (2,462), `L16/layout-rows.tsv` (104). "Gaffiot" means what `pipeline latin macron` answered.

## 1. Questions for the editor

### Florence against the later printings: kept as Florence for now
- 16.16 *duo in primis horrenda* (Cologne, Venice, Antwerp *præsertim*).
- 16.74 *in iis terris nupserant* (the three later printings *matrimonio sese illigauerant*). Recommended for both: keep, with a note.

### Needs a rule or a code change; the draft is still wrong there
- **16.50 *in dēdecus et et īnfāmiam***: the print doubles *et* over the page end. A forms row cannot drop a word. Proposed phrase rule: `et et` → `et`; then drop one *et* from the layout row of L16.50.
- **coadjūtōrēs** (16.53, 56, 67): the rows have *j*, the draft prints *coadiūtōrēs*. `macrons.py`: add `coad` to `PREFIXES` and `JICIO_PREFIXES`.
- **cœmētēriō** (16.97): prints *coemētēriō*. `macrons.py`, `ligatures`: `[Nn]ob` → `[Nn]ob|[Mm]ēt`.
  Both changes were tried here: the draft came right and the 89 tests passed. They were then undone; other books were not re-proposed.
- **Ciamajō** (16.89), **Jenxuanā** (16.98): *j* by decision 5a. Stem rows for `macrons.tsv`: `ciamaio ciamajō`, `ienxuan jenxuan` (tried, right, undone).

### Respellings no rule covers (done by forms rows); proposed rules
| Printed | Reading text | Where | Why |
|---|---|---|---|
| cœli, cœlis, cœlum, cœlorum | cæl- | 17, 49, 58, 59 | as *cœlo* |
| nanque | namque | 32 | Gaffiot |
| qualicunque; quæcunque | quālīcumque; quæcumque | 34, 42; 104 | as *quicunque* |
| siquid | sī quid | 31 | as *siquis*; two *sīquid* remain in the other books |
| arenis | harēnīs | 20, 33 | the rule *arena* misses it |
| illisis, illisu | inlīsīs, inlīsū | 12, 19 | *in-* before *l*; words, not a stem (*illīs*) |
| affore | adfore | 66 | *ad-* before *f* |
| existere, existant | exsistere, exsistant | 64, 90 | as *existat* |
| excindit | exscindit | 4 | as *excindere* |
| circunsepsit | circumsæpsit | 92 | Gaffiot *circumsæpiō* |
| isthuc | istūc | 67 | Gaffiot |
| Eutichetis | Eutychētis | 51 | Gaffiot *Eutychēs* |
| perquamliberaliter | perquam līberāliter | 73 | no such single word |
| D. Pauli | Dīvī Paulī | 101 | abbreviation written out |
| iii, vij. Kalen. | III; VII kalendās | 52, 72 | as in 3.7 |

### Printer's slips corrected
*Socitatis* → *Societātis* (50), *Ecelesiæ* → *Ecclēsiæ* (51), *consuetitudine* → *cōnsuētūdine* (73).
**Not a slip:** *Andrea Vasæo* (24). The transcription summary took it for *Vasco*, but *Vasæus* is Maffei's form for Vaz throughout the other books (*Lupus Vasæus*, 11.1). Keep.

### Places with two readings (the draft has the first)
| Section | Draft | The other reading |
|---|---|---|
| 4 | *quam inventā pecūniā lætior clāriorque*, left as printed | a word such as *potius* seems wanted before *quam* |
| 6 | *luēre piāculum*, perfect | *luere*, historical infinitive |
| 10 | *effugit*, present beside *īnsequitur* | *effūgit*; the settled books have the perfect twice |
| 11 | *Turcīs … quī … perfūgēre*, perfect | *perfugere* |
| 30 | *magnā tum annōnæ pēnūriā*, ablative | nominative, which leaves *possent* without a frame |
| 34 | *silentium immōbilīs tenuit*, "held them motionless" | *immōbilis* with *silentium* does not agree |
| 42 | *terga vertēre*, perfect | *vertere* |
| 57 | *hōc libentius pāruī*, "I obeyed" | *parvī*, which makes no sense |
| 59 | *ad alendōs … eōsdemque … perdūcendī*: the case changes in mid-sentence, as printed | |
| 78 | *subsecīvīs operīs*, from *opera* | *operis*, from *opus* |
| 80 | *subita coorta procella … dēmersit*, nominative | ablative absolute, which leaves *dēmersit* without a subject |
| 82 | *Cōnsalvus, Paschalius et Alphōnsus Lupius*: three men, as the text says | |
| 85 | *apparātūsque*, genitive with *exspectātiōnis* | *apparātusque*, nominative |

### Layout calls
- **Ignatius's letter (55–72)**: “ opens each section and paragraph and closes only after the date, as Almeida's speech (4.17–19). Address and date are paragraphs of their own.
- **Scripture and conciliar words inside the letter** are in ‘…’. `brief.md` asks for italics for Scripture; the drafts use quotation marks (group 6.6, still open).
- *deōs* lower case for the gods of Pegu (90). Lowered: *prætōria* (36), *patriarchātum*, *episcopālī* (53), *anachōrētīs* (63), *canonēs* (71), *ducis* (103), *æquātōre* (102), *antistitēs* (78). Raised: *Prōverbiīs* (70), *Catholicæ* (71). *Patriarcha* and *Episcopus* keep their capital.
- “cialatonēs” (14) in quotation marks as a word named; *Abuna*, *Naxac*, *Scuum*, *Nibam* are marked foreign already and have none.
- 93 is a list of accusatives hanging on *sermōnēs … serere* (92), kept with semicolons.

### Seen in the other books
- *percommode* (once in books 1–3; Gaffiot *percommodē*, used in 16.27); *acriōre* (once in books 1–3; Gaffiot *ācrior*, used in 16.2).

## 2. New names (identifications from the transcription summary or general knowledge, unverified)
Unmarked but for ending or Latin suffix:
- **Ceylon, Gulf:** *Columbānus* (king of Kotte; the suffix marked as an adjective of Columbum), *Madunius* (Mayadunne), *Ceitavaca* (Sitawaka), *Cottānī*, *Ciembe* (island off Malabar), *Peribecus* (Piri Bey), *Mascatum*, *Mogastan*, *Queixome* (Qeshm), *Bazora* (Basra), *Rosalgatum*, *Cindiscan*.
- **India:** *Paravæ*, *Paravānus*, *Punicale*, *Calecare*, *Carvallius*, *Coulānum* (Quilon; suffix marked, elsewhere *Colānum*), *Inel Malucus*, *Meales*, *Ponda*, *Nizamalucus*, *Mesquita*.
- **Shipwrecks:** *Sepulveda*, *Eleonora*, *Marchesius*, *Calderia*, *Perestrellius*, *Cāfrārium*.
- **Brazil:** *Acosta*, *Blasius Laurentius*, *Blascus*, *Anchieta*, *Piratininga*, *Azpilcueta*, *Carigiī*, *Ibiragiarī*, *Paragajus*, *Tupinaquinī*, *Correa*, *Nobrega*. *Brasīliī*, *Brasīlicus* take the long *i* of *Brasīlia*.
- **Ethiopia:** *Melchior Carnerius*, *Oviedus*, *Diazius*, *Rhoterigius*, *Arquicum*, *Mazua*, *Zeilana*, *Paschalius*, *Lupius*, *Quadrius*, *Amacanum* (Macao).
- **Pegu, Japan, islands:** *Bomferrus*, *Pegusiānus*, *Offirānæ*, *Ciamajus*, *Manomotāpa*, *Bungus*, *Turriānus*, *Amangutium*, *Jenxuana* (Zen), *Bonziī*, *Pereria*, *Bactiānum* (still open in 5d), *Solor*, *Solorānī*.
- Marked from general knowledge, not from a tool: *Chalcēdonēnsis*, *Nīcēnus*, *Jacobītæ*, *Serēnissimus*, *sancīvit*, *Conimbrigēnsis*.
- **To decide:** *Rhoterigius* (Gonçalo Rodrigues) is unmarked, beside *Rhōterīcus* elsewhere. Recommended: *Rhōterīgius*, if the names rule is to cover it.

## 3. Paragraph splits
Split sections: 4, 8, 10, 11 (three paragraphs), 12, 15, 20, 22, 24, 26, 28, 29, 32, 33, 42, 46 (three), 50, 53, 55 (three), 61, 62, 64, 72, 73, 78, 79, 82, 86, 87 (three), 89, 90, 91, 97, 101, 104. Reasons are in the rows' notes. No paragraph is over 235 words.

## 4. Not finished or not checked
- The five draft faults under "Needs a rule or a code change".
- No page image was opened: readings and slips rest on the approved printed text and its summary.
- Words with one dictionary reading were read in context, not looked up one by one.
- Consistency with books 12–15 was not checked (they are being done at the same time).
