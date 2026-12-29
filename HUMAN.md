# For Nathan

Series-wide decisions: what waits on you, and what you have decided. Each work's own are in `works/<work>/HUMAN.md`
(Busbecq: `works/busbecq/HUMAN.md`).

## Now

- **The documents are set up** (2026-12-19, prompt A): `CLAUDE.md` (working rules, the table of works), `brief.md`
  (the editorial rules, a draft), `PLAN.md` (the three phases by work / division / section), this file and
  `works/busbecq/HUMAN.md`. No code, nothing fetched. Nothing committed.
- **Busbecq's survey done** (2026-12-20, prompt B): see `works/busbecq/HUMAN.md`, Now and B1. **Busbecq is paused**
  (decided 4): its survey and open questions stay in `works/busbecq/` for when it is taken up again.
- **The first work is now Maffei's *Historiarum Indicarum libri XVI*** (decided 4); its survey is done (prompt B again, 2026-12-20):
  `works/maffei/HUMAN.md`, `editions.md`, `data/calibration/scans.md`.
- **S1 and S2 are decided** (decided 5 and 6): TEI is the master; sections are *division.section*, cut at turns of
  the narrative where Florence's paragraphs run long, each tied to its Florence page and margin letter.
- **The TEI subset is approved** (decided 7, `docs/tei.md`).
- **The port has begun** (prompt C1, 2026-12-20): `pipeline/` has the work config (`works/maffei/work.tsv`), paths,
  downloads, `config`, `fetch` (archive.org and MDZ, run live for Maffei: `data/witnesses/scans.tsv`) and `latin`,
  and `lines` (the vote, with `--heads`), with 20 tests passing. A first run on book 1 (Florence images 12–40;
  pages per printing in `data/witnesses/leaves.tsv`), scored on p. 15 read on the page (prompt D, first pass,
  `works/maffei/data/calibration/vote-L1.md`): the voted lines had 79% of words right, the raw OCR 51%; an earlier
  "96%" was a mistake, from 13 lines with f for long s not counted. Prompt D's second pass (2026-12-20) scored a
  second page (p. 24) and added four fixes (misread hyphens, words the OCR dropped, f for long s from latin-ref's
  known forms, garbled running heads): the voted lines now have **91%** of words right on both pages (`score`). Then `orig` (read lines → the
  printed text as TEI), `check` (the TEI subset's check) and `review check/apply` (Apply lines on TEI sections,
  all or nothing, refused if the result fails the check): **C1 is done**. The read-lines format
  phase 1 writes is in `pipeline/orig.py`.
- **Prompt D is done** (2026-12-20), 34 tests passing.
- **Maffei's M4 is decided** (2026-12-21, its decided 4: how non-Latin words are recorded), 35 tests passing.
- **Next**: prompt E, reading book 1. C2 (phase 2 and the
  builders, rewritten for TEI) comes before prompts F and G. S3 is needed before phase 2 (prompt F); S4 and S5
  before the first build (prompt G).

## Decisions waiting

Each is proposal §3's, with Claude's recommendation. Answer with the number and "as recommended", or with your own
call.

### S1. The master format

**Decided 2026-12-20 (decided 5): TEI as master**, against the recommendation below, which is kept for the record.

**Recommendation: a USFM-shaped master, one file per division** (`works/<work>/text/<div>.usfm`): `\c` for the
division, `\v` for a section, `\p` for a paragraph, `\q1`/`\q2` for verse, `\f … \f*` for a note, `\qt … \qt*` for a
quotation, and the few markers a non-biblical work needs added and listed in PLAN.md (a letter's heading and
closing, a foreign-language span). A TEI export added in phase 3 for scholars.

*Why:* every Castellio builder (site, EPUB, PDF, plain text), the review tools that apply Apply lines, the checks and
the tests read USFM. Keeping its shape means they port with renaming rather than rewriting. TEI would be the
scholar's choice of master, but starting in it means writing every builder again before the first division is
read. The cost of the recommendation: USFM is a Bible format, so the markers mean "chapter" and "verse" to any outside
tool; the files are only ever read by this pipeline, and the TEI export is what goes outside.

*Alternatives:* TEI as master (more work up front, standard for scholars); plain TSV per section (simple, but the
layout markers would have to be invented anyway).

