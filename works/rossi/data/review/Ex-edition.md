# Rossi's *Exempla*: the reading text, for approval (gate 2)

*Prepared 2026-12-29. One summary for the dedication and all 177 stories, about 64,700 words: `text/draft/Ded.xml` and `Ex.xml`. Both pass the TEI check.*

**Five decisions.** "Accept as recommended" covers all five.

**How it was made.** Eleven readers, one after another, chose the open vowel lengths in context (about 14,600 words decided) and set the punctuation, capitals and paragraphs; Claude read every run in full. A script compared every word with the printed text. Ten fresh proofreaders then construed every sentence beside the print, and the words marked otherwise than in the settled works were looked at one by one. No word is left without a decision.

## For your decision

### 1. The notes

430 notes, in Latin (`data/decisions/rossi.notes.tsv`). 50 say what 1644 prints where a slip is corrected (*Ed. 1644: …*). 381 were written by hand (one shares its place with a slip): they give references to Scripture and the classics, name people and places, and explain customs and unusual senses, about one to 170 words.

Two second readers, who had not written them, checked every one (`notes-check.md`): 321 of 383 stood, 58 were changed, 4 dropped and 2 added. Claude took all of it, and moved one more note (Ex.112, the pope's name, now after his election and no longer before it).

**How far to trust them:**
- Nearly all the references were read on a page or found in the corpus. `notes-check.md` lists the few whose exact number was not seen.
- Most dates and modern place names rest on search summaries or the names lists, not on pages read in full.
- Many minor people, and a few sayings, could not be found and have no note (the `% not found` lines of `sources/rossi/edit/notes/`).

**Recommended: accept them.**

**Decision:** Accepted (Nathan, 2026-12-29: "Accept all five").

### 2. People Rossi leaves unnamed

Rossi often withholds a name on purpose. Where the story is recognizable, a note names the person with *vidētur esse*:

| Story | The note says | How sure |
|---|---|---|
| 94, the rival's severed head brought to the husband | Caterina Canacci, killed about 1633, and Veronica Cybo, wife of Jacopo Salviati, at Florence | The story is told at length elsewhere with the same details; the year is not confirmed |
| 91, the physician in the well | Pier Leoni, 1492; the exiled prince is Piero de' Medici, drowned 1503 | Good; who ordered the death is disputed |
| 169, the brothers and their stepmother | The Massimo family, 1585; the poisoned brother Luca, 1599 | Good for the event; the source has five brothers, Rossi three |
| 76, the painter who dies in Holy Week | Raphael, 1520 | Fair; Rossi has him die on the Thursday, not Good Friday |
| 155, the prince who went to Jerusalem | Mikołaj Krzysztof Radziwiłł | Good; the pilgrimage, the book and the burial dress all fit |

A few more are of less weight (59, 92, 93, 111, 154, 158, 159).

**Recommended: keep them, with *vidētur*.** They are what a reader would most want to know.
*Alternative:* leave the names out and tell the stories' background in the preface.

**Decision:** Accepted (Nathan, 2026-12-29: "Accept all five").

### 3. Abbreviations

*D.* (*Dīvus*), *S.*, *B.*, *P.*, *F.*, *Jō.*, *Soc.*, *Pont. Max.*, *Congr.*, *Kal.*, *I. C.*, *S. R. E.* stand as printed, about 220 of them; only *Remp.*, *Reip.* and *Respub.* are written out (E7).
**Recommended: leave them.** They are ordinary in books of the time, and *Pont.* or *Soc.* explains itself.
*Alternative:* write out all but *S.*, *B.*, *P.* and *F.*

**Decision:** Accepted (Nathan, 2026-12-29: "Accept all five").

### 4. The text

**Recommended: settle it** (*approved for now*), with the calls below open to your reading in depth. The two files then move to `text/`.

**Decision:** Accepted (Nathan, 2026-12-29: "Accept all five").

### 5. Four vowel marks in settled works

The comparison with the settled works also showed four slips there: in Bidermann *impūnē* → *impūne* twice and *seque* → *sēque* (`works/bidermann/data/review/tales-vowels.md`), in Rougemont *religiōseque* → *religiōsēque* (`works/rougemont/data/review/Hist-vowels.md`). Bidermann's and Rougemont's published files would need a small new release to show them.
**Recommended: accept them.**

**Decision:** Accepted (Nathan, 2026-12-29: "Accept all five").

## Calls worth a look

**Corrected by the sense, against 1644.** Claude looked at each on the page image: 1644 prints what the note says. In several 1645 has the same word.
- *vīvīs* (*viris*) 17; *sclopō* (*scopo*) 20; *quīn* (*quia*) 21; *XIX* (*IX*) 24; *hominem* (*homines*) 29; *eandem* (*eundem*) 34; *cēperat* (*cœperat*) 56; *adversentur* (*adversetur*) 57; *tōtam* (*totum*) 62.
- The second *nōn* dropped before *impetrātūrum* 72; *ac* (*at*) 83; *quī* (*quæ*) 84; *quam* (*quem*) 87; *similēs essent* (*similis esset*) 91.
- *revorsiōnem* (*revorsoriam*) 121; *quæ* (*qui*) and *passī* (*passum*) 122; *dēbeam* (*debear*) 145; *stīpitēs* (*stipeos*) 153; *hortantur* (*hortatur*) 167; *quōrum* (*quarum*), *hāc* (*hæc*) and *sorōrēs dēfūnctæ* (*sorori defunctæ*) 170; *veterum* (*alterum*) 173; *nūllam* (*nullum*) 174.
- **Least sure:** 173 *veterum mōre Græcōrum*, and 145 *dēbeam*, which may be the author's own *debear*.
- In the dedication the year MDCLXIII is corrected to MDCXLIII (1643).

**Doubtful, kept as printed:** the dedication's *inruit … adigit*; 21 *fāmam*; 41 *penderint*; 48 *addūcis*; 51 *ejusdem* (Terence has *īsdem*; a note says so); 62 *animī sē aliēnī* and *tetigisse*; 66 *contrāxisse*; 87 *perceptus*; 90 *sī quod*; 97 *in Marsiīs*; 114 *etiam dare operam tempus* and *plūrēs*; 122 *dissidium* and *bīduī nesciō quod flūmen*; 143 *fūnctus*; 162 *prōmeritō*; 170 *ubique* and *dēcollent*; 171 *ē cōnspectū fuit*; 174 *cardinālis Camporæ*; 177 *ēmerint* and *dēcollāsse*.

**Read one way where two are possible:** 39 *legimus*, present; 47 *rēpēns*, "creeping"; 103 *inīquē*, adverb, as in the Psalm; 119 *eadem*, neuter plural; 122 *pecūnia*, nominative; 143 *texit*, "is weaving"; 163 *in eā urbe*, Ancona and not Rome; 175 the comma, so that the maid is acquitted; 177 *opera*, nominative.

**Uniform in this book and with the settled works:** *sēsē, abhinc, antequam, priusquam* as one word; *inl-, conl-, exs-, imp-, -cumque*; *lētālis, fēnum, sæpiō, exsilium, Deipara, homō*; *apostolus* in lower case.

**Names.** The vowel lengths of modern names follow the series' names rule (`data/names-quantities.tsv`); no source was looked up. *Ferrerius, Collabita, Elicona* and a few more have stems left unmarked.

**Shared code:** `pipeline/propose.py` can now correct a misprinted Roman numeral through a forms line (a test was added). It went into the repository with Bidermann's commit.

## Not done

- A misprint that gives good sense by itself would have passed all the readers.
- WorldCat was not searched for other copies or editions (`HUMAN.md`, Open).
- The preface, and a "where to begin" from the readers' two lists of best stories (`selection.md`), belong to phase 3.
