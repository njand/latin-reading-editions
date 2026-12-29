# The Castellio spelling rows, proposed for the series (S3, 2026-12-21)

`HUMAN.md` decided 8 approves `brief.md` and asks that Castellio's approved rows of `data/rules/orthography.tsv`
that are not names or words found only in the Bible be shown as a list before they apply. They are now in
`rules/orthography.tsv`, every row with status `proposed`, each note keeping Castellio's own reason (its decision
numbers are Castellio's, not this series').

**Carried over: 989 rows** of Castellio's 1,009 approved.
- 3 patterns: *ae → æ*, *oe → œ* (with the exceptions *aër*, *poëta* …), consonantal *i → j*.
- 157 stems: *ad-* and *con-/in-* kept unassimilated or assimilated form by form as Gaffiot heads them (*adfer-*,
  *conloc-*, *inrit-*, but *aspic-*, *annex-*), *intelleg-*, *cotidi-*, *contio-*, *condicio-*, *exspect-*,
  *exsecr-*, *epistul-*, *adulescen-*, *sollemn-*, *cærimoni-*, *vicesim-*, *sescent-*, *pulchr-*, *sepulcr-* and
  the like.
- 26 phrases: word division (*quandoquidem*, *nonne*, *necne*, *jam pridem*, *tam diu*, *in primis*, *septimo
  decimo*).
- 803 words: single forms of the same kinds (*petiit → petivit*, *imo → immo*, *tentatote → temptatote*).

Checked: every word row's new form was looked up (`python -m pipeline latin macron`). All but 84 are known to the
dictionaries; of those 84, all but the names below are ordinary words with *-que*/*-ne* or a ligature, which the
lookup does not split.

**Left out: 20 rows, all Bible names**: *Gomorra*, *Gadi*, *Benjamin-*, *Bethphage*, *Gennezareth-*, *Henoch*,
*Hierichunt-*, and *Joann- → Johann-* (eight rows). The last matters for Maffei: it would turn his *Ioannes* into
*Johannes*, where his own form is to be kept (Maffei decided 7).

**What applying them means for Maffei.** The rows apply to the reading text only, never the printed text. Several
change spellings Maffei uses often: *cæremoniæ → cærimoniæ*, *vigesimo → vicesimo*, *quotidie → cotidie*,
*solennis → sollemnis*, *charitas → caritas*, *intelligo → intellego*, *adscendo → ascendo*. Each change in a
section is still shown in that section's review item before the section is settled.

**Decision:** 2026-12-21, Nathan: "Approve the rows". All 989 set to `approved` the same day (`HUMAN.md` decided 9).

**Amended** 2026-12-29: the prefix rows on corrected counts, near ties to Gaffiot's headword (`docs/prefix-evidence.md`; `HUMAN.md` decided 26).
