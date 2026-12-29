# Bidermann's tales: the reading text, for approval (gate 2)

*Prepared 2026-12-28; accepted and settled the same day (now `text/`). One summary for the five tales and the author's preface, about 18,500 words: `text/draft/Arg.xml`, `II2.xml`, `I6.xml`, `I3.xml`, `III7.xml`, `I7.xml`. All pass the TEI check.*

**Three decisions.** "Accept as recommended" covers all three.

**How it was made.** Nine editing runs and Claude (the preface) chose the open vowel lengths in context, about 4,300 forms, and set the punctuation of every section. A script compared every word with the printed text. Fresh proofreaders then construed
every sentence beside the print. No homograph and no word that the sources leave unmarked is left without a decision. The doubtful words are already decided (`HUMAN.md` decided 7; `tales-words.md`, `extra-tales-words.md`).

## For your decision

### 1. The notes

222 notes, in Latin (`data/decisions/bidermann.notes.tsv`): Arg 5, II.2 52, I.6 43, I.3 45, III.7 35, I.7 42. 67 of them say what 1642 prints where a slip is corrected (*Ed. 1642: …*); some of those say more.
The rest give references to the poets and Scripture, name persons and customs, and explain words used in an unusual sense. All twelve notes promised in decided 7 are there.

A second reader, who had not written them, checked the 160 written by hand (`notes-check.md`): 148 stood, 12 were corrected and 2 added (I.113, III.92). None was dropped. Claude looked at each correction before taking it; all were taken.

**How far to trust them:**
- The passages were found in the corpus or a dossier, but many exact line and section numbers (Vergil, Horace, Ovid, Livy, Suetonius and most prose) rest on memory. `notes-check.md` lists which were counted on a page.
- I.39, Ter. *Ad.* 761–762: one older edition numbers these lines 765–766.
- I.56, *gallōs ex Indiā* as turkeys: *Gallus Indicus* is recorded as a name of the bird (Johnston, by a search extract), but older writers confused it with the guinea fowl. Bidermann names the guinea fowl separately in the next words.
- III.79, Count Eberhard's death in 1570: German Wikipedia for the dates; the likely Latin source (Crusius, *Annales Suevici*) was not read.
- I.127, *ubi* as "wherever", and I.105, *maculæ* as the holes of a grille: from the sense only.

**Recommended: accept them.** The line numbers that rest on memory can be checked before a release.

**Decision:** Accepted (Nathan, 2026-12-28: "Accept all three").

### 2. A note on the title of III.7

*Extrēma gaudiī lūctus* is Proverbs 14, 13 (*extrema gaudii luctus occupat*). The rule was to give titles no notes, so there is none, though II.22's has one for its corrected word.
**Recommended: add one**, `Prov. 14, 13.`, because the tale is built on the verse.
*Alternative:* leave it to the preface.
*As applied:* the note stands on the first word of III.78 (`Titulus hujus acroāmatis: Prov. 14, 13.`), because the published formats give a tale's heading no notes. So there are now 223 notes, 36 in III.7.

**Decision:** Accepted (Nathan, 2026-12-28: "Accept all three").

### 3. The text

**Recommended: settle it** (*approved for now*), with the calls below open to your reading in depth. The six files then move to `text/`.

**Decision:** Accepted (Nathan, 2026-12-28: "Accept all three").

## Calls worth a look

- **Corrected against both printings, by the sense alone:** II.22 title *profectiō* (*protectio*), II.39 *perquam* (*præ quam*), I.41 *At hæc* (*Ad hæc*). Each has a note.
- **Doubtful, kept as printed, with a note:** II.41 *signa*, I.46 *quem*, I.115 *cibāria lancī*, I.131 *Fortūnæ persōnam*, I.135 *aliquō usque ad*, III.82 *cujus*, III.85 *germānus*.
- **Doubtful, kept as printed, without a note:** II.20 *cūnctī*, I.45 *in tantum honōrem esse*, I.47 *plūs ūnum*.
- **The preface** has its opening from Munich 1654, because the leaf is missing from the copy of 1642; the first note says so.
- **III.7 differs from the event it seems to tell** (Waldenburg, 1570): there two men died weeks later, here three die on the spot (`III7-dossier.md`). The preface can say so.
- **Shared code:** `pipeline/macrons.py` now keeps the long *ē* of *dējūr-* before *j*. The tests pass, and Maffei, Icaria and Rougemont pass their checks unchanged.

## Not done

- The tales' own sources are not in the notes; they belong to the preface (phase 3).
- A misprint that gives good sense by itself would have passed all the readers.
- The page images of 1654 were not read for the notes, only its OCR.