### S2. The reference scheme

**Decided 2026-12-20 (decided 6): as recommended**, with the Maffei application at the end of this item.

**Recommendation: *division.section*, with sections numbered from the base edition's paragraphs** where the printings
number nothing (`Ep1.23`; ids `busbecq:Ep1.23`; section 0 a division's heading). Numbers fixed once a division's
printed text is approved, and never renumbered. Each section links to its page in the base edition, as the Castellio
site links each verse to its 1573 page.

*Why:* the paragraphs are what every reader of the base edition sees, and the readers mark them anyway in phase 1.
Castellio's printings numbered their verses; Busbecq's (as far as the proposal knows) number nothing, so a scheme has
to be made, and the base edition's own breaks are the least arbitrary one.

*To watch:* a printing's paragraphs can be very long. If a section runs past about a page, the readers propose
dividing it at a turn of the Latin (as `brief.md` allows paragraphs within a section), and the gate summary lists
each such split before the numbers are fixed. Another printing's or a translation's numbering (if the survey finds
one that scholars cite) is given alongside, not instead (Busbecq B3).

*For Maffei (seen 2026-12-20 in the collation):* Florence 1588 runs on with no paragraph indent on any of the four
text pages read (pp. 15, 115, 217, 321), so its paragraphs can last several pages. Its margins carry the letters A,
B, C beside each page's top, middle and lower thirds, a printer's reference system. Applied to Maffei, the
recommendation then means: sections cut at turns of the narrative wherever the printed paragraph runs past about a
page (each cut listed in the gate summary, as above), numbered `L1.1`, `L1.2` …, and each section linked to its
Florence page and margin letter (shown as *p. 15 B*) as the printed text's own reference.

### S3. The editorial rules

**Decided 2026-12-21 (decided 8): approved as drafted.**

**Recommendation: approve `brief.md` as drafted**, then copy into `rules/orthography.tsv` the approved rows of
Castellio's `data/rules/orthography.tsv` that are not names or words found only in the Bible (in prompt C, as a list
for you to see before they apply).

*What changed from Castellio's brief* (each marked **Check** in `brief.md`): base edition and notes defined per work;
the author's own vocabulary kept (generalizing the "ecclesiastical terms kept" rule); a rule for the printers'
apparatus; capitals without the Trinity's titles; one form per name taken from the author's own most frequent form,
not the Old Testament's; names with no Latin or Greek source unmarked in the stem; homographs decided from the syntax
without a Hebrew or Greek original; paragraphs from the base edition and the sense, not the BSB; quotations of any
author in italics; a letter's heading and closing set apart. Left out as Bible-specific: the KJV numbering, the
textual notes and brackets, the Apocrypha, the Hebrew-vowel rule for names, the *-ias* names.

*Not yet tested:* no rule has been tried on a series text. Phase 2 of Busbecq letter I is the test, and whatever
fails comes back to you as a proposed change to `brief.md`.

### S5. The site

