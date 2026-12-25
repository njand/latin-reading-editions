# Book 13 (L13): words and layout

State: 88 sections, 9,947 words; 0 homographs open, 0 words without a decision; layout rows for all 88 sections. `propose --force` and `check maffei L13` pass. The whole draft was
read through once after the layout, and every form compared by script with books 1–11. **No page image and no other printing was looked at.**
Own rows: `L13/forms-rows.tsv` (2,309), `L13/layout-rows.tsv` (88). No rules file was changed.

## 1. Questions for the editor

### Two forms the decision files cannot reach (still wrong in the draft)
1. **27 *Gnaiæ*** should be *Gnajæ* (as *Gnaja*, 5a). Recommend a row in `data/rules/macrons.tsv`: `gnaiæ gnajæ approved` (tried here: it works; taken out again).
2. **64 *superiniectū*** should be *superinjectū*. Recommend adding `superin` to `PREFIXES` in `pipeline/macrons.py` (the function alone was tried: it gives *superinjectu*; the tests were not run).

### Respellings not covered by an approved rule (set by forms rows)
- irridere, irriderent → inrīdēre, inrīdērent (47, 65; as inrīdet, inrīs-). Rule proposed: `irrid inrid stem`.
- illiciant → inliciant (47; as inliciendōs). Rule: `illici inlici stem`.
- affore → adfore (54; as adfutūrus). Rule: `affore adfore word`.
- cœlum → cælum (87; as cœlo). Rule: `cœlum cælum word`.
- collectitii → collēctīciī (2; Gaffiot collēctīcius, as cæmentīcius). Rule: `collectiti collectici stem`.
- anteconuecto → ante convectō (5; no such single word found). For its place only.
- abfuerit → āfuerit (36, *parum āfuerit quīn*; Gaffiot āfuī). Rule: `abfu afu stem`, after a check of the earlier books.
- Hæccine → hæcine (56; Morpheus has haecine; Gaffiot has no entry).
- Abbreviations and numerals: *Kalen. Aprilis* → *kalendīs Aprīlis* (6), *Kalen.* / *Kal.* → *kalendās* (13, 41, 81), *viii, iii, xii* → *VIII, III, XII* (41, 65, 81), *LIB.* → *Liber*.
- Kept: retulit (23), collīneāre (27).

### Printer's slips corrected
- crebo → crēbrō (25); aqud → apud (34); Præroris → Prætōris (54). A look at the page would settle that they are the printer's.

### Places with two readings, or where the dictionary was wrong (draft first)
- 6 *ā kalendīs Aprīlis*: genitive of the month; or the adjective *Aprīlibus*, which the print does not have.
- 24 *mīlitem et commeātūs*: plural. 24 *pervenit*: present, with *initur*; or *pervēnit*.
- 25, 52 *advēnit*, 47, 61, 71, 85 *pervēnit*: perfects.
- 30 *quamquam artīs in rēbus*: "though in straitened circumstances" (artus), not *artis*, "of the art".
- 36 *immānēs bēluās … cīnctās*; 40 *mālōs*, 11 *mālī*: masts.
- 53 *quā vēra, quā falsa jactāre*: neuter plurals. 53 *Āfricā atque Asiā tōtā*: ablatives.
- 58 *intergerīnōs parietēs*: Gaffiot has only *intergerīvus*. Recommend keeping the printed word, with a note.
- 58 *stūpā*, as 8.94. 34 *undequāque*: not in Gaffiot; long *ā* by analogy with *quāque*, unverified.
- 60 *acuēre*: perfect, with *capita … perlāta*; or the infinitive *acuere*.
- 65 *tanta … fīdūcia*: nominative. 72 *inscrīptum notīs*: "characters".
- 77 *monitum dīcant*. 78 *conditās* (condō), not *condītās*.
- 83 *arreptā fugā*, 73 *cōnsertā pugnā*, 75 *Pondā receptā*: ablatives absolute.
- 87 *hōc etiam nōmine fēlīx*: ablative.
- 84 *prōrēgis*: no dictionary checked has the word; *prō* and *rēgis*.

