# Maffei book 1: the proofread (proposals)

The last step of phase 2 before gate 2 (PLAN.md): the draft reading text `text/draft/L1.xml`, with its 47 notes,
read through against the printed text `text/orig/L1.xml`, 2026-12-22. The brief is `L1-proofread-brief.md`.
Four readers took one block each (L1.1–20, 21–40, 41–58, 59–76) and compared every sentence of the draft with the
printed text: macrons, sense, punctuation, capitals, notes. Then one scan compared the draft's spellings with
Gaffiot's main headwords (the macron tool's Gaffiot line, against Wiktionary's "alternative form of"). The readers
raised 33 finds (7, 13, 7, 6 by block) and the scan 20 spellings. They come to items 1–16 below, the *fit* question,
and the finds that need no change (item 17).

**How it was checked.** Every proposal was applied to a copy of the tree (pipeline, rules and `works/maffei`)
by a script (`proof-apply.py`, in the session scratchpad). The script checks that each replaced string matches
exactly once. `propose maffei L1 --force` was then run on the copy, then `check` and the unit tests:
- the layout rows still match the draft word for word;
- `check` ok, tests OK;
- the diff of the draft shows only the changes named here (item 15 excepted; see there).

Every Apply line below is the script's replacement, word for word. Quantities are from `python -m pipeline latin
macron` (Gaffiot's line unless said); Gaffiot's text is not copied.

Files: F = `works/maffei/data/decisions/maffei.forms.tsv`, L = `…/maffei.layout.tsv`, N = `…/maffei.notes.tsv`,
O = `rules/orthography.tsv`. A forms row is `id printed decided note`, tab-separated; the note column is shown
after the third →.

## Macrons

### 1. L1.6 *subterfugī* → *subterfūgī*

*nōn subterfugī, quōminus Olisīpōnem usque …*: a perfect ("I did not shrink from coming as far as Lisbon").
Gaffiot *subterfŭgĭō, fūgī*; the tool gives *subterfūgī* as the 1st sg. perfect. The draft's *subterfugī* can
only be read as the present infinitive passive, which doesn't fit here.

**Apply:** append to F: `L1.6#1	subterfugi	subterfūgī	perf. (non subterfugi quominus …); Gaffiot subterfŭgĭō, fūgī (L1-proofread.md 1)`

**Decision:** 2026-12-22, Nathan: "Accept 1–14 and 16". Applied the same day by `proof-apply.py`, each match checked once (backups in the session scratchpad); `propose --force`, `check` ok, tests OK.

### 2. L1.16 *vēndentium* → *vendentium*

Gaffiot heads *vendō, dĭdī, dĭtum* with no long *e* (also *vendĭtor*, *vendĭtō*). Only Wiktionary marks *vēnd-*.
`brief.md` makes Gaffiot the judge of stems.

**Apply:** append to F: `L1.16#1	vendentium	vendentium	Gaffiot vendō, no long e (L1-proofread.md 2)`

**Decision:** 2026-12-22, Nathan: "Accept 1–14 and 16". Applied the same day by `proof-apply.py`, each match checked once (backups in the session scratchpad); `propose --force`, `check` ok, tests OK.

### 3. L1.28 *præsentia* → *præsentiā*

*et celeritāte et ipsiusmet rēgis præsentia opus erat*: *opus est* takes the ablative, and *et … et* joins it to
*celeritāte*. The existing forms row read it as a nominative.

**Apply:** in F, replace `L1.28#1	præsentia	præsentia	ctx: nom. (opus erat)` with
`L1.28#1	præsentia	præsentiā	abl. with opus erat, as celeritāte (L1-proofread.md 3)`

**Decision:** 2026-12-22, Nathan: "Accept 1–14 and 16". Applied the same day by `proof-apply.py`, each match checked once (backups in the session scratchpad); `propose --force`, `check` ok, tests OK.

### 4. L1.30 *āspernandæ* → *aspernandæ*