**Recommendation: one site for the series**, built from this repo: a home page listing the works (Busbecq at first,
with a link to the Castellio Bible's site, which stays where it is), then each work's reader, with Castellio's
reader as the model: the *Edited text | As printed* choice on every division, the page-image links, the EPUB, PDF and
plain text on a downloads page.

*To check:* where it is published. The repo was planned as private (proposal §4), and GitHub Pages from a private
repository needs a paid GitHub plan; if the account has none, either the repo becomes public when the first work is
released (as Castellio's is) or the site is published from a separate public repo. No need to decide until prompt G.

## Decided

| # | Date | Decision |
|---|---|---|
| 1 | 2026-12-19 | **A ranking rule for candidates** (Nathan): a work with a modern Latin edition in print ranks below every work without one (`docs/candidates.md`). |
| 2 | 2026-12-19 | **One repo for the series, `latin-reading-editions`** (Nathan's choice of name, recorded at the head of `docs/busbecq-proposal.md`), in place of a repo for Busbecq alone. The Castellio repo stays as it is; the series copies from it. |
| 3 | 2026-12-19 | ~~**The first work is Busbecq's *Legationis Turcicae epistolae quattuor***~~ (Nathan, prompt A: "The first work is Ogier Ghislain de Busbecq's Legationis Turcicae epistolae quattuor"). Superseded by 4. |
| 4 | 2026-12-20 | **A second ranking rule, and the first work changed to the top-ranked one** (Nathan): among works with no modern Latin edition, one never translated into a modern language ranks above every translated one (`docs/candidates.md`, with Claude's reading of "translated" for Nathan to confirm), which put Maffei's *Historiarum Indicarum libri XVI* first and Busbecq eleventh. Nathan: "Note that the rankings have shifted for the first text to work on. Save your findings thus far, then pivot to the top ranked work." Busbecq paused with its survey kept in `works/busbecq/`; Maffei is the first work. |
| 5 | 2026-12-20 | **S1: TEI as the master format** (Nathan chose "TEI as master" over the recommended USFM-shaped master). One TEI file per division in `works/<work>/text/`; every published format, the review tools and the checks read it, so the Castellio code is rewritten for TEI rather than renamed. The TEI subset is drafted in prompt C for approval before code. |
| 6 | 2026-12-20 | **S2: *division.section* references, as recommended** (Nathan). For Maffei: sections `L1.1`, `L1.2` … cut at turns of the narrative wherever Florence 1588's printed paragraph runs past about a page, each cut listed in the gate summary; numbers fixed once the printed text is approved; each section tied to its Florence page and margin letter (*p. 15 B*). |
| 7 | 2026-12-20 | **The TEI subset, `docs/tei.md`, approved as drafted** (Nathan). Two files per division (printed text in `text/orig/`, reading text in `text/`), the listed elements only, the six structural rules. Its open points as recommended: the dedication's id settled with M3; Florence's marginal „ recorded as `lb rend="quote-mark"`; line breaks kept in the printed text; no separate TEI export, the master files are published as they are. |
| 8 | 2026-12-21 | **S3: `brief.md` approved as drafted** (Nathan, choosing "Approve as drafted"). Its rules govern phase 2 from book 1 of Maffei on; whatever fails there comes back as a proposed change to `brief.md`. The copy of Castellio's approved spelling rows into `rules/orthography.tsv` is shown to Nathan as a list before any applies (C2). |
| 9 | 2026-12-21 | **The series' spelling rules: Castellio's 989 approved rows that are not Bible names** (Nathan: "Approve the rows"), in `rules/orthography.tsv`, list and reasons in `rules/orthography-import.md`; 20 rows of Bible names left out (among them *Joann- → Johann-*, against Maffei decided 7). They apply to reading texts only. |
| 10 | 2026-12-21 | **Three phase 2 points from the C2 port** (Nathan: "Accept all three"; `works/maffei/data/review/series-fixes-2026-12-21.md`): (1) the shared stem rule *illus → inlus* exempts *illustr-* (*illūstris*, as Gaffiot heads it), by an exception row; (2) a homograph whose reading never varies in a division may be settled once for the division (`data/decisions/<work>.forms.tsv`, line `L1 form chosen`), written only after its occurrences are read, still listed where it occurs; others per section; (3) a phase 2 proposal is rejected in the forms file or the work's rules and `propose` rerun, never by hand in the draft; decided review items are never overwritten. |
| 11 | 2026-12-21 | **Decided 10 (2) withdrawn: a homograph is decided at each occurrence, never once for a book** (Nathan: "you can't decide homographs like 'est' once for the whole book. This word may need to be macronized differently depending on if it is the copula or the verb 'to eat'"). Every line of `data/decisions/<work>.forms.tsv` names one occurrence (`L1.12#2`, the word's second copy in the section); lines for a section, division or work are refused by `pipeline/propose.py`. |
| 12 | 2026-12-21 | **Decided 10 (1) withdrawn: no exception for *illūstris*** (Nathan: "Remove the exception"). The stem rule *illus → inlus* stands for *inlūstris* too: classical corpus *inl-* 67 : *ill-* 54, Cicero's tier 62 : 21 (`works/maffei/data/review/series-fixes-2026-12-21.md` item 5); the exception row is removed from `rules/orthography.tsv`. An exception to an approved spelling rule is proposed only after the corpus is checked, not on Gaffiot's headword alone. |
| 13 | 2026-12-21 | **Four more *-cumque* spelling rows** (Nathan: "Accept item 6"; `works/maffei/data/review/series-fixes-2026-12-21.md` item 6): *plerunque → plerumque*, *utcunque → utcumque*, *quacunque → quacumque*, and (Nathan: "Accept item 7") *quantulumcunque → quantulumcumque*, word rows in `rules/orthography.tsv`, as the approved *quicunque*, *undecunque*; Gaffiot's headwords and the corpus (*-mque* far commoner, *-nque* late) agree. |
| 14 | 2026-12-21 | **Fifteen spelling rows from Maffei book 1** (Nathan: "Accept item 8"; `works/maffei/data/review/series-fixes-2026-12-21.md` item 8): word rows *tanquam → tamquam*, *quandiu → quamdiu*, *tandiu → tamdiu*, *iandiu → iamdiu*, *existat → exsistat*; stem rows *neglig → negleg*, *intellig → intelleg*, *hyem → hiem*, *suppellect → supellect*, *ephœb → epheb*, *sylv → silv*, *hæred → hered*, *littor → litor*, *anchor → ancor*, *arena → harena*, each to Gaffiot's main headword with the corpus as the check. With them `lexicon.keep_v` keeps v where Gaffiot heads both spellings (*sĭlŭa · silva*; test added). Book 1: 32 words changed in the draft, nothing else. |
| 15 | 2026-12-21 | **Eleven more spelling rows from Maffei book 1** (Nathan: "Accept item 9"; `works/maffei/data/review/series-fixes-2026-12-21.md` item 9): stems *boetic → baetic*, *ptoleme → ptolemae*, *hetrur → etrur*, *adventiti → adventici*, *gossip → gossyp*, *colluvi → conluvi*, *collibr → conlibr*; words *expetiit → expetivit*, *veruntamen → verumtamen*, *saccari → sacchari*, *illico → ilico*. Prefixes are judged on Cicero's and the classical usage, not on Castellio's list (Nathan: "We aren't basing this rule on Castellio, rather on Cicero's usage"). On that test *collig-* and *collect-* keep ll, the *conloc-*, *conlaud-* and *conloq-* rows are confirmed, and *halucin-* is kept as printed. Approved rows now hold for names too (`propose`; test added). Book 1: 26 words changed, nothing else. |
| 16 | 2026-12-21 | **Word division from Maffei book 1** (Nathan: "Accept item 10"; `works/maffei/data/review/series-fixes-2026-12-21.md` item 10). A lone *que*, *ue* or *ve* after a word joins it, the host taking its spelling row first and *ue* written *ve* (`propose.enclitic`; *ne* alone is left alone, as the conjunction). Phrase row *vera ne → verane*. Word rows writing apart *idest*, *indies*, *quippequi*, *operæpretium*, *operæpretio* (classical usage, Cicero) and *siquis* (corpus and Maffei's majority, against Gaffiot's headword *sīquis*). Leftover spellings *quanquam → quamquam*, *nunquam → numquam*. Book 1: 17 changes, nothing else. |
| 17 | 2026-12-21 | **Layout and punctuation: rules, file and pass** (Nathan: "Accept item 11"; `works/maffei/data/review/series-fixes-2026-12-21.md` item 11). Castellio's punctuation rules (§2, decision 91 there) adapted as `docs/style-rules.md`; each section's punctuation, capitals, quotation marks and paragraph breaks (`¶`) are one row of `works/<work>/data/decisions/<work>.layout.tsv`, applied by `propose` over the draft's words (refused if the words differ); a reader per review file, one at a time, edge calls to Nathan at the gate. Pilot L1.1 applied. |
| 18 | 2026-12-22 | **Quantities of names no source marks** (Nathan: "If no source have Ceilanum, we should go by the underlying language (if it has vowel length), then by Latin tendencies, and then by stress patterns in modern languages"; then "Record and recheck"). Replaces `brief.md` Names' "left unmarked in the stem": (1) the source language's vowel length, read in a source; (2) Latin tendencies; (3) modern stress, a stressed penult taken as long; only then unmarked. First case: *Ceilānum* (map). Book 1's unmarked names are rechecked under it as a proposal with Apply lines (`works/maffei/data/review/L1-names-quantities.md`), since book 1 is settled. |
| 19 | 2026-12-23 | **S4: CC BY-SA 4.0 for every edition**, as the Castellio Bible, the authors' texts themselves in the public domain; each work's colophon credits the libraries whose scans were read (Nathan: "Publish v0.1", asked whether to publish under CC BY-SA 4.0). `LICENSE`. Trial releases go out as books are settled (`PLAN.md`, Phase 3). The scan libraries' own terms for reusing page images on the site are still to check (S5). |
| 20 | 2026-12-24 | **A translation counts under the second ranking rule (decided 4) only if its source is a reputable scholarly one** (Nathan: "I don't think New Alexandria counts as a reputable scholarly source, so it does not trigger the rule"). The New Alexandria's English translations (Bissel, Schott, Worm and others) are noted in `docs/candidates.md` but do not lower a work. Bissel's *Icaria* is therefore next after Maffei, then his *Argonauticon*. |
| 21 | 2026-12-26 | **The work after *Icaria* is François de Rougemont SJ, *Historia Tartaro-Sinica nova*** (Louvain 1673) (Nathan: "Rougemont", asked which of the two top contenders should follow), over *Gyges Gallus*, on the checks of `docs/candidates.md`, Round 12. This replaces the order in decided 20 after *Icaria*. WorldCat is still to be searched for a modern edition or translation before work on it begins. |
| 22 | 2026-12-27 | **A colon before every direct speech**, with or without *inquit*, as Castellio (its decision 161). Nathan: "Yes". `docs/style-rules.md` 2.2; the 19 places it changes in the settled works are applied (`works/<work>/data/review/vowels-speech-2026-12-27.md`; Nathan: "Apply all"). |
| 23 | 2026-12-27 | **The vowel rules of common words are shared** (`rules/macrons.tsv`), checked first against the evidence. Nathan: "Yes, but shouldn't deesse have a long e in the first syllable? Let's double check all of these against the best evidence." `docs/vowel-evidence.md`: *dēesse, trīduum, vēndere, quōrsum, palūstris, favīlla* are long, against Maffei's decision 49; the rest stand. Applied in the three works (Nathan: "Apply all"), with four words of *Icaria* corrected by the metre. Verse is evidence for a vowel before a vowel or a single consonant, and our own verse must scan (Nathan, the same day; `pipeline/scansion.py`). |
| 24 | 2026-12-27 | **The work after Rougemont is Jakob Bidermann SJ, *Acroamata*, chosen tales** (Lucerne 1642) (Nathan: "Bidermann's tales", asked which work comes next), first in Round 15's order (`docs/candidates.md`). Rossi's *Exempla* was taken up the same day in a session of its own (`works/rossi/`). WorldCat and Corpus Corporum are still to be searched. Its own decisions: `works/bidermann/HUMAN.md`. |
| 25 | 2026-12-27 | **The work after Bidermann is begun: Rossi (Erythraeus), *Exempla virtutum et vitiorum*** (Cologne 1644) (Nathan: "Start the next transcription after Bidermann"). Nathan did not name the work: Claude took the next in `docs/candidates.md`, so **the choice is open to change**. The readers ran in parallel, on the same message's order to use the quota ("use multiple subagents wherever it is productive"). |
| 26 | 2026-12-29 | **Near ties in prefix spelling go to Gaffiot's headword, on corrected counts**, as the Castellio Bible (its decision 163) (Nathan: "Accept all"). `docs/prefix-evidence.md`; amends `brief.md`, Prefixes; 12 rows of `rules/orthography.tsv` rejected, the new ones added. 197 words in the five settled works: *colloquium, collātus, adrogāns, colluviēs* (against series-fixes 9f) and others; *alligō, adnexus, inlacrimō*, whose old spelling rested on a miscount; 13 strays. *Conlocō* and *conlaudō* stay. Released the same day in all five works. |
| 27 | 2026-12-29 | **Familiar prefix spellings throughout**, as the Castellio Bible (its decision 164) (Nathan: "I don't like it if the spellings are less familiar. Let's go back on that and choose the more familiar spelling", "Every prefix", "Accept all"). `docs/prefix-familiar.md`; replaces decided 26. 1,585 words in the five settled works, three in the prefaces; shared rules and `brief.md` updated. Not yet in a release. |