### Layout calls that could go either way
- 3: *hæc, interim clandestīnīs agitāta cōnsiliīs,* as one phrase; *interim* could go with *tegēbantur*.
- 18: *ad … retinendam, subeunda …, perferenda … incitārī*: read as one series; the construction is loose.
- 25: the comma after *Mascareniās*, before *Fernandum*. 28: a full stop supplied before *Inde* (the print has only the parenthesis).
- 36: Rumecan's long reported speech divided into sentences. 53: a colon before *scīlicet*.
- 51: *præter fœda animālia, quidquid … conversō*, taken together. 72: a semicolon after *quæsītī*, so that the next clause gives the reason.
- 56: *“Hæcine pugna est, quam poscēbātis?” increpitāns* kept inside its sentence, without a paragraph of its own.
- Direct speech: only 55 (Mascarenhas's speech, in its own paragraph) and 56. The speeches of 12, 14–17, 32, 36, 53, 54, 66 are reported and have no marks.
- Lowered: *prætor, prætorium, prætoria, proregis, limenarcha, manes, sol, luna*. Kept as printed: *Rex, Pontificia, Crux, Ecclesia, Apostolus, Cardinalis, Academia*. *Ramosa* (30) a name, without marks.

## 2. New or unmarked proper names
Who or what each is comes from the text and `L13-sections.tsv`; those marked * are believed, not checked.
- **Portuguese:** Mascarenias (João de Mascarenhas, captain of Diu); Castrius (João de Castro, governor; his sons Fernandus and Alvarus); Menesius (Hieronymus, at Bassein*; Franciscus);
  Sosa (Antonius, at Chaul; Emmanuel, called Sepulveda; Ludovicus); Pheus (Simão Feio); Lacteus (Jacobus); Carvallius (Fernandus); Gnaja (Jacobus); Passanius (Antonius); Acunia (Alvarus);
  Correa (Antonius); Consalvus (Nicolaus); Casalius (Antonius, Franciscan); Paiva (Cosmus); Vasæus Fernandus; Barbutus (Eduardus); Frerius (Athanasius, of Goa); Almeida (Jacobus);
  Ataidius (Joannes); Silvius (Franciscus); Camigna and Gamma (Alvarus); Persona (Antonius); Fernandus (Salvator); Carriagius (Joannes, of Goa); Nonnius (Petrus: Pedro Nunes, the mathematician*);
  Noronia (Garzias); Sala (Garzias, next governor: Garcia de Sá*); Bermudius (Jacobus, Dominican); Xaverius (Francis Xavier); Goveanus.
- **Gujarat and the Deccan:** Sofar; Rumecan (his son); Mamudius (Mahmud, king of Cambay); Badurius; Jusarcan; Celabatecan; Patanius; Mogor; Ninaraus; Idalcan; Azedecan.
- **Places:** Surratum (Surat*); Reinelum (Rander*); Madaba; Rumæpolis, and the Rumæus pons; Barocum (Broach); Patane, Pate; Dabulum; Ponda; Marganum; Agacinum; Bardesiani; Bazainum; Ciaulum.
- *Rumecan*, *Jusarcan* and *Celabatecan* are unmarked, but the approved row has *Idalcān*. Recommend settling *-can* / *-cān* for all of them with the names list.
- Suffixes marked: Cambajānus, Mamudiānus, Baduriānus, Silveriānus, Garziānus, Goveānus, Bardesiānus, Franciscānus, Tūnētānus, Eborēnsis, Diēnsis; Thōmæus and Jācōbæus from their names.

## 3. Paragraph splits
45 of the 88 sections are split; the reason is in each row's note: 2, 6, 7, 13–15, 17–20, 23, 24, 27–31, 35, 37, 41, 44, 45, 47, 48, 53–59, 61–64, 68, 72, 74, 75, 78, 79, 83–85, 88.
The word counts in the notes are computed.

## 4. Not finished or not checked
- The two forms in 1 above. The three slips and the stop in 28 against the page.
- Words with one dictionary reading were read in context and compared with books 1–11, not looked up one by one; a word new in this book and wrong in the dictionaries could remain.
- The names' identifications are unverified. Notes and map not begun.
