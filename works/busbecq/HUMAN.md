# Busbecq: for Nathan

Ogier Ghislain de Busbecq, *Legationis Turcicae epistolae quattuor*: decisions for this work. The series-wide ones
are in the root `HUMAN.md`.

## Now

- **Paused** (2026-12-20, root `HUMAN.md` decided 4): Nathan's second ranking rule put translated works below
  untranslated ones, and Busbecq (Forster's English) fell to eleventh; Maffei is the first work. Everything below is
  kept as it stood, for when Busbecq is taken up again; nothing was fetched for the pipeline.
- **The survey is done** (2026-12-20, prompt B): `editions.md` (the printings, how the letters reached print, the
  modern editions) and `data/calibration/scans.md` (the scans, OCR scored on one page of 1581, Paris 1595 and 1633,
  the letters' size). In short:
  - **Size:** the four letters are about 68,000 Latin words on 324 octavo pages (letter I 19,300, II 2,900, III
    25,600, IV 20,200), with the *consilium* another 9,900.
  - **Scans:** MDZ has every printing but 1589, all with hOCR, and the OCR makes only two to four errors a page
    besides long s.
  - **Modern edition:** still none found. BnF lists only translations (Dutch 1994, English 2001 and 2005, French
    2010); WorldCat was not searched (see B1's last point).
  - **The base question changed** (B1): von Martels (1989) says Busbecq was involved in 1589, and no scan of 1589 has
    been found (Gallica's copy proved to be 1636; Dresden refused access), though MDZ's "Paris 1595" looks like its
    sheets reissued.
- **Next, when resumed:** your answer to B1 and B2, then the fetch and vote (prompt D).

## Decisions waiting

Each is proposal §3's, with Claude's recommendation and when it is needed.

### B1. Base edition and voters (needed before the fetch, prompt D)

**Recommendation (from the survey, `editions.md`):**
- **Base: Paris 1589** (Beys) **for all four letters**: the only complete edition printed in Busbecq's lifetime, and
  the last text he had a hand in. Von Martels found "other changes and corrections in the edition of 1589" and
  Plantin's letters showing "Busbequius' concern with the edition". The same summary says 1589 was printed quickly,
  with "many printing errors", and that later printers' corrections, Elzevir 1633's among them, made the text worse.
- **The pages to read: MDZ's Paris 1595** (bsb10206785), on one condition. It has the same collation as 1589 (A–Z8
  AA4) and the same misfoliation (186 numbered for 188 leaves; USTC 116563 and 116564), so it is very probably the
  1589 sheets reissued with a new title page. Before the fetch, one or two pages are compared with a 1589 copy. If
  they match, it is read as 1589 and cited as 1589. If they differ, 1589 needs a scan of its own and Paris 1595
  becomes a voter.
- **Voters**, in this order:
  - **for letter I: 1582, then 1581.** They are Plantin's two earlier printings, made in Busbecq's lifetime with
    corrections (von Martels).
  - **for letter II: 1582**, its first printing.
  - **for all four: Frankfurt 1595**, a separate setting with an index, and **Elzevir 1633**, whose clean OCR helps
    the vote but whose readings carry no authority (later "corrections").
- **How the earlier printings are used.** Where 1589 differs from 1581/1582 in more than spelling, phase 1 lists
  both readings. The printed text keeps 1589. The reading text keeps 1589 unless it is a misprint against the sense,
  and then the Plantin reading is the first evidence (the 1581 vs 1595 rowers, *x̄iv.* against *XXIV*, is the kind of
  place, `editions.md`).

*Changed from the working guess:* the working guess gave 1581/1582 authority over letters I–II. Von Martels's summary
says Busbecq's corrections continued into 1589, so 1589 is the later authorial text for I–II as well, and the earlier
printings are evidence, not the base. Taking 1581 as base for letter I alone would also mix two printings' spelling and
punctuation in one work.

*Open:* a 1589 page to compare. Both online leads failed (2026-12-20): Gallica's copy is a printing of 1636 (your
reading of its title page), and SLUB Dresden refused us both. No scan of a 1589 copy is known. Three ways on:
- **(a) Go ahead on Paris 1595, recommended.** Its sheets are cited as "1589 (the 1595 issue)", and the doubt is kept
  open in the transcription summary. The collation and the misfoliation match, and the risk is small: if Paris 1595
  is a page-for-page resetting rather than a reissue, it is still Beys's text for the Plantin house, six years after
  1589 and three after Busbecq's death, and the comparison can be made whenever a 1589 page turns up. Anything it
  changed would come out then as proposals against `text/orig/`.
- **(b) Ask a library for one image** of a 1589 copy: a page of letter I and the title page. Copies are at the
  British Library (10126.aaa.40), the Bodleian (Allen f.13), the Mazarine (8° 22986-1), KB Brussels and others
  (USTC 116563). This means a message from you to the library, so it is your call; it can run in parallel with (a).
- **(c) Wait** for a scan before the fetch (prompt D). Not recommended: nothing suggests one is coming.
- **WorldCat** asks to accept OCLC's terms before searching, so the last check for a modern edition is yours to run
  if you want it.

### B2. Scope (needed before the fetch, prompt D)

**Recommendation: the four letters only**, with their own headings, dedications and closings. The *De re militari
contra Turcas instituenda consilium* printed with them, and the later letters to Rudolf II, left for later: added as
further divisions if the four letters go well, under the same work.

*Why:* the four letters are the work readers know, and already about book-length (proposal §6). CAMENA already has
the letters to Rudolf II (`candidates.md`), so they are not "only as page scans", the series' criterion. The
*consilium* qualifies but is a different kind of text (a military memorandum); it would be a natural fifth division
once the pipeline is proved.

*From the survey:* the *consilium* is printed with letter I from 1581 on, and in 1589 it follows letter IV: about
9,900 words on 47 pages of the Paris copy, a seventh of the whole. Leaving it out of the first release does not
prevent adding it later.

### B3. Citation (needed before the port, prompt C, with the series' S2)

**Recommendation: *Ep.* 1.23** (the letter, then the section), ids `busbecq:Ep1.23`, section 0 a letter's heading;
each section linking to its page in the base edition. The Elzevir 1633 page given beside it only if the survey shows
that the scholarship and the translations cite 1633's pages (the proposal says older scholarship does; not checked).

*Why:* *Ep.* 1–4 follows the work's own title; sections follow series S2. A second page reference is worth its
column only if readers will meet it in the literature.

### B4. Non-Latin text (needed before the reading, prompt E)

**Recommendation:**
- Greek, Turkish and other foreign words, and the Crimean Gothic word list in letter IV (proposal §3), are read and
  printed **exactly as the base edition has them**, letters, accents and breathings included, with **no macrons**
  and no normalization, in both the printed text and the reading text;
- each foreign span **marked** in the master so the builders can set it apart (italic, or Greek in a Greek face)
  and the macron and spelling steps skip it;
- a foreign word **inflected as Latin** (a Turkish title with a Latin ending) is Latin: its ending takes a macron
  where morphology fixes one, its stem stays as printed (`brief.md`, Macrons);
- the Gothic list **set as a table** (word, Busbecq's Latin gloss), as the page lays it out: in Paris 1595 it is a
  two-column list of about 80 lines (OCR of canvases 271–272 seen; the page image not yet);
- where the voters print a foreign word differently, both forms recorded in phase 1 as a wording doubt: for the
  Gothic list, the printings' differences may matter to linguists, so they are listed in full in the transcription
  summary.

*Why:* the Gothic list is the work's best-known passage for scholars (proposal §3, `candidates.md`), and any
normalization would destroy its value. The readers need to know the rule before they read, because the rule is to
take it all from the page in one pass.

### B5. Reader aids (needed before phase 2, prompt F)

**Recommendation:**
- **Notes identifying people and places**, many of them Ottoman, in the series' note form (one line, in Latin, fixed
  formulas): who a person is, with dates where known, and the modern name of a place (*hodiē Amasya*). Only where a
  reader cannot follow the passage without it, and only from a source actually read (the translators' notes, if they
  identify people and places, are a starting point, each checked against a modern reference).
- **Busbecq's own marginal notes**, if the base edition has them, kept in the printed text and made notes in the
  reading text (or left out) by a call per division.
- **A gloss of rare or post-classical words**: not now. Decide after letter I's pilot, as the proposal says, since it
  would be a new series-wide feature.

*Note on the series' rule "no modern opinions":* an identification of a person or place is a fact, not an opinion,
and is allowed; a note on whether Busbecq is right about something is not.

*Open inside it:* the *hodiē* formula. Castellio's notes ruled out *hodiē* together with modern opinions (its
`brief.md`, the note rules of 2026-11-18). Here it would only introduce a place's modern name, a different use, so it
is recommended, but it reverses a word the Castellio notes banned, so it is your call.

### B6. Parallel translation on the site (needed before the build, prompt G)

**Recommendation: Forster and Daniell (1881) beside the Latin**, section by section, aligned by the readers in phase
2; Forster's 1927 translation only after its status is checked.

*Why:* the 1881 translation is public domain, and on Project Gutenberg (eBooks 53629, 53681), so it is already a
clean text; it is also the translation decision 1 uses to check the reading. Its translators do not name one Latin
base: they cite the Elzevir edition and say that in the Bajazet passage of letter III they "followed the readings
given in all the editions prior to the Elzevir" (note 225). So a difference between it and 1589 may be a difference
between printings, which the translation check has to allow for. For 1927, a work first published that year would
have left US copyright on 2023-01-01 under the 95-year term, but the site is read everywhere: the translator's death
date (for life-plus-70 countries) and whether the 2005 reprint adds anything new are unchecked. The catalogues
disagree on its base (Elzevir "1663" at Stanford, 1633 elsewhere: `editions.md`).

*Cost:* aligning a translation to sections is a pass of its own (Castellio's parallel Bibles came already numbered).
If it proves expensive, the site can link the translation by letter instead.

### B7. Names and the title (needed before phase 2, prompt F)

**Recommendation:**
- **Classical forms where Busbecq uses them** (*Byzantium*, *Amasia*), spelled and macronized as Gaffiot heads them.
- **Turkish, Hungarian and other names as Busbecq spells them**, one form per person and place (his most frequent),
  decided once each in `data/review/names.md`; stems unmarked where no Latin or Greek source gives a quantity, Latin
  endings marked (`brief.md`, Names).
- **The title in the reading text by the series' spelling rules**: *Legātiōnis Turcicæ Epistulæ Quattuor* (C51's
  *epistula*); the printed text keeps the base edition's title as printed. Say if you would rather keep the title as
  the book is known (*Epistolae*) everywhere, as a fixed name.

*Why:* the names rule is the series' (`brief.md`); the title is the first place where a series spelling rule meets a
famous name, so it is put to you rather than applied.

## Decided

| # | Date | Decision |
|---|---|---|
| 1 | 2026-12-20 | **The Project Gutenberg translation flags possible misreadings** (Nathan: "Be sure to use it as a resource to flag potential misreadings of the Latin which deserve a closer look."): Forster and Daniell's *Life and Letters of Ogier Ghiselin de Busbecq* (1881; Gutenberg eBooks 53629 and 53681) is set beside the Latin as read in phase 1, and each place it disagrees is read again on the page (PLAN.md, phase 1, the translation check); the page decides. |
