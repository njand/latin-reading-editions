# Maffei: for Nathan

Giovanni Pietro Maffei SJ, *Historiarum Indicarum libri XVI* (Florence 1588): decisions for this work. The
series-wide ones are in the root `HUMAN.md`; the first work since 2026-12-20 (root `HUMAN.md` decided 4).

## Now

- **Book 1 is settled** (2026-12-22, gate 2, decided 14): the reading text is `text/L1.xml`; the ledger is
  `data/status.tsv`.
- **Book 2 is settled** (2026-12-23, gate 2, decided 35): the reading text is `text/L2.xml`, 52 sections, 17 notes. No map yet.
- **Book 3 is settled** (2026-12-23, gate 2, decided 38): the reading text is `text/L3.xml`, 56 sections, 12 notes. No map yet.
- **Books 4–11 are in phase 2** (2026-12-23): words and layout in the drafts (`text/draft/L4.xml`–`L11.xml`), all passing `check`; reports `data/review/L4-phase2-report.md` … `L11-…`; the questions
  gathered in `data/review/L4-L11-questions.md`. Nothing of it approved yet. To come: names, notes, places, proofread.
- **The whole printed text is read** (2026-12-23): books 12–16 and the dedication in `data/witnesses/read/`. Gate 1 is done for all of it.
- **Maps** (2026-12-23): a redrawing of book 1's and drafts for books 2 and 3 wait for approval.
- **The whole printed text is approved** (2026-12-21/23, gate 1, decided 5, 20–23, 25, 27–31, 40, 41): all sixteen books and the dedication: `text/orig/L3.xml`, 56 sections;
  `text/orig/L4.xml`, 63; `text/orig/L5.xml`, 63; `text/orig/L6.xml`, 48; `text/orig/L7.xml`, 73; `text/orig/L8.xml`, 102; `text/orig/L9.xml`, 59;
  `text/orig/L10.xml`, 71; `text/orig/L11.xml`, 82; `L12.xml`, 101; `L13.xml`, 88; `L14.xml`, 78; `L15.xml`, 80; `L16.xml`, 104; `Ded.xml`, 3.
- **The survey is done** (2026-12-20, prompt B): `editions.md` and `data/calibration/scans.md`. In short:
  - **Size:** the sixteen books are about 166,000 Latin words on about 331 pages of the Florence edition (books of
    7,000–14,000 words each): about 2.4 times Busbecq's letters.
  - **Scans:** the first edition (Florence 1588) only on archive.org, from Google Books, with archive.org's OCR (ABBYY FineReader 11.0, per the item's metadata), which gets
    about one word in four wrong on the page scored. MDZ has Cologne 1589, Venice 1589, Cologne 1590 and 1593 and
    Antwerp 1605 with hOCR making about three to six errors on the same passage besides long s.
  - **Modern edition:** none found (one search; WorldCat not searched); no modern translation, so no translation check.
  - **A question for the base:** Cologne 1589's title page says "Omnia ab Auctore recognita" (M1).
- **The collation test is done** (2026-12-20, `data/calibration/collation-1588-1589.md`): no difference in wording
  between Florence 1588 and Cologne 1589 on the dedication and one page each from books 1, 6, 11 and 16. Florence
  stays the base (decided 1); M1 is settled.
- **M2 is decided** (decided 2): the sixteen books plus the dedication.
- **M3 is decided** (decided 3); the port (C1) is done.
- **Book 1 is voted** (prompt D, 2026-12-20, `data/calibration/vote-L1.md`): the voted lines have 91% of words
  right on two pages read on the image (the raw OCR about 50%).
- **M4 is decided** (decided 4): non-Latin words; `orig` reads the `{code:…}` spans.
- **Book 1's printed text is approved** (decided 5, 2026-12-21): `text/orig/L1.xml`, 76 sections; read on the page
  in prompt E (`data/review/L1-transcription.md`).
- **Next:** book 1, phase 2 (the reading text and notes), and the reading of book 2. Still open: *&* kept as
  printed or written *et* in the printed text.

## Decisions waiting

M1–M4 are settled (decided 1–4); M5–M7 are placeholders, numbered as `PLAN.md` and `CLAUDE.md` cite them, to
be filled before the prompts that need them.

- **M1. Base edition and voters** (needed for prompt C).
  **Recommendation: Florence 1588 (Giunti) as base, after a short collation test; voters Cologne 1589, Venice 1589,
  Antwerp 1605 (MDZ hOCR), in that order.**
  *Why:* it is the first edition, printed in Maffei's lifetime and in Italy. Its page image is legible although
  stained (book 1, p. 1 read). Its own OCR is poor, but the MDZ voters are good, and every line is read on the page
  in phase 1 anyway; the vote matters less than the reading.
  *The open point:* Cologne 1589 (and 1593, and Caen 1614) claim "Omnia ab Auctore recognita". If Maffei really
  revised the text for Cologne, Cologne 1589 should be the base: its scan and OCR are also the better ones. One page
  shows the two agreeing in wording. *Proposed test* (prompt C or D, before fetching book 1 for good): set Florence
  against Cologne 1589 on one page each from books 1, 6, 11 and 16 and on the title and preface. If the wording
  differs in ways that look like an author's (added or recast clauses, corrected facts), recommend Cologne 1589; if
  only spelling and misprints differ, keep Florence.
  *Test result (2026-12-20):* no wording differences in about 2,000 words (the whole dedication; pp. 15, 115, 217,
  321). Spelling and setting only (Cologne writes out *-q.* and adds accents). **Florence 1588 stays the base;
  settled by decided 1.** `data/calibration/collation-1588-1589.md`.
  *Alternatives:* Cologne 1589 now, without the test (better scan, claimed revision, but a German reprint); a cleaner
  scan of another 1588 copy, if Gallica, e-rara, BDH or Internet Culturale has one (not yet looked for).
