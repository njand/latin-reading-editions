# Book 1: *Alphōnsus*, *Hēnrīcus*, and the accepted names in later books (proposal)

**Status (2026-12-22):** accepted and applied (Nathan, 2026-12-22: "Accept all three"). Follows `L1-names-quantities.md` (accepted 2026-12-22): *Cōnsalvus*,
*Pānsus* and *Rhōterīcus* are now marked, so these two names are the odd ones out. Apply lines checked by script: each
matches once in `text/L1.xml` and changes only macrons.

## 1. *Alphōnsus* (22 copies)

**Evidence:** `python -m pipeline latin macron Alphonsus` (2026-12-22): Wiktionary heads *Alphōnsus* (canonical, nominative); no other source
answers. Same vowel before *ns* as *Cōnsalvus* and *Pānsus*.

**Apply:** in `works/maffei/text/L1.xml`:
- L1.14: `imitātus, Alphonsus` → `imitātus, Alphōnsus`
- L1.16: `Alphonsus ēmoritur` → `Alphōnsus ēmoritur`
- L1.19: `mētās Alphonsī` → `mētās Alphōnsī`
- L1.29: `est, Alphonsumque` → `est, Alphōnsumque`
- L1.30: `præsertim Alphonsō` → `præsertim Alphōnsō`
- L1.32: `præbēbat Alphonsus` → `præbēbat Alphōnsus`
- L1.32: `fovēre, Alphonsum` → `fovēre, Alphōnsum`
- L1.32: `Alphonsum omnī` → `Alphōnsum omnī`
- L1.33: `quæ Alphonsō` → `quæ Alphōnsō`
- L1.33: `dēbēbat, Alphonsus` → `dēbēbat, Alphōnsus`
- L1.33: `jubet Alphonsum` → `jubet Alphōnsum`
- L1.34: `Alphonsus quam` → `Alphōnsus quam`
- L1.35: `cōnsēnsū Alphonsum` → `cōnsēnsū Alphōnsum`
- L1.35: `spatiī Alphonsō` → `spatiī Alphōnsō`
- L1.35: `rē, Alphonsus` → `rē, Alphōnsus`
- L1.36: `nītente Alphonsō` → `nītente Alphōnsō`
- L1.36: `circā Alphonsum` → `circā Alphōnsum`
- L1.36: `resipīscentem Alphonsus` → `resipīscentem Alphōnsus`
- L1.36: `superātīs, Alphonsus` → `superātīs, Alphōnsus`
- L1.48: `Alphonsum Paivam` → `Alphōnsum Paivam`
- L1.51: `quem Alphonsō` → `quem Alphōnsō`
- L1.53: `deinde Alphonsum` → `deinde Alphōnsum`

**Decision:** Accepted (Nathan, 2026-12-22: "Accept all three"). Applied.

## 2. *Hēnrīcus* (8 copies)

**Evidence:** `python -m pipeline latin macron Henricus` (2026-12-22): Wiktionary heads *Hēnrīcus* (canonical, nominative); no other source
answers. Same ending as *Rhōterīcus*.

**Apply:** in `works/maffei/text/L1.xml`:
- L1.9: `nātum Henricum` → `nātum Hēnrīcum`
- L1.10: `sententia Henricī` → `sententia Hēnrīcī`
- L1.12: `idcircō Henricus` → `idcircō Hēnrīcus`
- L1.13: `autem Henricus` → `autem Hēnrīcus`
- L1.13: `exāctīs, Henricus` → `exāctīs, Hēnrīcus`
- L1.53: `virum Henricum` → `virum Hēnrīcum`
- L1.54: `neque Henricum` → `neque Hēnrīcum`
- L1.56: `ōlim Henricus` → `ōlim Hēnrīcus`

**Decision:** Accepted (Nathan, 2026-12-22: "Accept all three"). Applied.

## 3. The accepted names in books 2 and later

**The problem.** The draft of a later book marks a name only from the dictionaries, so *Zamorinus* (53 copies in the lines of
books 2–5 read so far) or *Cocinum* would come out unmarked again. A stem row (as for *Lūsītān-*) sets the stem in every word that begins with it.

**What was checked.** The stems were searched in the read lines of books 2–5: every word they match is the name or its
adjective. Only stems found there are listed, not the ones seen in book 1 alone. The rows for *alphons* and *henric* depend on items 1 and 2. Later books
may bring a word that one of them catches by accident (*goa* and *sosa* are the shortest); each book's names check would show it.

**Apply:** append to `works/maffei/data/rules/macrons.tsv` (tab-separated; none of these stems is there now):

```
emmanuel	emmanuēl	approved	names rule, accepted for book 1 (L1-names-quantities.md; Nathan, 2026-12-22)
rhoteric	rhōterīc	approved	names rule, accepted for book 1 (L1-names-quantities.md; Nathan, 2026-12-22)
calecut	cālecūt	approved	names rule, accepted for book 1 (L1-names-quantities.md; Nathan, 2026-12-22)
cananor	cananōr	approved	names rule, accepted for book 1 (L1-names-quantities.md; Nathan, 2026-12-22)
iogu	jōgu	approved	names rule, accepted for book 1 (L1-names-quantities.md; Nathan, 2026-12-22)
malabar	malabār	approved	names rule, accepted for book 1 (L1-names-quantities.md; Nathan, 2026-12-22)
mosambic	mosambīc	approved	names rule, accepted for book 1 (L1-names-quantities.md; Nathan, 2026-12-22)
panan	panān	approved	names rule, accepted for book 1 (L1-names-quantities.md; Nathan, 2026-12-22)
sofal	sofāl	approved	names rule, accepted for book 1 (L1-names-quantities.md; Nathan, 2026-12-22)
zamorin	zāmōrīn	approved	names rule, accepted for book 1 (L1-names-quantities.md; Nathan, 2026-12-22)
zanzibar	zanzibār	approved	names rule, accepted for book 1 (L1-names-quantities.md; Nathan, 2026-12-22)
catharin	catharīn	approved	names rule, accepted for book 1 (L1-names-quantities.md; Nathan, 2026-12-22)
abassin	abassīn	approved	names rule, accepted for book 1 (L1-names-quantities.md; Nathan, 2026-12-22)
cocin	cocīn	approved	names rule, accepted for book 1 (L1-names-quantities.md; Nathan, 2026-12-22)
consalu	cōnsalv	approved	names rule, accepted for book 1 (L1-names-quantities.md; Nathan, 2026-12-22)
tristan	tristān	approved	names rule, accepted for book 1 (L1-names-quantities.md; Nathan, 2026-12-22)
ceilan	ceilān	approved	names rule, accepted for book 1 (L1-names-quantities.md; Nathan, 2026-12-22)
anchediu	anchedīv	approved	names rule, accepted for book 1 (L1-names-quantities.md; Nathan, 2026-12-22)
goa	gōa	approved	names rule, accepted for book 1 (L1-names-quantities.md; Nathan, 2026-12-22)
mombaz	mombāz	approved	names rule, accepted for book 1 (L1-names-quantities.md; Nathan, 2026-12-22)
sosa	sōsa	approved	names rule, accepted for book 1 (L1-names-quantities.md; Nathan, 2026-12-22)
alphons	alphōns	approved	names rule, accepted for book 1 (L1-names-quantities.md; Nathan, 2026-12-22)
henric	hēnrīc	approved	names rule, accepted for book 1 (L1-names-quantities.md; Nathan, 2026-12-22)
```

**Decision:** Accepted (Nathan, 2026-12-22: "Accept all three"). Applied.
