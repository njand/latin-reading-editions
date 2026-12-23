# *Maffejus*, gen. *Maffejī* (proposal)

**Status (2026-12-22):** for Nathan's decision (his question: "Should Maffei's name in the genitive have a j? Maffeji?"). Accepted and applied 2026-12-22.

**The problem.** Book 1's heading has *Maffeiī* and decided 7 (M7) gives the nominative *Maffeius*. The *i* between vowels is a
consonant, and `brief.md` writes j "wherever it is pronounced". The spelling step leaves *-eii* alone, so it missed this one.

**Evidence.**
- `rules/orthography.tsv`, row *plebeii* → *plebeji* (approved, Nathan, 2026-11-28): the same ending, for the same reason.
- The settled Castellio text writes *plēbejus* and *plēbejī* throughout (searched 2026-12-22).
- `python -m pipeline latin macron` (2026-12-22): no source knows *Maffeius*. Like names: *Pompeius* also *Pompējus*, *Pompejī*; *plebeius* also *plēbējus*.
- The *e* stays unmarked, as the brief leaves every vowel before j; the final *ī* is the genitive ending.

**What changes.** The reading text only. The printed text keeps *MAFFEII* in its heading. (`work.tsv` was first to keep the printed title's *Maffeius*; changed the same day, decided 18.)
The headings of later books follow. *Petreius* and *Sabaius* (books 2–5) raise the same question; they are left for those books' names lists.

**Apply:** in `works/maffei/text/L1.xml`:
- title: `<title>Jōannis Petrī Maffeiī,` → `<title>Jōannis Petrī Maffejī,`
- L1.0: `<head>Jōannis Petrī Maffeiī,` → `<head>Jōannis Petrī Maffejī,`

**Apply:** in `works/maffei/data/decisions/maffei.forms.tsv`, row `L1.0#1 MAFFEII`:
- form `Maffeiī` → `Maffejī`; note + `; consonantal i as j (L1-maffejus.md)`

**Apply:** the author's name in the reading text becomes *Jōannēs Petrus Maffejus* (amends decided 7), recorded as a new row in `works/maffei/HUMAN.md`.

**Decision:** Accepted (Nathan, 2026-12-22: "Yes to *Maffejus*"). Applied.
