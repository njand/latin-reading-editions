# Book 7: words and layout

State: `propose maffei L7 --force` and `check maffei L7` pass; 10,589 words, 0 homographs left, 73 of 73 sections with a layout row.
No page image was read: every reading below rests on the approved printed text and the dictionaries' answers.
Decisions: `L7/c*.txt`, `unk.txt`, `extra.py` → `maffei.forms.tsv` (L7 rows); `L7/lay1-5.txt` → `maffei.layout.tsv` (L7 rows, installed by `L7/lay.py`).

## 0. Code: needed to reproduce the draft

`pipeline/propose.py` and `macrons.py` were copied from the main folder at 06:56 (they already held the Gōā/Malācā, LIB. and cœnobium fixes), with two small additions in
`macrons.py`, not in the main folder (the 87 tests pass here; the settled books were not re-checked with them):
- `jv`: `.replace("jusiur", "jusjur")`, so that *jūsjūrandum* (Gaffiot) can be written; without it the draft gives *jūsiūrandum* (7.38).
- `LATIN_J`: `petrei` added, for *Petrejō* (7.23), as *Maffejus*; without it *Petreiō*.

## 1. Questions, with a recommendation

Respellings no rule covers (all set in the draft; recommend accepting):
- 7.3, 7.70 delinitus, delinita → *dēlēnītus, dēlēnīta*; 7.19 induciis → *indūtiīs*; 7.30 diversorii → *dēversōriī* (Gaffiot sends each to the other form).
- 7.12 hyberna → *hīberna*; 7.19 mœror → *mæror* (as book 3); 7.48 succum → *sūcum* (books 1-3 *sūcō*); saccarum → *saccharum*; 7.50 septus → *sæptus*; 7.51 suppellex → *supellex*; 7.69 *frēnō*.
- 7.30, 7.51 illabitur → *inlābitur*, 7.51 illucescente → *inlūcēscente*: brief.md, in- kept before l. Gaffiot heads *ill-*. Not checked against the corpus.
- 7.44 teterrimam → *tæterrimam*, to agree with *tæterrimō* 7.6 (rule tetrum → tætrum). 7.11 *tētrā lue* is left as in book 2 (*tētrō*): the book has both; recommend one form for the work.
- 7.55 tentatam → *temptātam*; 7.70 *glūtienda*; 7.59 præseferebant → *præ sē ferēbant*; 7.8, 7.24, 7.64 nequid → *nē quid* (as book 3; book 1 also has *nequid*); 7.22 *quōquōversus*.
- 7.13 Sulthano → *Sultānō*, 7.50 Maldiva → *Māldīva* (as book 3's names).
- Kept apart as printed, though Gaffiot joins them: *Sī quidem* 7.4 (*sīquidem* 7.13), *ut pote* 7.59 (*utpote* 7.64), *vix dum* 7.45 (*vixdum* elsewhere). Recommend joining; the pipeline cannot join two words from a forms row.
- *Mitylēnæus* 7.3, 7.7: Gaffiot-style spelling would be *Mytilēnæus*; printed spelling kept.
- *hūmōris* 7.55 follows Gaffiot; books 1-3 have both *hūmōr-* and *ūmōr-*. *cōminus*, *connīxī* as books 1-3.

Dictionary misreadings corrected (the automatic form was a different word):
- 7.40 ex imo: *īmō* 'the bottom', not *immō*. 7.49 *verriculīs* 'drag-nets', not *vericulīs* 'spits'. 7.6 *Ægyptia rēs* nominative. 7.26 *Siōnis* (Siam), not *Sīōnis* (Zion). 7.27 *Panis* (the place Pan), not the god *Pān*.
- 7.44, 7.45, 7.73 *lanciaræ, lanciarīs*, from *lanciara*, not *lanciō*. 7.12 *vallātum*, 7.38 *prōtulit*, 7.59 *vexillum* (Gaffiot).

Two readings possible:
- 7.10 *dēcurrēre* perfect (the troops 'ran down'); *dēcurrere* as an historical infinitive is possible.
- 7.5 *novō decore* from *decus*; *decōre* from *decor* is possible.
- 7.45 *cōnfodit* present, with *præcipitat*; book 3's one case is the perfect *cōnfōdit*.
- 7.22 *cāritās* 'dearness'. 7.63 *haud contemnendā … accessiōne* (not *rem … contemnenda*).
- 7.50 *initā … amīcitiā* ablative absolute; the nominative with *est* understood is possible.
- 7.20 *cingere* and 7.70 *crēdere* historical infinitives. 7.7 *fidē … Ægyptiā* read as irony.
- *Gōānus, Gōāna* here with -ānus; settled book 3 has *Gōanōs* (once, 3.19, though its forms row says *Gōānōs*). Recommend *Gōān-* and a proposal for book 3.
- Settled books 2 and 3 are headed *Līber Secundus*, *Līber Tertius*: 'book' is *liber*, as book 1's heading and this one. Recommend a proposal.

Layout calls:
- *prætor, præfectus, califa, prætoria (nāvis), xiphiam* lowered; *Rēx, Rēgulus* as printed; *Raia* (7.25, 7.43) and *Barnagazius* left capital. *Rubrum mare* raised as in book 3; *Latīnō* raised.
- The printer's stop removed inside a sentence: 7.3 *est. arcis*, 7.52 *jaculantibus. adeo*, 7.73 *est. cum*, 7.46 *omnibus: una*. A stop supplied where the print has none: 7.41 *inauratisque; ex*, 7.51 *dixerit). Contracto*, 7.56 *trajecit. Ibi*. Worth a look at the page for the last three.
- Direct speech in “…”: 7.18 Machiadus, 7.24 Nonnius, 7.60 Barnagazius, 7.61 the oath; 7.38 the verse of Ecclesiastes.
- Other edge calls are in the rows' notes.

## 2. Names without marks

Identifications are from the text and general knowledge, not looked up: unverified. Endings and the suffixes -ānus, -īnus, -ēnsis are marked.
- Egypt and Arabia: Campson (sultan al-Ghawri), Hocenus / Mir Hocenus / Amirasen (Amir Husain), Selymus (Selim I), Paracates (Barakat, sharif of Mecca), Gidda (Jidda), Camaranum (Kamaran), Zebitum (Zabid), Elach, Ceilifum, Baduīnī, Mammalucī, Amiriānus (governor of Aden), Cairum, Meten.
- Red Sea coast: Avalites / Zeila (Zeila), Mazua (Massawa), Arquicum (Arkiko), Barnagazius (the Bahr Negash).
- India and Ceylon: Mamudius (Mahmud of Cambay), Cambaia, Ponda, Ancostan, Zufolarīnus, Benestarīnum, Ciaulum (Chaul), Dabulum (Dabhol), Calacinum, Baticala (Bhatkal), Crisnaraus (Krishnadevaraya), Narsinga, Raciolum (Raichur), Cides Mercar, Ginī, Comus, Appa, Gateī (the Ghats), Callēnsis, Columbānus (Colombo), Ninacunapanus.
- Further India: Alodīnus (sultan of Bintan), Abdalam, Mamudiāna, Ciribiges, Lacsamana, Muaris (Muar), Bintanum, Pagus / Pagodes, Hudia (Ayutthaya), Patanī, Cambojana, Pan (Pahang), Sincapura, Javēnsis, Pegu, Martabanum, Triglypton, Raulinus, Samibeleganus, Pacenum (Pasai), Acenum (Aceh), Somatra, Geinal, Molana, Arvanum, Jacaparīnum, Sudamicinus.
- Portuguese: Albuquercius, Andradius, Calderia, Gometius, Machiadus, Silveria, Perestrellius, Saldania, Brittus, Nonnius, Pereria, Patalīnus, Menesius, Almeida, Azevedius, Mirānda (marked by the dictionary), Lupius Sequeria, Correa, Passanius, Melchior Carvallius, Mellus, Garzias Sala, Verānus, Alanqueriānus, Gramaxius, Quintelānus, Galvanus, Alvarus, Jusartes, Barrius.
- Words: *caravela*, *cairum* (coir), *cocum*, *Tengam*, *Narlemve*, *lanciara*, *assāmenta* (planks; no dictionary has it), *Matuam* (a village near Kilwa and Mombasa).

## 3. Paragraph splits

Inside sections 5, 7, 8, 23, 24, 29, 31, 33, 34, 36, 41, 42, 45, 49, 50, 51, 53, 55, 59, 60 (two), 62 (two), 67, 68, 70, 71, 73; the reason is in each row's note. No paragraph is over 250 words.
The word counts in the notes are counted from the draft.

## 4. Not finished, or unchecked

- Nothing was read on the page.
- The finished draft was read through once more after the layout; both readings were by the same reader.
- The names in section 2 have had no quantity research.