- **M2. What is edited** (needed for prompt D). **Recommendation: the sixteen books (`L1`–`L16`), with the dedication
  to Philip II as a short front-matter division**; the *Selectarum epistolarum ex India libri IV* (other men's letters
  in Maffei's Latin, about as long again) and the *Life of Ignatius* (a separate work) left for later, as Busbecq's
  *consilium* was. The index is not edited. **Accepted 2026-12-20 (decided 2).** The dedication's division id is
  set with the work's config in prompt C, alongside M3.
- **M3. Citation form** (needed for prompt C: `work.tsv` and the TEI ids). **Recommendation: division ids `L1`–`L16`
  and `Ded` for the dedication; section ids `L1.12`, `Ded.1` (global `maffei:L1.12`); shown to readers as *Hist. Ind.*
  1.12 and *Hist. Ind.* Ded. 1, with the Florence page and margin letter beside each section (*p. 15 B*).**
  *Why:* Arabic book numbers in the ids keep them short and sortable, as decided 6 already writes them. *Ded* is the
  Latin *dedicatio* and reads as itself; Maffei calls the piece nothing (its heading is the addressee). *Hist. Ind.*
  follows the short title the printings use in their running heads (*Historiarum Indicarum*). The Florence page and
  letter give a reader a way into the 1588 book and the older literature (which, unverified, cites Maffei by book and the page of whatever printing it used).
  *Alternatives:* Roman book numbers for readers (*Hist. Ind.* I.12; ids stay Arabic); `L0` for the dedication (sorts
  first, but says nothing); citation by Florence page and letter alone (no numbers of ours; decided 6 rules this out
  as the main form). **Accepted 2026-12-20 (decided 3).**
- **M4. Non-Latin words** (needed before the reading, prompt E).
  *What there is* (Florence's OCR, the whole work, searched 2026-12-21): **no Greek letters** (none in 323,000
  OCR words), and no Portuguese or other vernacular sentences seen. What Maffei has instead is **native terms**,
  usually introduced as such: about 230 places with *vocant*, *appellant*, *vocabulo*, *lingua*, *vulgo*. Most
  carry a Latin ending (*quos vulgo Caimales vocant*, *quam mandiocam appellant*, *quem vocant Bendaram*, *zalam*,
  *caracoram*, *Tamendoas*); a few are bare words given as the native word (*lingua Mir, hoc est dux*; *Cabim
  incolae appellant*; *xa*, the Shah's title). Florence sets these terms in roman like the Latin around them
  (p. 24, read on the image: *Zamorinum*, *Caimales*, *Naires*). Names of people and places (*Vascus Gamma*,
  *Calecutum*) are M7's, not this.
  **Recommendation** (Busbecq B4 and `brief.md` applied to Maffei):
  - **A term with a Latin ending is Latin** (*Caimales*, *mandiocam*, *Bendaram*): not marked as foreign, in either
    layer. In the reading text its stem keeps Florence's letters (u/v, i/j and the series' spelling rules aside) and
    takes no macron unless a dictionary marks it; its ending takes the macrons morphology fixes (`brief.md`, Words
    no dictionary marks). Each such term goes once into the work's words list in phase 2 (with M7's names), where a
    note can gloss it.
  - **A bare native word, given as the word of another language and not inflected** (*Mir*, *Cabim*, *xa*), and any
    longer stretch in another language should one turn up, is **marked foreign** in both layers
    (`<foreign xml:lang="…">`, `docs/tei.md`): printed exactly as Florence has it, no macrons, skipped by the
    spelling and macron steps, styled apart by the builders (italic). Its language code only when Maffei names the
    language (*Arabica lingua* → `ar`) or it is certain; otherwise `und` (undetermined) and the language left to
    the note.
  - **How the reader records it** (phase 1, read lines): the span in braces with its code, inside the text column:
    `lingua {ar:Mir}, hoc est dux`. `orig` turns it into `<foreign>`; a span broken over a line is closed and
    reopened (`{und:Ca-}` / `{und:bim}`). This needs a small change to `pipeline/orig.py` (and a test) before
    prompt E. Florence prints no braces; its OCR has about 170 stray ones (*n{orbo*, *pr{cfediis*), which can come
    through into the voted lines the reader starts from, so `orig` refuses any brace that is not a well-formed
    `{code:…}` span.
  - **Where the voters spell a native word differently**, the readings are listed as a wording doubt in phase 1.
    The printed text keeps Florence's; the reading text's choice is phase 2's, with M7.
  - **Greek**, should any appear (none in the OCR, which may miss it): read exactly as printed, accents and
    breathings included, marked `{grc:…}`.

  *Why:* Maffei, a Ciceronian, Latinizes almost every native word; marking all of them foreign would italicize
  hundreds of good Latin accusatives, against `brief.md`'s rule that what is inflected as Latin is Latin. Marking
  only the bare words keeps the italic for what a reader cannot parse. The readers need the rule before they read,
  because each page is read once.
  *Alternatives:* mark **every** introduced native term foreign, inflected or not (a reader sees at a glance what is
  not in the dictionary, but it breaks the series rule and the macron step would have to split stems from endings
  inside `<foreign>`); or mark **nothing** in phase 1 and find the bare words in phase 2 from the text (lighter
  reading, but against reading each page once for everything). **Accepted 2026-12-21 (decided 4).**
- **M5. Reader aids and notes** (needed before phase 2, prompt F). **Accepted 2026-12-21 with *hodiē* (decided 6).** **Recommendation:**
  - **Notes identifying people and places**, in the series' form (`brief.md`, Notes: one line, in Latin, fixed
    formulas, words written out): who a person is, with dates where known (*Henricus, Ioannis I fīlius, 1394–1460*),
    and a place's modern name (*hodiē Calicut*), only where a reader cannot follow without it, and only from a
    source actually read. Book 1 alone has some forty: the Portuguese kings and captains, the kings of Congo and the
    Jolof, Columbus, Covilhã and Paiva, and places from Ceuta to Calicut, many under Maffei's Latin or Latinized
    names (*Septa*, *Congum*, *Zaires*, *Calecutum*, *Melinde*).
  - **Notes on the printer's slips the reading text corrects** (`brief.md`, The text: "a misprint against the
    sense"): each correction proposed with its evidence and, once accepted, noted in one fixed formula giving the
    printed form (*Ed. 1588: quotamnis.*). Book 1 has about a dozen (*Guius*, *iurę*, *inueruallo*, *quotamnis*,
    *luoctuosa*, *concentum*, *parno*, *Barptolemæus* …). Spelling that is only the period's (*ijs*, *fædus*) is
    normalized by the spelling rules without a note.
  - **Florence's margin letters** (A–F) are not notes: they stay in the printed text as references, and each
    section cites its page and letter (*p. 15 B*, decided 3).
  - **No gloss of rare or post-classical words** for now (as Busbecq B5): decide after book 1's pilot.
  *Open inside it:* the *hodiē* formula, as in Busbecq B5. Castellio's notes banned *hodiē* with modern opinions;
  here it only introduces a modern place name, so it is recommended, but it reverses that ban, so it is your call.
  *Why:* Maffei names many people and places the reader cannot place, often in disguise (*Zamorinus*, *Pretejannes*,
  *Taprobana*), and has no notes or marginalia of his own to lean on; a reader's edition needs the identifications.
  The slips need a note because the printed text keeps them and the reading text departs from it.
- **M6. Translation.** No modern complete translation found (`docs/candidates.md`), so no translation check; the
  Italian of Serdonati (1589) could serve the same purpose for sense, if wanted.
- **M7. Names and title** (needed before phase 2, prompt F). **Accepted 2026-12-21 (decided 7).** **Recommendation:**
  - **Classical forms where Maffei uses them** (*Taprobana*, *Prasum promontorium*, *Aurea Chersonesus*), spelled
    and macronized as Gaffiot heads them.
  - **Portuguese, African and Indian names as Maffei Latinizes them**, one form per person and place (his most
    frequent across the work, so a book's form may change when later books are read), decided once each in
    `data/review/names.md`: *Gamma*, not *Gama*; *Emmanuel*, *Calecutum*, *Zamorinus*, *Couillanius*. Spelling by the
    series' rules (u/v, i/j: *Paiva*, *Covillanius*); stems unmarked where no Latin or Greek source gives a quantity,
    Latin endings marked (`brief.md`, Names). A misprinted name (*Barptolemæus*) is corrected with a note (M5).
  - **The title in the reading text by the series' spelling rules**: *Historiārum Indicārum librī XVI*, the author as
    *Jōannēs Petrus Maffeius* in the series' spelling (corrected 2026-12-21: the series' i/j rule writes the
    consonantal I of *Ioannes* as j; *Iōannēs* in the first draft of this item was a slip); the printed text keeps Florence's title as printed. Say if you would rather keep the
    title as the book is known (*Historiarum Indicarum libri XVI*) everywhere, unmarked, as a fixed name.
  *Why:* the names rule is the series' (`brief.md`); Maffei's Latinized forms are part of his Latin and the reader
  meets them again in later books, so his own form, kept consistent, serves better than the modern one (which the
  notes give, M5).

## Decided

| # | Date | Decision |
|---|---|---|
| 1 | 2026-12-20 | **M1: Florence 1588 as base, after the collation test** (Nathan: "Florence, after the test"). The test as M1 proposes it: Florence against Cologne 1589 on the dedication and one page each from books 1, 6, 11 and 16; author-like differences in wording send the question back to Nathan with Cologne 1589 recommended, spelling and misprints only keep Florence. Voters Cologne 1589, Venice 1589, Antwerp 1605. Test run the same day: no wording differences (`data/calibration/collation-1588-1589.md`), so Florence stays. |
| 2 | 2026-12-20 | **M2: the sixteen books (`L1`–`L16`) and the dedication to Philip II** as a short front-matter division (Nathan: "Accept M2"). The *Selectarum epistolarum ex India libri IV* and the *Life of Ignatius* are left for later; the index is not edited. |
| 3 | 2026-12-20 | **M3: citation form as recommended** (Nathan). Division ids `L1`–`L16` and `Ded`; section ids `L1.12`, `Ded.1` (global `maffei:L1.12`); shown to readers as *Hist. Ind.* 1.12 and *Hist. Ind.* Ded. 1, with the Florence page and margin letter beside each section (*p. 15 B*). |
| 4 | 2026-12-21 | **M4: non-Latin words as recommended** (Nathan: "Accept M4"). A native term with a Latin ending is Latin (not marked; stem as printed, macrons on the ending only); a bare native word, or any stretch in another language, is marked `<foreign xml:lang>` in both layers (code only when Maffei names the language or it is certain, else `und`), printed exactly, no macrons, italic in the builds; read lines write it `{code:…}` (`pipeline/orig.py`, which refuses stray braces); voters' differing spellings of native words listed as wording doubts; Greek, if any, read with accents and breathings as `{grc:…}`. |
| 5 | 2026-12-21 | **Book 1's printed text and its 76 sections approved** (Nathan: "Approve both"; *approved for now*, root `HUMAN.md`). Florence 1588 pp. 1–29 as read on the page, misprints kept; sections L1.1–L1.76 cut at turns of the narrative (Florence prints two paragraph breaks), numbers now fixed. Written by `python -m pipeline orig maffei L1` to `text/orig/L1.xml` (`data/review/L1-transcription.md`, `L1-sections.tsv`). |
| 6 | 2026-12-21 | **M5: notes as recommended, with *hodiē*** (Nathan). Latin one-line notes identifying people and places (dates where known; *hodiē* introducing a modern place name), only where needed and only from a source read; a fixed-formula note (*Ed. 1588: …*) for each printer's slip the reading text corrects; margin letters stay references, not notes; no gloss for now. |
| 7 | 2026-12-21 | **M7: names and title as recommended** (Nathan). Classical forms where Maffei uses them; otherwise Maffei's own Latinized form, one per person and place (his most frequent), decided in `data/review/names.md`, in the series' spelling; the title in the series' spelling and macrons (*Historiārum Indicārum librī XVI*), the printed text keeping Florence's. |
| 8 | 2026-12-21 | **The *Lūsītān-* stem rule** (Nathan: "Accept item 1", `data/review/macron-stems.md`). Every word beginning *Lusitan-* takes the stem *Lūsītān-* (Gaffiot *Lūsītānĭa*; Wiktionary *lūsītānus*, *lūsītānicus*; Morpheus's short ī overruled), whatever the ending, a decided form included. Kept as the work's first macron stem rule in `data/rules/macrons.tsv`, applied by `propose` after marking (`load_stems`, `apply_stems`; test `test_stem_rule`). Book 1: 54 words changed, nothing else (draft compared before and after). |
| 9 | 2026-12-22 | **Book 1's names** (Nathan: "Accept all three", `data/review/names.md`). No name in book 1 is printed two ways (misprints aside, for the notes). The stem *Mahomēt-* for the whole work (Wiktionary *Mahomētānus*; Gaffiot and Morpheus silent), a second row in `data/rules/macrons.tsv`; six endings morphology fixes on names no source knows (*Abassinōs*, *Abassinō*, *Abassinīs*, *Quiloīs*, *Melindiīs*, *Mahomēticīs*) and *Prasiæ* unmarked (Gaffiot's *Prāsiæ* is the Laconian town), as forms lines. Book 1: 10 words changed, nothing else. |
| 10 | 2026-12-22 | **Book 1's printer's slips and the notes mechanism** (Nathan: "Accept as recommended", `data/review/L1-misprints.md`). Eleven slips corrected in the reading text, each with the note *Ed. 1588: …* (decided 6's formula, kept though `brief.md` writes words out): *euchi*, *Guius*, *Occano*, *Crucę*, *quod* (→ *quoad*), *iurę*, *inueruallo*, *quotamnis*, *luoctuosa*, *concentum*, *parno*, each checked against Cologne, Venice and Antwerp. *Barptolemæus* is not a slip (every printing has it): kept as Maffei's form, which reverses M7's premise. *Icthyophagos* takes Gaffiot's *Ichthyophagōs* without a note; *omni spe*, *consultum fit*, *Coelio* kept. Notes come from `data/decisions/maffei.notes.tsv` (`id word note`), put by `propose` right after their word and numbered through the division. |
| 11 | 2026-12-22 | **Book 1's identifying notes, and places off the page** (Nathan: "Option 3 for the names notes sounds good"; then "Accept as recommended", `data/review/L1-notes.md`, 17 items). Footnotes in Latin for people, rulers and peoples by the formulas of item 1 (a ruler `<realm> rēx <reign>.`, a pope *Pontifex Maximus …*, anyone else `<what he was>, <birth>–<death>.`, a people `Gēns … (hodiē …)`), at a name's first mention; a place gets a footnote only where Maffei himself confuses or misnames it (Prasum, Ganaria). Place identifications live in `data/places.tsv` (stated or inferred, with sources and coordinates), published as an English index of places and on the maps. 45 notes appended to `maffei.notes.tsv` (56 with the 11 slip notes); propose re-run, check ok, tests OK, review checks 0 failed. |
| 12 | 2026-12-22 | **Misprints of one wrong or damaged letter are corrected silently** (Nathan, on the reading preview: note 1 *euchi* "clearly euehi" in his screenshot, so "no need for a note", and "Correct those silently"). Where the printed form is no word and one letter set wrong, turned or damaged gives it (*Guius*, *Occano*, *Crucę*, *iurę*, *inueruallo*, *quotamnis*, *parno*), the reading text corrects it with no note; the printed form stays in `text/orig/` and `data/review/L1-misprints.md`. A note is kept where the slip makes another word or adds a letter (*quod* → *quoad*, *luoctuosa*; *concentum* was a misreading of a smudge, `L1-orig-fixes.md` 3, applied). Changes decided 10 for these eight; 8 rows removed from `maffei.notes.tsv` (one, *euchi*, a misreading: see `L1-orig-fixes.md` 2). *euchi* was not a misprint: Nathan reads the page as *euehi* (`L1-orig-fixes.md` 2, applied). |
| 13 | 2026-12-22 | **Book 1's proofread** (Nathan: "Accept 1–14 and 16", `data/review/L1-proofread.md`). Ten macron and case corrections (*subterfūgī*, *vendentium*, *præsentiā*, *aspernandæ*, *prænōbilem*, *nōtīs* "known", *āviīs*, *sclopī* as printed, *Mēdica*, *Esāiās*); four commas restored from the print; the point after roman numerals dropped in the reading text; *Aquātiō Sānctī Blasiī*; new series spelling rules in `rules/orthography.tsv` after Gaffiot's main headword (*idcircō*, *-cūt-* for *-quūt-*, *exsul*, *artissimē*, *sulfur*, *sollert-*, *utrimque*, *aliquotiēns*, *totiēns*, *etiamnum*, *adgreg-*, *adfut-*, *adlex-*); Bemoinus's note gives his baptism (1488). Item 15 (*quō minus*, L1.71) left as printed; L1.61 *fit* found to be *ſit* on the page (Nathan, "Yes, ſit", on the Granada copy at 1200 dpi): a misreading, fixed in the printed text (`data/review/L1-orig-fixes.md` 4). |
| 14 | 2026-12-22 | **Book 1 settled** (Nathan: "Approve items 1–3", `data/review/L1-edition.md`). The reading text and its 47 notes approved for now and written to `text/L1.xml`; four homograph rows added (*Bætica* L1.4, *sit* L1.61, *hiemis* and *id est* L1.65), changing nothing; the printed text writes *&* as *et*, as `brief.md` says (closes the gate 1 question). `data/status.tsv` started; the draft removed. `propose` now refuses a settled division (`pipeline/status.py`, 4 tests; book 1's files byte for byte unchanged). |
| 15 | 2026-12-22 | **Book 1's unmarked names by the names rule** (Nathan: "Accept the name recommendations", `data/review/L1-names-quantities.md`). Forty names marked in the settled text, 137 copies (*Cālecūtum*, *Zāmōrīnus*, *Cocīnum*, *Gōa*, *Bornēum* …): a long vowel before another vowel is no reason against a mark. Seven stay unmarked: *Naires* (its *ai* may be a diphthong) and six on thin evidence (*Somatra*, *Chaunaria*, *Ganaria*, *Maddena*, *Terzanabale*, *Aquitimus*). |
| 16 | 2026-12-22 | **_Alphōnsus_, _Hēnrīcus_, and stem rules for the names that recur** (Nathan: "Accept all three", `data/review/L1-names-quantities-2.md`). Both marked in book 1 (30 copies), as Wiktionary heads them; 23 stem rows added to `data/rules/macrons.tsv`, so later books mark these names the same way. |
| 17 | 2026-12-22 | **The author is *Jōannēs Petrus Maffejus*, genitive *Maffejī*, in the reading text** (Nathan: "Yes to *Maffejus*", `data/review/L1-maffejus.md`). Amends decided 7's *Maffeius*: the i between vowels is a consonant, written j as in *plebeji*. Book 1's title and heading changed; later books' headings follow; the printed text keeps *MAFFEII*. |
| 18 | 2026-12-22 | **Our own titles are always in the normalized spelling** (Nathan: "I don't want the printed title to differ from our spelling normalization"). `work.tsv` and the title in `text/orig/L1.xml`'s header read *Jōannēs Petrus Maffejus, Historiārum Indicārum librī XVI: Liber Prīmus*. Only the heading transcribed from the page (*IOANNIS PETRI MAFFEII …*) stays as printed. |
| 19 | 2026-12-22 | **Book 1's remaining unmarked names** (Nathan: "Accept as recommended", `data/review/L1-names-quantities-3.md`). Sixteen more names marked, 35 copies (*Cānus* for Diogo Cão, *Guinēa*, *Malāca*, *Molūcās*, *Comorīnī*, *Tōrum*, *Abrahēmō* …); *Abdutōs* and 22 others stay unmarked. Eight stem rows added to `data/rules/macrons.tsv`, among them *goæ*, which the row *goa* missed. |
| 20 | 2026-12-22 | **Book 2's printed text approved for now** (gate 1; Nathan: "Accept as recommended", `data/review/L2-transcription.md`). Nineteen corrections to the read lines, most from the Granada copy of Florence 1588; among them *cæso præsidio* (35.33) and *conserendas manus* (37.15). *logue* (36.10, for *Iogue*) is printed as it stands and corrected silently in the reading text. 52 sections, L2.1–L2.52. The phase 2 proofread should use both copies. |
| 21 | 2026-12-22 | **Book 3's printed text approved for now** (gate 1; Nathan: "Accept both", `data/review/L3-transcription.md`). Eighteen corrections to the read lines, most from the Granada copy, and a catchword read as text (p. 56) removed. **p. 60, missing from the archive.org scan, is taken from the Granada copy**: leaf 60070, its page break linked to the Granada record and the copy named in the header (`data/witnesses/copies.tsv`, read by `pipeline/orig.py`; the same way is open for book 10's p. 192). 56 sections, L3.1–L3.56. |
| 22 | 2026-12-22 | **Book 4's printed text approved for now** (gate 1; Nathan: "Accept both", `data/review/L4-transcription.md`). Thirty-one corrections to the read lines, most from the Granada copy. *frustra* (86.14, struck through in both copies) stays in the printed text; the reading text will have *frusta* with a note. 63 sections, L4.1–L4.63. |
| 23 | 2026-12-22 | **Book 5's printed text approved for now** (gate 1; Nathan: "Accept all", after seeing the two doubtful marks enlarged; `data/review/L5-transcription.md`). Thirty-one corrections to the read lines, most from the Granada copy; among them *ê vicinis* (107.42) and the full stop after *fallacia* (90.53), printed as the type has them. 63 sections, L5.1–L5.63. *magistratum exercenti* (104.5) stays in the printed text; phase 2 decides whether the reading text takes *Præturam* (Cologne 1589; Venice 1589 on a pasted slip) or keeps it with a note. |
| 24 | 2026-12-22 | **Book 2's words, layout and punctuation accepted for the draft** (Nathan: "Accept both", `data/review/L2-words.md`, `L2-layout.md`; not yet gate 2). Thomas's words to the dead boy (L2.24) in quotation marks inside the paragraph, reported speech without them (L2.34); 12 long sections split in two; 7 misprints corrected in the reading text only; 4 double readings as drafted. 19 spelling rows added to `rules/orthography.tsv` (*adfuit*, *sollicit-*, *exsert-*, *circumd-* …), which change nothing in settled book 1. |
| 25 | 2026-12-22 | **Book 6's printed text approved for now** (gate 1; Nathan: "Accept book 6", `data/review/L6-transcription.md`). Two corrections to the read lines from the Granada copy (*consilii* 116.53, *è* 118.4); *Chia* marked `zh`, as the other four Chinese words; 48 sections. `text/orig/L6.xml`. |
| 26 | 2026-12-22 | **Book 2's names under the names rule** (Nathan: "Accept as recommended", `data/review/L2-names-quantities.md`). All 30 proposed are marked (*Trimumpāra*, *Cranganōr-*, *Caprālis* …; 29 rows in `data/rules/macrons.tsv`, three forms lines); the common nouns *mandiōcam* (stress) and *miticālium* (source language) too, by Nathan's word, though *xequem* and *Tambul* are unmarked in book 1; *Vaipinum* stays unmarked (short *i* in Malayalam). |
| 27 | 2026-12-22 | **Book 7's printed text approved for now** (gate 1; Nathan: "Accept book 7", `data/review/L7-transcription.md`). Eight corrections to the read lines, all checked on both copies (seven stops and letters: *abducendi.* 125.3, *ne* 127.15, *aditu,* 128.50, *vnum,* 135.46, *Sudamicinus,* 135.51, *est,* 135.53, *iaculantibus.* 137.45; and *vt pote* 139.14 as two words); *Molana* left unmarked, as the man's name; 73 sections. `text/orig/L7.xml`. |
| 28 | 2026-12-23 | **Book 8's printed text approved for now** (gate 1; Nathan: "Accept both", `data/review/L8-transcription.md`). Six corrections to the read lines: *vulgata,* 154.16, *euentu* 156.9 (Granada; Rome has *euentn*), *naues:* 156.21, *saucii* 156.54, *superscribitur,* 163.30 (less certain), *ẽ vulneribus* 166.26 (the type's stroke, as with *ê vicinis* 107.42; a tilde, since the printed text has no macrons). *terradas* 151.40 left unmarked, as declined Latin; *betele* keeps `ml`. 102 sections. `text/orig/L8.xml`. |
| 29 | 2026-12-23 | **Book 9's printed text approved for now** (gate 1; Nathan: "Accept both", `data/review/L9-transcription.md`). Three corrections to the read lines: *amantior;* 169.21, *Nec mora.* 185.16 (the mark above the stop is ink from p. 186), *iusidiis* 185.40 (a turned letter, kept as printed). Where the copies differ, kept as read: *Codicillo* 169.33 (Granada *codicillo*), *placuisset;* 177.36 (Granada a comma). 59 sections. `text/orig/L9.xml`. |
| 30 | 2026-12-23 | **Book 10's printed text approved for now** (gate 1; Nathan: "Accept both", `data/review/L10-transcription.md`). P. 192, missing from the archive.org scan, taken from the Granada copy, as p. 60 was (decided 21). Seven corrections to the read lines: *ali-* 194.3, *ê Lusitanis* 196.12, *Siriagum* 197.15, *sanxit.* 197.17, *conuersæ:* 201.54, *vestigalium* 205.41 (a misprint, kept as printed), *perstarent;* 192.50 (the least certain). P. 191 numbered 191, as the Granada copy prints it (Rome 181). 71 sections. `text/orig/L10.xml`. |
| 31 | 2026-12-23 | **Book 11's printed text approved for now** (gate 1; Nathan: "Accept both", `data/review/L11-transcription.md`). Ten corrections to the read lines: *posuit:* 210.10, *subiit:* 210.17, *solicitus,* 213.9, *vocaret* 214.19 (the least certain: Rome has a stray stroke above), *Zebitum* 216.54, *Solimano,* 218.15, *Patiecus* 219.17, *matitimæ* 221.37 (a misprint, kept as printed), *Castrius* 222.22, *bella,* 225.8. 82 sections. `text/orig/L11.xml`. |
| 32 | 2026-12-23 | **The EPUB and PDF show only the section number (*1.12*) beside a section**, not the Florence page and letter (Nathan: "Let's only display the upper number in this edition"). Amends decided 3 for these two formats; the pages stay recorded in `text/orig/`. The title page has the author in the genitive with the title, all in capitals, as Florence 1588 does, with the whole name on one line (`byline` in `work.tsv`). |
| 33 | 2026-12-23 | **Book 1's map goes in the EPUB and PDF** (Nathan: "Add the map"). `works/maffei/maps/`: in the PDF two facing pages turned sideways, before the book; in the EPUB images, with the voyages and the index of places as text. Lettered in EB Garamond, as the book, and its index cites sections as *1.6*. |
| 34 | 2026-12-23 | **Book 2's identifying notes and places** (Nathan: "Accept as recommended", `data/review/L2-notes.md`, 6 items). 17 footnotes: 14 people, *Petrō Dīā* corrected as *Rēctē Jācōbō*, and two islands Maffei misnames or misplaces (*Conceptiōne*, *Cūriam mūriam*). No note on six names Maffei explains (*Trimumpāra* among them) nor on the tomb at Mecca. 29 new rows in `places.tsv`. |
| 35 | 2026-12-23 | **Book 2 settled, approved for now** (gate 2; Nathan: "Accept as recommended", `data/review/L2-proofread.md`, 13 items, and `L2-edition.md`). 29 corrections from the proofread. New series rules: *quisnam*, *nōnnūll-*, *nōnnihil*, *necnōn* joined, *procul dubiō* apart, *mixt-*, *exstīnct-* and *exsting-*, *pænīnsula*, *adluī*; the stem *vāst-* for this work. Four words of settled book 1 changed to match (*nōnnūllī*, *admixtīs*, *exstīnctō*, *pænīnsulæ*), and the header of both files says where the trial releases are. |
| 36 | 2026-12-23 | **Book 3's words, names and layout accepted for the draft** (Nathan: "Accept as recommended", `data/review/L3-words.md`, `L3-names-quantities.md`, `L3-layout.md`). 15 spelling rules added to `rules/orthography.tsv`, 15 name stems to `data/rules/macrons.tsv`; *Sultānō* corrected in settled book 1. Left: the notes and places, then the proofread. |
| 37 | 2026-12-23 | **Book 3's notes and places** (Nathan: "Accept as recommended", `data/review/L3-notes.md`, 5 items). 12 footnotes: ten people, the Jacobites, and *lōcusta* as a sea creature. 29 rows in `places.tsv`. *Suezium* → *Suēzium* in settled book 1, the place list and book 1's map. |
| 38 | 2026-12-23 | **Book 3 settled, approved for now** (gate 2; Nathan: "Accept as recommended", `data/review/L3-proofread.md`, 7 items, and `L3-edition.md`). 27 corrections from the proofread; new series rules *arcess-*, *sapphīr-*, *sæps-*, *artior*, *būcin-*, *holeribus*; *jūrisjūrandī* fixed in `pipeline/macrons.py`; *in præsentiā* throughout the work, one word of settled book 2 changed to match. |
| 39 | 2026-12-23 | **Slips in settled books 1–3 corrected** (Nathan: "Approve the fixes"; `data/review/series-fixes-2026-12-23.md`, 6 items, and `L4-L11-questions.md` 5f, 14 words). The headings of books 2 and 3 have *Liber*, not *Līber*; 21 words get their right macrons (2 in book 1, 6 in book 2, 13 in book 3). In book 11's printed text *re / rum* (226.12) is one word. Corrected release `maffei-v0.3.1`. |
| 40 | 2026-12-23 | **Books 12, 13 and 14: printed texts approved for now** (gate 1; Nathan: "Accept all three"; `data/review/L12-…`, `L13-…`, `L14-transcription.md`). 29 corrections to the read lines (16, 10, 3), most of them turned letters and stops that the Granada copy shows clearly. Where the two copies print different type in book 12, Granada is followed in three places (*auertere* 250.52, *Mecam.* 241.23, *leucarum* 243.17) and Rome in one (*nefas;* 241.43). *Chia* is `zh` as in book 6, *Dairi* `ja` both times, *Camis* unmarked like *Fotoques*. *Habebatur* 236.54 and *seditisos* 248.33, corrected in ink in both copies, stay as printed; the reading text corrects them. 101, 88 and 78 sections. |
| 41 | 2026-12-23 | **Books 15, 16 and the dedication: printed texts approved for now** (gate 1; Nathan: "Accept all three"; `data/review/L15-…`, `L16-…`, `Ded-transcription.md`). **With them the whole printed text is approved.** Book 15: 13 corrections; Granada followed for *etiamtum* 308.43 and *medullis:* 296.43, Rome for *Ioannes Rex* 297.26; *Amangustiano* 305.16, corrected in ink in both copies, stays as printed. Book 16: 6 corrections (one the margin letter E of p. 330) and *Scuum*, *Nibam* marked `und` like *Naxac*. The printed text keeps Florence's *in primis* 316.8 and *nupserant* 327.47, where the later printings have *præsertim* and *matrimonio sese illigauerant*; **open for phase 2:** whether the reading text follows them (and *Præturam*, book 5) or keeps Florence with a note. The dedication: no corrections. 80, 104 and 3 sections. |
| 42 | 2026-12-24 | **81 spelling rules from books 4–11** (Nathan: "Accept as recommended"; `data/review/L4-L11-questions.md` 1), in `rules/orthography.tsv` for the whole series. Ten words of settled books 1–3 changed to match: *inlībātum* 1.9, *tropæum* 1.14, *dēlēnītī* 1.16, *adsereret* 1.17, *quīnimmō* 1.21 and 1.44, *inlīberālem* 2.2, *tætrō* 2.9, *tæter* 2.18, *inliciendōs* 3.30; not yet in a release. |
| 43 | 2026-12-24 | **Printer's slips of books 4–11 corrected in the reading text** (Nathan: "Accept as recommended"; `data/review/L4-L11-questions.md` 2). *Frusta* 4.55 and *petauristæ* 6.11 corrected, each with a note; *convehendum* 10.27 kept, with a note; *Mitylēnæus* kept. *Max.* and *viii. Kal. Quintileis* written out: *Maximō*, *VIII kalendās Quīntīlīs*. |
| 44 | 2026-12-24 | **Places with two readings in books 4–11: the draft's reading kept in all** (Nathan: "Accept as recommended"; `data/review/L4-L11-questions.md` 3). 5.49 keeps Florence's *magistrātum exercentī*, with a note of the later printings' *præturam*. |
| 45 | 2026-12-24 | **Words joined or divided: 15 rules** (Nathan: "Accept all"; `data/review/L4-L11-questions.md` 4), in `rules/orthography.tsv` for the whole series: *nē quid*, *id ipsum*, *bene merendī*, *adfabrē factus* and the like apart; *utpote*, *vixdum*, *sīquidem*, *plūsne* joined; *aliquamdiū* for *aliquandiu*. Settled books 1–3 changed to match: *nē quid* 1.28; *aliquamdiū* 1.35, 2.3, 3.24, 3.37, 3.42, 3.44, 3.47; not yet in a release. *Sī quidem*, "if indeed", stays two words where the sense asks it (12.35 to read then). |
| 46 | 2026-12-24 | **Names and macrons made to agree across books 4–11** (Nathan: "Accept all"; `data/review/L4-L11-questions.md` 5a–5e). *j* between vowels in names wherever it is pronounced: *Cambaja*, *Raja*, *Sabajī*, *Bejānus*, and in settled book 3 *Gnaja* for *Gnaia* (text, note and draft map; not yet in a release). *Aroezius* and *Aerius* with the vowels apart. *Garziās*. Twenty-two forms marked in one book and not another (stems in `data/rules/macrons.tsv`); *Dīum* for now. The 29 macron errors of 5e corrected. *Arvanum*, *Bacianum*, *Colānus* wait for the names list. |
| 47 | 2026-12-24 | **Layout of books 4–11** (Nathan: "Accept as recommended"; `data/review/L4-L11-questions.md` 6). *Rēgīna* and *Episcopus* raised only where Florence prints a capital, as *Rēx*; *mare Rubrum*; titles of office lower case. A word named and declined as Latin stands plain, as in books 1–3; one cited in its foreign form has quotation marks (“Li”). A verse of Scripture in italics without marks (7.38; `⟨…⟩` in a layout row). A speech over several sections opens each with “ and closes once. Sentences Maffei leaves open stay so (6.48, 9.58, 10.39, 11.51). |
| 48 | 2026-12-24 | **Book 1's map is settled** (Nathan: "Book 1's map is settled, so don't change it without my approval"). The published files stay; the redraw of 2026-12-23 is a proposal in `maps/proposal-L1/` (`data/review/maps-2026-12-23.md` 1). The maps of books 2 and 3 are drawn by `maps/map_base.py`, a copy of the improved code. |
| 49 | 2026-12-24 | **The proofread of books 4–11** (Nathan: "Accept all"; `data/review/L4-L11-proofread.md`). No word missing or added in the eight books. 24 stems take Gaffiot's quantity (*narrāre, nuptiæ, triduum, vendere, deesse, ūsurpāre* …; `data/rules/macrons.tsv`); spellings and joins (*cēnāculum, prēlum, tamdiū, sī quid, simul atque*); single wrong forms (*sarmentōrum fascēs* 8.69, to have a note); punctuation. **27 places in settled books 1–3** changed to match (list in the page, item 5); not yet in a release. The rule carried over from the Castellio Bible that split a printed *tamdiu* is dropped. |
| 50 | 2026-12-24 | **Names, notes and places of books 4–11** (Nathan: "Accept all"; `data/review/L4-L11-names-notes.md`, from the eight pages `L4-names-notes.md` … `L11-names-notes.md`). 107 notes, one per person at the first mention in the work, corrections of Maffei beginning *Rēctē*; a governor of India is *Indiæ prætor*. 96 name stems and 59 single forms by the names rule. 157 places in `data/places.tsv`; 34 nobody could locate are left out. One place, one form: *Xoārem*, *Zanzibāris*, *Baciānō*. **Settled books changed in four words**: *Gangēticī* 2.26, *Abdālæ* and *Abdāla* 3.19, *Queixomen* 3.56; not yet in a release. |
| 51 | 2026-12-24 | **Words and layout of books 12–16** (Nathan: "Accept all"; `data/review/L12-L16-words.md`). *Percontārī* for *percunctārī*; *cōnsideō*, "sit", kept as Maffei's own verb (6.12, 6.26, 16.2); Florence kept against the later printings at 16.16 and 16.74, to have notes, as are *intergerīnōs* 13.58 and *avelam* 14.18. Scripture in Ignatius's letter in italics without marks; the Creed and the councils (16.63–64) in ‘…’. **Settled books changed in four words**: *percontārī* 1.25, *nōnās* 1.27 and 1.39, *percontandō* 3.1; not yet in a release. |
| 52 | 2026-12-24 | **The dedication's reading text and four notes** (Nathan: "Accept all"; `data/review/Ded-edition.md`): Philip II, Henry and John III of Portugal, the Society. Each king's note stands here, so none is repeated in books 1–16. |
| 53 | 2026-12-24 | **Five regional maps for books 4–16** (Nathan: "Accept all"; `data/review/maps-plan.md`): A western India, B Malacca and the Moluccas, C the Red Sea and the Gulf, D Magellan's voyage, E China and Japan. Each stands at the first book that needs it. A and B first; E after the places of books 12–15. Books 1–3 keep their own. |
| 54 | 2026-12-24 | **Book 4 settled, approved for now** (gate 2; Nathan: "Settle and publish"; `data/review/L4-edition.md`): `text/L4.xml`, 63 sections, 15 notes. The month is *Majus* in every form (*Majās, Majī* as *Majō*; decision 17): **two words of settled book 1** changed (1.27, 1.64). Released as `maffei-v0.4` (books 1–4), with the corrections to books 1–3 of decisions 42, 45, 46 and 49–51. |
| 55 | 2026-12-24 | **The last read of all sixteen books and the dedication** (Nathan: "Accept corrections"; `data/review/L1-L16-last-read.md`): about 120 small changes. Wrong endings and stems (*armātīs, secūrī, suspīciō*); one word, one form (*sīcutī, necopīnātus, sī qua, quōquōversum, cōnīxus, cōnīveō, Comorīnī, Ciālēnsis, Thōmæus, Paravāna, Eleonōra, Colānum*); no point after a numeral. **25 changes in settled books 1–4**, not yet in a release. |
| 56 | 2026-12-24 | **Books 5–11 settled, approved for now** (gate 2; Nathan: "Settle and publish"; `data/review/L5-L11-edition.md`): `text/L5.xml` to `L11.xml`, 92 notes. **A second reader for endings only** reads every division before gate 2 from now on (`PLAN.md`, phase 2). Released as `maffei-v0.11` (books 1–11), with the 25 changes to books 1–4 of decision 55. |
