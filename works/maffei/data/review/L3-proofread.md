# Maffei book 3: the proofread (proposals)

*Prepared 2026-12-23. All seven items accepted and applied the same day.* The draft `text/draft/L3.xml`, with its 12 notes, read against `text/orig/L3.xml` by two readers, one after
the other (L3.1–28, L3.29–56; brief: `L3-proofread-brief.md`). No word is left out or added.

**Seven items: 27 changes in book 3 and one word in settled book 2** (item 5). All were made on a copy by one script (`proof3-apply.py`, session scratchpad),
each match checked once. There `propose`, `check` for books 1–3 and all 87 tests passed; the draft changed only in the 27 places, and no homograph is left
undecided. Evidence: `python -m pipeline latin macron`, unless said.

F = `data/decisions/maffei.forms.tsv`, L = `data/decisions/maffei.layout.tsv`, N = `data/decisions/maffei.notes.tsv`, O = `rules/orthography.tsv`.

## 1. Wrong forms (5)

| Section | Draft | Proposed | Why |
|---|---|---|---|
| 34 | *oblīviō præteritōrum indictā* | *indicta* | nominative, with *oblīviō* |
| 37 | *ē prōcērā stātūra* | *statūrā* | ablative; Gaffiot has the first *a* short |
| 41 | *dissonæ vocēs* | *vōcēs* | "voices"; *vocēs* is a verb. As book 2 |
| 54 | *squālent arentque* | *ārentque* | "are dry"; *arent* is "let them plough" |
| 55 | *in ea statiōne* | *in eā statiōne* | ablative |

**Apply:** in F, set the form of `L3.34#1 indicta`, `L3.37#1 statura`, `L3.41#1 uoces`, `L3.54#1 arentque`, `L3.55#1 ea` as proposed.

**Decision:** 2026-12-23, Nathan: "Accept as recommended". Applied.

## 2. A slip in the print: *magnam … numerum* → *magnum* (41)

*magnam pecoris et orȳzæ et caryōtæ numerum*: *numerum* is masculine and nothing else agrees with *magnam*. The read line and the OCR of other printings
in `data/witnesses` have *magnam* too, so it may be Maffei's own. The printed text keeps it.

**Apply:** append to F `L3.41#2 magnam magnum`; in L, row L3.41, `magnam pecoris` → `magnum pecoris`.

**Decision:** 2026-12-23, Nathan: "Accept as recommended". Applied.

## 3. Macrons (7)

*Hebraicē* (24), *Erythrā* (21, as *Erythræī*), *in Asiā* (2), *diīs* (14, as books 1 and 2), *prīncipium* (33), *servitiōrum* (31), *subrēptīcium* (27): Gaffiot in
each case but *diīs*. For the last, Wiktionary has a short *e*; Gaffiot is the judge of stems.

**Apply:** in F, set or append these forms: `L3.24#1 hebraice`, `L3.21#1 erythra`, `L3.2#1 asia`, `L3.14#1 diis`, `L3.33#1 principium`, `L3.31#1 seruitiorum`,
`L3.27#1 subreptitium`.

**Decision:** 2026-12-23, Nathan: "Accept as recommended". Applied.

## 4. Spelling, as series rules (7), and *jūrisjūrandī*

*accers-* → *arcess-* (2, 28; `brief.md` names *arcessō*), *sapphyr-* → *sapphīr-* (20), *sepsit* → *sæpsit* (32), *arctior* → *artior* (31), *buccin-* → *būcin-* (46),
*oleribus* → *holeribus* (54). For the last Gaffiot lists both *holus* and *olus*; Lewis & Short has it under *holus*.

*jūrisiūrandī* → *jūrisjūrandī* (54): you accepted this in `L3-words.md`, but the code turned the second *j* back into *i*, and I had not noticed. One line in
`pipeline/macrons.py` fixes it for *jūsjūrandum* in every case.

**Apply:** append to O the stem rows `accers arcess`, `sapphyr sapphir`, `sepsi sæpsi`, `arctior artior`, `buccin bucin` and the word row `oleribus holeribus`; in F set
*arcessat*, *arcessītō*, *sapphīrōs*, *būcinīs*; respell the seven words in L. In `pipeline/macrons.py`, `jv` returns its result with `jurisiur` → `jurisjur`.

**Decision:** 2026-12-23, Nathan: "Accept as recommended". Applied.

## 5. *in præsentia* → *in præsentiā* (3, 48; settled book 2 once)

Book 1 has *in præsentiā* six times (1.11, 20, 49, 55, 67, 74). When book 2 was settled I kept *in præsentia* there (`L2-proofread.md`, no change) without
having seen those. The dictionaries do not settle it; one form for the work does.

**Apply:** in F, `L3.3#1` and `L3.48#1 praesentia` → `præsentiā`; in `text/L2.xml`, `in præsentia repudiāvit` → `in præsentiā repudiāvit`.

**Decision:** 2026-12-23, Nathan: "Accept as recommended". Applied.

## 6. *Merin* → *Merim* (47)

The same ship is *Merim* in 43. One form for each name (`brief.md`).

**Apply:** append to F `L3.47#1 merin Merim`; in L, row L3.47, `Merin` → `Merim`.

**Decision:** 2026-12-23, Nathan: "Accept as recommended". Applied.

## 7. A comma and a note's place

- 24: *gregāriī mīlitēs aliquot, mulierum manūs … præcīderant*. The print has the comma; without it *aliquot* can be read with *mulierum*.
- 9: the note on *Laurentius Almeida* splits his name. Put it after *Almeida*.

**Apply:** in L, row L3.24, `milites aliquot mulierum` → `milites aliquot, mulierum`; in N, `L3.9#1 Laurentius` → `L3.9#2 Almeida`.

**Decision:** 2026-12-23, Nathan: "Accept as recommended". Applied.