Gaffiot *aspernor, ātus sum, ārī*, the first *a* unmarked; only Wiktionary has *ā-*. The draft itself writes
*aspernātus* (L1.36).

**Apply:** append to F: `L1.30#1	aspernandæ	aspernandæ	Gaffiot aspernor, a unmarked; as aspernātus L1.36 (L1-proofread.md 4)`

**Decision:** 2026-12-22, Nathan: "Accept 1–14 and 16". Applied the same day by `proof-apply.py`, each match checked once (backups in the session scratchpad); `propose --force`, `check` ok, tests OK.

### 5. L1.49 *prænobilem* → *prænōbilem*

The long *o* of *nōbilis*; the draft marks it everywhere else (*prænōbilēs* L1.41, L1.46; *prænōbile* L1.46).

**Apply:** append to F: `L1.49#1	prænobilem	prænōbilem	nōbilis; as prænōbilēs L1.41, L1.46 (L1-proofread.md 5)`

**Decision:** 2026-12-22, Nathan: "Accept 1–14 and 16". Applied the same day by `proof-apply.py`, each match checked once (backups in the session scratchpad); `propose --force`, `check` ok, tests OK.

### 6. L1.50 *Hebræīs notīs* → *Hebræīs nōtīs* (a change of sense)

*membrānam cum Hebræīs notīs ē Lūsītāniā mercātōribus, quī Memphī negōtiābantur, ad Rēgem perferendās dedisset.*
The print accents *cùm*, the conjunction (it is the only *cum* for *dedisset*). So *Hebræis notis* is not
"with Hebrew characters" but goes with *mercātōribus*: "had given a parchment, to be carried to the king, to
Jewish merchants from Portugal, known [to him], who traded at Cairo". The forms row had taken *notīs* from *nota*
'mark'. The tool gives both *notīs* (*nota*) and *nōtīs* (*nōtus*). (The reader added from general knowledge,
**unverified**, that Covilhã's report went back by two Portuguese Jews, Abraham of Beja and Joseph of Lamego;
that fits, but no note is proposed.)

**Apply:** in F, replace `L1.50#1	notis	notīs	abl. pl. of nota 'character' (Gaffiot nŏta)` with
`L1.50#1	notis	nōtīs	dat. pl. of nōtus 'known', with mercātōribus; cùm the conjunction (L1-proofread.md 6)`

**Decision:** 2026-12-22, Nathan: "Accept 1–14 and 16". Applied the same day by `proof-apply.py`, each match checked once (backups in the session scratchpad); `propose --force`, `check` ok, tests OK.

### 7. L1.66 *aviīs* → *āviīs*

*in sōlitūdinibus aviīs*: the adjective *āvius* 'pathless' (Gaffiot *āvĭus, a, um*); the draft writes *āvia*
at L1.61. Unmarked *aviīs* is the plural of *avia*/*avus* 'grandmother/grandfather'.

**Apply:** in F, replace `L1.66#1	aviis	aviīs	ctx: abl. pl. with sōlitūdinibus` with
`L1.66#1	aviis	āviīs	abl. pl. with sōlitūdinibus; Gaffiot āvĭus, as āvia L1.61 (L1-proofread.md 7)`

**Decision:** 2026-12-22, Nathan: "Accept 1–14 and 16". Applied the same day by `proof-apply.py`, each match checked once (backups in the session scratchpad); `propose --force`, `check` ok, tests OK.

### 8. L1.68 *scloppī* → *sclopī*

The page prints *sclopi*, one *p* (L1.68, *iamque Indici sclopi, seu ferreæ fistulæ*). The layout row had respelled
it as Gaffiot's *scloppus*, Persius' "pop" (= *stloppus*), which is a different word from the author's Neo-Latin
*sclopus* 'hand-gun'. His own word and spelling are kept; the *-ī* is the genitive ending.

**Apply:** append to F: `L1.68#1	sclopi	sclopī	the author's sclopus 'hand-gun', kept (L1-proofread.md 8)`;
and in L, replace `Indici scloppi, seu` with `Indici sclopi, seu`

**Decision:** 2026-12-22, Nathan: "Accept 1–14 and 16". Applied the same day by `proof-apply.py`, each match checked once (backups in the session scratchpad); `propose --force`, `check` ok, tests OK.

### 9. L1.75 *mēdica* → *Mēdica*

*fēlīcibus silvīs Mēdica omnium generum māla ferentibus*: "Median apples" (citrons). The macron is right
(the tool: *Mēdicus*, from *Media*), but `brief.md` (Capitals) gives adjectives made from proper names a capital,
as the draft does for *Indicus*, *Lūsītānus*.

**Apply:** in F, replace `L1.75#1	medica	mēdica	` with
`L1.75#1	medica	Mēdica	capital, adjective from a name (brief.md, Capitals; L1-proofread.md 9); ` (the
rest of the note kept); and in L, replace `silvis medica omnium` with `silvis Medica omnium`

**Decision:** 2026-12-22, Nathan: "Accept 1–14 and 16". Applied the same day by `proof-apply.py`, each match checked once (backups in the session scratchpad); `propose --force`, `check` ok, tests OK.

### 10. L1.5 *Ēsāiās* → *Esāiās*

Gaffiot heads *Esāĭās*, with no long initial *E*; the tool's *Ē* comes from the Macronizer and Wiktionary (which marks
it *Ē̆*, doubtful). No forms row decided it, so the draft took the tool's first answer.

**Apply:** append to F: `L1.5#1	Esaias	Esāiās	Gaffiot Esāĭās (L1-proofread.md 10)`

**Decision:** 2026-12-22, Nathan: "Accept 1–14 and 16". Applied the same day by `proof-apply.py`, each match checked once (backups in the session scratchpad); `propose --force`, `check` ok, tests OK.

## Punctuation and layout

### 11. Four commas

1. **L1.24** *adjēcit agrī, quod leucās in longum trīgintā, in lātum decem pateret*: *agrī quod … pateret* is one
   phrase ("as much land as extended thirty leagues"); with the comma *quod* + subjunctive reads as causal. The
   print has no comma.
2. **L1.35** *pauciōrēs, quam crēdī possit*: the comma splits the comparative from its *quam*; the print has none.
3. **L1.40** *Additī prætereā nōn modo ut in superiōrem classem, fabrī, sed etiam nē …*: the aside *ut in
   superiōrem classem* has its closing comma but no opening one; the print has both (*non modo, vt in superiorem
   classem, fabri,*).
4. **L1.53** *Henricum illum, tantā animī magnitūdine præclārum hoc iter ingressum*: without the print's comma
   after *magnitūdine* the reader takes *magnitūdine præclārum* together ("famous for his greatness of mind"); the
   print has *tanta animi magnitudine, præclarum hoc iter ingressum*.

**Apply:** in L, replace
- `adjecit agri, quod leucas` with `adjecit agri quod leucas`
- `pauciores, quam credi possit (non` with `pauciores quam credi possit (non`
- `Additi præterea non modo ut in superiorem classem, fabri,` with `Additi præterea non modo, ut in superiorem classem, fabri,`
- `tanta animi magnitudine præclarum hoc iter` with `tanta animi magnitudine, præclarum hoc iter`

**Decision:** 2026-12-22, Nathan: "Accept 1–14 and 16". Applied the same day by `proof-apply.py`, each match checked once (backups in the session scratchpad); `propose --force`, `check` ok, tests OK.

### 12. The point after a numeral

The draft keeps the print's point after roman numerals: *Innocentius VIII. Pontifex maximus* (L1.27), *Alexander
VI. eō nōmine* (L1.43), *ad vii. īdūs Jūliās* (L1.56). In the print it marks a numeral. A modern reader takes it as
a sentence's end before a lower-case word. Proposed: drop it in the reading text (the printed text keeps it). Also,
the note on Innocent stood between the name and his numeral (*Innocentius*<note> *VIII.*); it moves after the numeral.

**Apply:** in L, replace `consecratum Innocentius VIII. Pontifex maximus` with
`consecratum Innocentius VIII Pontifex maximus`; `qui tum erat Alexander VI. eo nomine.` with
`qui tum erat Alexander VI eo nomine.`; `ad vii. idus Julias` with `ad vii idus Julias`;
in N, replace `L1.27#1	Innocentius	Pontifex Maximus 1484–1492.` with `L1.27#1	VIII	Pontifex Maximus 1484–1492.`

**Decision:** 2026-12-22, Nathan: "Accept 1–14 and 16". Applied the same day by `proof-apply.py`, each match checked once (backups in the session scratchpad); `propose --force`, `check` ok, tests OK.

### 13. L1.17 *Aquātiō sānctī Blasiī* → *Aquātiō Sānctī Blasiī*

Nathan, 2026-12-22 (on the map): "Keep Īnsula sānctæ Crucis and Aquātiō Sānctī Blasiī". The draft writes *sancti*.
The capital follows that decision; *Īnsula sānctæ Crucis* is already so.

**Apply:** in L, replace `ad Aquationem sancti Blasii processit` with `ad Aquationem Sancti Blasii processit`

**Decision:** 2026-12-22, Nathan: "Accept 1–14 and 16". Applied the same day by `proof-apply.py`, each match checked once (backups in the session scratchpad); `propose --force`, `check` ok, tests OK.

## Spelling

### 14. The draft's spellings that are not Gaffiot's main headword

The scan found 20 words in the draft whose spelling Gaffiot gives only as a variant, or not at all, where its main
headword is another spelling. `brief.md` (Spelling) takes classical spelling from Gaffiot's headwords. These are
series rules (they will meet the same words in every book), so they are proposed as rows of O, word or stem scope:

| Draft | Proposed | Where | Evidence (the macron tool) |
|---|---|---|---|
| iccircō | idcircō | L1.18, L1.34 | Gaffiot heads both; *idcircō* the main one, Wiktionary "iccirco: alternative form"; the draft writes *idcircō* at L1.12 |
| cōnsequūtus | cōnsecūtus | L1.18 | Gaffiot heads the *-cūt-* forms (*sĕcūtus*, *lŏcūtus*); the draft already writes *subsecūtī* (L1.13), *prōsecūtus* |
| exulis | exsulis | L1.40 | Gaffiot *exsŭl* main, *exul* a variant; the draft writes *exsul* at L1.38 |
| arctissimē | artissimē | L1.63 | Gaffiot *artē* (*artus*); as the approved *arctum* → *artum* |
| sulphureus, sulphureī | sulfureus, sulfureī | L1 (2) | Gaffiot *sulfŭrĕus* |
| sōlertia (3), sōlertī | sollertia, sollertī | L1.18, 43, 65 | Gaffiot *sollertĭa*, *sollers* |
| utrinque | utrimque | L1 (1) | Gaffiot both; *utrimque* main |
| aliquotiēs, totiēs | aliquotiēns, totiēns | L1 (1 each) | Gaffiot *ălĭquŏtĭēns*, *tŏtĭēns*; as the approved *quoties* → *quotiens* |
| etiam num | etiamnum | L1.40 | Gaffiot *etiamnum*, one word |
| aggregētur, aggregāsset | adgregētur, adgregāsset | L1.26 and later | Gaffiot *adgrĕgō*; the draft's other prefixes keep *ad-* (*adferret*, *adflātus* L1.21, *adflūxerant* L1.28, *adflīcta* L1.40) |
| affutūrum | adfutūrum | L1.34 | as *adfer-*, *adfl-* |
| allexerat | adlexerat | L1.40 | Gaffiot *adlĭcĭō, lēxī* |

*exul* is six word rows, not a stem, so that *exulcerō* is not touched. The *-quut-* stems are listed one by one
(19 compounds of *sequor* and *loquor*), since a pattern row is not read by the rules code
(`spelling.Rules` takes word, stem and phrase rows only).

Since the layout rows hold the respelled (unmarked) words, and four forms rows had decided *iccircō* and
*sōlertiā* in the old spelling, both are respelled the same way. Otherwise `propose` stops on the layout mismatch,
or the forms row overrides the rule. And *artissimē* needs its own forms row: in the trial, the respelled word
came out unmarked (*artissime*), since the macron data knows the superlative only under its old spelling.

**Apply:**
1. append to O these rows (`old new scope status note`, tab-separated; status `approved` on acceptance):
   - word: `iccirco idcirco`; `exul exsul`, `exulis exsulis`, `exulem exsulem`, `exules exsules`, `exulum exsulum`,
     `exulibus exsulibus`, `exule exsule`; `arctissime artissime`; `solers sollers`; `utrinque utrimque`;
     `aliquoties aliquotiens`; `toties totiens`
   - phrase: `etiam num etiamnum`
   - stem: `sulphur sulfur`; `solert sollert`; `aggreg adgreg`; `affut adfut`; `allex adlex`; `sequut secut`,
     `consequut consecut`, `subsequut subsecut`, `prosequut prosecut`, `persequut persecut`, `exsequut exsecut`,
     `exequut execut`, `obsequut obsecut`, `insequut insecut`, `assequut assecut`, `adsequut adsecut`,
     `loquut locut`, `alloquut allocut`, `adloquut adlocut`, `colloquut collocut`, `conloquut conlocut`,
     `eloquut elocut`, `obloquut oblocut`, `interloquut interlocut`

   each with the note `Maffei L1 (Nathan, L1-proofread.md 14): ` and its Gaffiot headword, as in the table;
2. append to F: `L1.63#1	arctissime	artissimē	superl. adv.; Gaffiot artē (L1-proofread.md 14)`;
3. in L, column 2 of the L1 rows, respell the same words. On the current file that is 19 words:
   solerti→sollerti, consequutus→consecutus, solertia→sollertia (3, one *solertia,*), iccirco→idcirco (2),
   aggregetur→adgregetur, aggregasset→adgregasset, toties→totiens, affuturum→adfuturum,
   aliquoties→aliquotiens, exulis→exsulis, allexerat→adlexerat, etiam num→etiamnum, utrinque→utrimque,
   sulphurei→sulfurei, sulphureus→sulfureus, arctissime→artissime;
4. in F, column 3, respell the decided forms of five rows: `L1.18#1 solertia` sōlertiā→sollertiā,
   `L1.18#1 iccirco` iccircō→idcircō, `L1.34#1 iccirco` iccircō→idcircō, `L1.43#1 solertia` and
   `L1.65#1 solertia` sōlertiā→sollertiā.

**Decision:** 2026-12-22, Nathan: "Accept 1–14 and 16". Applied the same day by `proof-apply.py`, each match checked once (backups in the session scratchpad); `propose --force`, `check` ok, tests OK.

### 15. L1.71 *quō minus* → *quōminus*: no change proposed

*ac sī quid accidat, quō minus ad nāvēs redīre possit*: the conjunction, which the draft writes as one word five
times (e.g. L1.63 *quōminus exscenderet*). But the layout rows cannot join two words (it must keep the draft's
words, word for word), and a phrase rule *quo minus* → *quominus* would also join L1.42 *Ea rēs, quō minus erat
in spē, eō majōrem …*, where it is *quō* 'by how much' and *minus*. Joining it needs a forms-level join for one copy,
which the pipeline does not have. Proposed: leave it, and note it for the phase 3 build check.

**Apply:** none.

**Decision:** 2026-12-22: not in Nathan's acceptance (1–14, 16); left as proposed, no change.

## Notes

### 16. L1.38 Bemoinus: add the baptism

The note reads *Jalophōrum prīnceps, obiit 1489.* Maffei's text dates his baptism 1491 (L1.39, *tertiō Nōnās
Novembris … nōnāgēsimō prīmō*), two years after the note's death. The page the note came from
(en.wikipedia.org/wiki/Jelen_(bumi), reopened 2026-12-22) says he was "baptized … on 3 November 1488" (citing
Russell) and gives "Died 1489 (1490)". So Maffei has the day right and the year wrong. The note gives the
baptism year, so that the reader sees the discrepancy.

**Apply:** in N, replace `L1.38#1	Bemoinus	Jalophōrum prīnceps, obiit 1489.` with
`L1.38#1	Bemoinus	Jalophōrum prīnceps, baptizātus 1488, obiit 1489.`

**Decision:** 2026-12-22, Nathan: "Accept 1–14 and 16". Applied the same day by `proof-apply.py`, each match checked once (backups in the session scratchpad); `propose --force`, `check` ok, tests OK.

## For Nathan's eye: L1.61 *cōnsultum fit*

*Sī quid minus amīcē in hospitēs cōnsultum fit, id suō cōnsiliō nēquāquam esse factum*: the praetor's message in
reported speech (the next clauses have *abstulerint*, *abdiderit*, *luerit*), so the reader expected *sit*, and
suggested an f/ſ slip. `L1-misprints.md` (accepted with decided 10) kept it: "the page shows *fit* at 4x (gate 1
doubt), and Venice OCR has *fit*." Looked at again on leaf 33 (crop `mis/fit-zoom.jpg` in the session scratchpad):
I cannot tell *f* from *ſ* there; a crossbar is neither clearly present nor clearly absent at the scan's resolution. As with *euehi*, your eye on the page settles it. If it is *ſit*, the
printed text has a misreading (an orig fix like items 2–3 of `L1-orig-fixes.md`). If it is *fit*, it is a printer's
slip under decided 12 (corrected silently) or kept (an indicative in a *sī*-clause inside reported speech is
not impossible).

**Apply:** none here; see `L1-orig-fixes.md` item 4.

**Decision:** 2026-12-22, Nathan, on the Granada copy at 1200 dpi: "Yes, ſit". A misreading of the printed text, fixed as `L1-orig-fixes.md` item 4.

## 17. Checked, no change

- **L1.6 *jam prīdem*, L1.19 *quīn etiam*** (printed one word): both split by approved Castellio series rules.
- **L1.44 *Barptolemæus*:** kept as printed, decided 10 (the author's or printer's form of the name, recorded there).
- **L1.27 *Pontifex Maximus* in the note, *Pontifex maximus* in the text:** the text keeps the print's lower case;
  the note uses the title as a title.
- **Na'od's dates (L1.50 note, 1494–1507):** the reader thought 1494–1508, from memory. Reopened: Wikipedia's
  article gives his reign as 26 Oct 1494 – 31 Jul 1507 (its succession box says 1494–1508). The note stands.
- **The other notes' dates** (Ferdinand, Charles VIII, Alexander VI, Charles V, Dias, Covilhã, Paiva, Eskender,
  Sarsa Dengel and others): the reader of L1.41–58 found nothing wrong, but from general knowledge, so this is
  **unverified**; the notes rest on the sources checked in `L1-notes.md`.
- **Quotation marks** (e.g. L1.44 *“Quīnimō Bonæ speī caput estō,” inquit Rēx*): opened and closed correctly in
  every block.
- **Spellings that are Gaffiot's main headword already:** *cōminus*, *pīleus*, *eandem*, *condiciō*.
- **The rest:** macrons the readers queried and found right on the tool's answer, and finds that the draft's
  approved rules explain (*j*/*v*, *-que* joined, accents dropped). Listed with their reasons in the readers' reports
  (session scratchpad, `proofread/L1-*.md`).

## After the decisions

The accepted items are applied by the same script, on the real tree, each match checked once (backups first);
then `propose maffei L1 --force`, `check`, the tests, and a fresh preview. Then the gate 2 summary,
`L1-edition.md`.
