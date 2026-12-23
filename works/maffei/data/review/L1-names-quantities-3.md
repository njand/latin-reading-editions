# Book 1: the remaining unmarked names, looked up under the names rule (proposal)

**Status (2026-12-22):** accepted 2026-12-22, item 6 (*Abdutōs*) excepted. Follows `L1-names-quantities.md` and `L1-names-quantities-2.md`.
17 names proposed for marking (36 copies in `text/L1.xml`), 13 looked up and left unmarked. Applied: 16 names, 35 copies.
**Apply lines:** 36, each checked by script to match exactly once in its section (and once in the whole file), to change
only macrons, and still to match once when all are applied one after another.

## The list, taken again from the present text

- The first file listed 28 names. *Alphōnsus* and *Hēnrīcus* are settled since, so **26 remain**: 13 proposed below, 13 left
  unmarked.
- Going through every capitalized word of the present `text/L1.xml` gave **13 more** that the first file missed: 4 proposed
  (*Canus*, *Corī*, *Monteregiī*, *Torum*) and 9 that need no mark (second table of "Left unmarked").
- Names already decided, including the seven Nathan left unmarked, are not repeated.

Method and sources as in the first file: the pipeline's `latin macron` ("the tool"), then Wiktionary and Wikipedia pages read on
2026-12-22. "By its spelling" means that no pronunciation was seen and the stress is inferred from Portuguese spelling.

## Summary

| Name | Present | Proposed | Step | Confidence |
|---|---|---|---|---|
| Bohemus | *Bohemō* | *Bohēmō* | source | high |
| Corī prōmunturium | *Corī* | *Cōrī* | source | medium |
| Martinius | *Martiniō* | *Mārtīniō* | source | high |
| Mons Regius (Regiomontanus) | *Monteregiī* | *Monterēgiī* | source | high |
| Transtaganus | *Transtaganō* | *Trānstagānō* | source and 2 | high |
| Abdutī | *Abdutōs* | *Abdūtōs* | 1 | medium |
| Abrahemus | *Abrahemō* | *Abrahēmō* | 1 | medium |
| Amocī | *Amocōs*, *Amocōrum* | *Amōcōs*, *Amōcōrum* | 1 and 3 | high |
| Cafres | *Cafrēs* | *Cāfrēs* | 1 | high |
| Torum | *Torum* | *Tōrum* | 1 | high |
| Caramansa | *Caramansā* | *Caramānsā* | 2 | medium |
| Comorinum | *Comorinī*, *Comorinō* | *Comorīnī*, *Comorīnō* | 2 | high |
| Bezeguicus | *Bezeguicō* | *Bezeguīcō* | 3 | medium |
| Canus (Diogo Cão) | *Canus*, *Canī*, *Canō*, *Canum* | *Cānus*, *Cānī*, *Cānō*, *Cānum* | 3 | medium |
| Guinea | *Guinea*, *Guineam* | *Guinēa*, *Guinēam* | 3 | medium |
| Malaca | *Malaca* | *Malāca* | 3 | high |
| Molucæ | *Molucās* | *Molūcās* | 3 | medium |

## Most in need of your judgment

1. ***Cānus*** (14 copies): reverses the forms line that left Diogo Cão unmarked. It follows from *Ceilānum* and *Tristānus*, but the
   marked form looks like the Roman name and like *cānus*, 'grey'.
2. ***Guinēa*:** follows from *Bornēum*, against Wiktionary's unmarked *Guinea*.
3. ***Malāca*:** 47 more copies in the read lines of books 3–5, *Malacēnsis* included, so the choice matters beyond book 1.
4. ***Abdūtī*:** rests on the identification with *avadhūta*, which is not confirmed.
5. ***Abrahēmus*:** *Abrāhēmus* would be the full Arabic pattern.
6. **Left unmarked, but close:** *Javās* (step 3 alone gives *Jāvās*), *Sonum* (*Sōnum*), *Samanō* (*Samānō*).

## Proposed

### 1. *Bohemus*

**Forms:** *Bohemō* L1.18.

**Evidence:** The tool does not know *Bohemus*, but Wiktionary marks *Bohēmia* and *bohēmicus*. Portuguese *Boémia* /boˈɛ.mjɐ/ is stressed on the same vowel (https://en.wiktionary.org/wiki/Boémia).

**Step:** source; confidence high. **Proposed:** *Bohēmō*.

**Apply:** in `works/maffei/text/L1.xml`:
- L1.18: `Mārtīnō Bohemō` → `Mārtīnō Bohēmō`

**Decision:** Accepted (Nathan, 2026-12-22: "Accept as recommended"). Applied.

### 2. Corī prōmunturium

**Forms:** *Corī* L1.46 ×2, L1.64.

**Evidence:** The ancient cape Κῶρυ. A page of the *Indian Antiquary* 13 (1884) on Ptolemy writes it *Kôry*, and derives it from Sanskrit *koti* (https://jainqq.org/explore/032505/379); Pleiades has *Kory Akron* (https://pleiades.stoa.org/places/49951). That *ô* stands for ω is the usual convention, but the Greek letters themselves were not seen on a page. Not Gaffiot's *Cōrus*, the wind. The forms line had "no source seen". Not on the earlier list.

**Step:** source; confidence medium. **Proposed:** *Cōrī*.

**Apply:** in `works/maffei/text/L1.xml`:
- L1.46: `Corī prōmunturium,` → `Cōrī prōmunturium,`
- L1.46: `Ā Corī` → `Ā Cōrī`
- L1.64: `rēctō ad Corī` → `rēctō ad Cōrī`

**Decision:** Accepted (Nathan, 2026-12-22: "Accept as recommended"). Applied.

### 3. *Martinius*

**Forms:** *Martiniō* L1.58.

**Evidence:** Formed on *Mārtīnus* (Gaffiot, Wiktionary), which the text has in L1.13 and L1.18. Portuguese *Martins*, from *Martim* (https://en.wiktionary.org/wiki/Martins).

**Step:** source; confidence high. **Proposed:** *Mārtīniō*.

**Apply:** in `works/maffei/text/L1.xml`:
- L1.58: `Fernandō Martiniō` → `Fernandō Mārtīniō`

**Decision:** Accepted (Nathan, 2026-12-22: "Accept as recommended"). Applied.

### 4. Mons Regius (Regiomontanus)

**Forms:** *Monteregiī* L1.18.

**Evidence:** Gaffiot *rēgĭus*; Wiktionary *rēgiomontānus*. The first half is as the text's *montem*. Not on the earlier list.

**Step:** source; confidence high. **Proposed:** *Monterēgiī*.

**Apply:** in `works/maffei/text/L1.xml`:
- L1.18: `Jōannis Monteregiī` → `Jōannis Monterēgiī`

**Decision:** Accepted (Nathan, 2026-12-22: "Accept as recommended"). Applied.

### 5. *Transtaganus*

**Forms:** *Transtaganō* L1.56.

**Evidence:** Gaffiot *trāns*, *Tăgus*; Latin *-ānus*. The text has *trānsitus*, *trānsmissō*. Portuguese *transtagano* is paroxytone (https://pt.wiktionary.org/wiki/transtagano).

**Step:** source and 2; confidence high. **Proposed:** *Trānstagānō*.

**Apply:** in `works/maffei/text/L1.xml`:
- L1.56: `oppidō Transtaganō` → `oppidō Trānstagānō`

**Decision:** Accepted (Nathan, 2026-12-22: "Accept as recommended"). Applied.

### 6. *Abdutī*

**Forms:** *Abdutōs* L1.66.

**Evidence:** Sanskrit *avadhūta*, an ascetic beyond the ordinary rules (https://en.wikipedia.org/wiki/Avadhuta); the text's *Abdutī* are the order into which the *Jōguēs* pass. The sense and the sounds fit, but no page read says that Maffei's word is this one (unverified).

**Step:** 1; confidence medium. **Proposed:** *Abdūtōs*.

**Apply:** in `works/maffei/text/L1.xml`:
- L1.66: `in Abdutōs` → `in Abdūtōs`

**Decision:** Not accepted: stays unmarked (Nathan, 2026-12-22: "Accept as recommended"); the link with *avadhūta* is unconfirmed.

### 7. *Abrahemus*

**Forms:** *Abrahemō* L1.59.

**Evidence:** The ruler of Quiloa, an Arabic *Ibrāhīm*, /ʔib.raː.hiːm/ (https://en.wiktionary.org/wiki/إبراهيم). The long *ī* gives *ē*. The Arabic also has *ā* in the second syllable, but the name's beginning is written as *Abraham*, where Gaffiot has *Abrăhām*, so *Abra-* stays unmarked as in the text's *Abrahāmum*. The strict rule would give *Abrāhēmō*.

**Step:** 1; confidence medium. **Proposed:** *Abrahēmō*.

**Apply:** in `works/maffei/text/L1.xml`:
- L1.59: `inhabitābant, Abrahemō` → `inhabitābant, Abrahēmō`

**Decision:** Accepted (Nathan, 2026-12-22: "Accept as recommended"). Applied.

### 8. *Amocī*

**Forms:** *Amocōs* L1.68; *Amocōrum* L1.68.

**Evidence:** Portuguese *amouco* /ɐˈmo(w).ku/, stressed there (https://en.wiktionary.org/wiki/amouco; https://pt.wiktionary.org/wiki/amouco paroxytone), from Malay *amuk*, itself from Old Javanese *amūk* (https://en.wiktionary.org/wiki/amuk).

**Step:** 1 and 3; confidence high. **Proposed:** *Amōcōs*, *Amōcōrum*.

**Apply:** in `works/maffei/text/L1.xml`:
- L1.68: `quōs Amocōs` → `quōs Amōcōs`
- L1.68: `prō Amocōrum` → `prō Amōcōrum`

**Decision:** Accepted (Nathan, 2026-12-22: "Accept as recommended"). Applied.

### 9. *Cafres*

**Forms:** *Cafrēs* L1.45.

**Evidence:** Arabic *kāfir*, /kaː.fir/ (https://en.wiktionary.org/wiki/كافر), given as the source of Portuguese *cafre* /ˈka.fɾɨ/, stressed there (https://en.wiktionary.org/wiki/cafre).

**Step:** 1; confidence high. **Proposed:** *Cāfrēs*.

**Apply:** in `works/maffei/text/L1.xml`:
- L1.45: `et Cafrēs` → `et Cāfrēs`

**Decision:** Accepted (Nathan, 2026-12-22: "Accept as recommended"). Applied.

### 10. *Torum*

**Forms:** *Torum* L1.48.

**Evidence:** El Tor: Arabic *aṭ-Ṭūr*, /etˈtˤuːɾ/ (https://en.wikipedia.org/wiki/El_Tor,_Egypt; https://en.wiktionary.org/wiki/طور). *ū* gives *ō*, as in *Zāmōrīnus*. The register took the word's marks "from the dictionary", but Gaffiot's *tŏrus* and *tōrus* are other words. Not on the earlier list.

**Step:** 1; confidence high. **Proposed:** *Tōrum*.

**Apply:** in `works/maffei/text/L1.xml`:
- L1.48: `hodiē Torum` → `hodiē Tōrum`

**Decision:** Accepted (Nathan, 2026-12-22: "Accept as recommended"). Applied.

### 11. *Caramansa*

**Forms:** *Caramansā* L1.18.

**Evidence:** Latin long vowel before *ns*, as accepted for *Cōnsalvus*, *Pānsus* and *Alphōnsus*. No African form was found.

**Step:** 2; confidence medium. **Proposed:** *Caramānsā*.

**Apply:** in `works/maffei/text/L1.xml`:
- L1.18: `et Caramansā` → `et Caramānsā`

**Decision:** Accepted (Nathan, 2026-12-22: "Accept as recommended"). Applied.

### 12. *Comorinum*

**Forms:** *Comorinī* L1.46; *Comorinō* L1.46.

**Evidence:** Latin *-īnus*; Portuguese *Comorim* (https://en.wiktionary.org/wiki/Comorim; https://pt.wikipedia.org/wiki/Cabo_Comorim), by its spelling stressed there, the case of *Cocīnum*. It comes from Tamil *Kaṉṉiyākumari*, /kɐnːijaːkumɐɾi/, with short *u, a, i* in the part concerned (https://en.wikipedia.org/wiki/Kanyakumari), so *Como-* is unmarked; the *-in-* is the Portuguese form's.

**Step:** 2; confidence high. **Proposed:** *Comorīnī*, *Comorīnō*.

**Apply:** in `works/maffei/text/L1.xml`:
- L1.46: `quod Comorinī` → `quod Comorīnī`
- L1.46: `ā Comorinō` → `ā Comorīnō`

**Decision:** Accepted (Nathan, 2026-12-22: "Accept as recommended"). Applied.

### 13. *Bezeguicus*

**Forms:** *Bezeguicō* L1.18.

**Evidence:** Portuguese *Bezeguiche* (https://en.wikipedia.org/wiki/Gorée), by its spelling stressed on *-gui-* (no pronunciation seen). The same strength of evidence as *Cuāma* and *Jalōphus*. The ruler is identified with the place by inference (`L1-notes.md` 12).

**Step:** 3; confidence medium. **Proposed:** *Bezeguīcō*.

**Apply:** in `works/maffei/text/L1.xml`:
- L1.18: `cum Bezeguicō` → `cum Bezeguīcō`

**Decision:** Accepted (Nathan, 2026-12-22: "Accept as recommended"). Applied.

### 14. Canus (Diogo Cão)

**Forms:** *Canus* L1.19, L1.20 ×2, L1.21 ×2; *Canī* L1.19, L1.20 ×2, L1.22, L1.44 ×2; *Canō* L1.20; *Canum* L1.21 ×2.

**Evidence:** Portuguese *Cão* /ˈkɐ̃w/ (https://en.wikipedia.org/wiki/Diogo_Cão): the ending of *Ceilão*, *Tristão*, *Covilhã*, which gave *Ceilānum*, *Tristānus*, *Covillānius*. The forms line left it unmarked as "not the Roman *Cānus*"; the marked form looks the same as that name and as *cānus*, 'grey'. Portuguese *cão* is both 'dog' and, from *cānus*, 'grey' (https://en.wiktionary.org/wiki/cão); which one the surname is was not found. Not on the earlier list.

**Step:** 3; confidence medium. **Proposed:** *Cānus*, *Cānī*, *Cānō*, *Cānum*.

**Apply:** in `works/maffei/text/L1.xml`:
- L1.19: `advēxerat Canus` → `advēxerat Cānus`
- L1.19: `Jācōbī Canī` → `Jācōbī Cānī`
- L1.20: `audītō Canus` → `audītō Cānus`
- L1.20: `nactus, Canus` → `nactus, Cānus`
- L1.20: `et Canī` → `et Cānī`
- L1.20: `conlaudātā Canī` → `conlaudātā Cānī`
- L1.20: `mandat Canō` → `mandat Cānō`
- L1.21: `pedetemptim Canus` → `pedetemptim Cānus`
- L1.21: `Canus et` → `Cānus et`
- L1.21: `significātiōne Canum` → `significātiōne Cānum`
- L1.21: `ad Canum` → `ad Cānum`
- L1.22: `subāctō, Canī` → `subāctō, Cānī`
- L1.44: `sēdāsset, Canī` → `sēdāsset, Cānī`
- L1.44: `ultrā Canī` → `ultrā Cānī`

**Decision:** Accepted (Nathan, 2026-12-22: "Accept as recommended"). Applied.

### 15. *Guinea*

**Forms:** *Guinea* L1.15, L1.45; *Guineam* L1.14.

**Evidence:** Portuguese *Guiné* /ɡiˈnɛ/ (https://en.wiktionary.org/wiki/Guiné); Spanish *Guinea* /ɡiˈnea/ (https://en.wiktionary.org/wiki/Guinea). The case of *Bornēum*. Wiktionary's Latin *Guinea* has no mark, which may be silence, as with *malabaricus*.

**Step:** 3; confidence medium. **Proposed:** *Guinēa*, *Guinēam*.

**Apply:** in `works/maffei/text/L1.xml`:
- L1.14: `hodiē Guineam` → `hodiē Guinēam`
- L1.15: `autem Guinea` → `autem Guinēa`
- L1.45: `regiō Guinea` → `regiō Guinēa`

**Decision:** Accepted (Nathan, 2026-12-22: "Accept as recommended"). Applied.

### 16. *Malaca*

**Forms:** *Malaca* L1.46.

**Evidence:** Portuguese *Malaca* /mɐˈla.kɐ/, from Malay *Melaka*, no length shown (https://en.wiktionary.org/wiki/Malaca). Gaffiot's and Wiktionary's *Mălăca* is Málaga in Spain, another place, as with *Prasiæ* (`names.md` 3).

**Step:** 3; confidence high. **Proposed:** *Malāca*.

**Apply:** in `works/maffei/text/L1.xml`:
- L1.46: `emporium Malaca` → `emporium Malāca`

**Decision:** Accepted (Nathan, 2026-12-22: "Accept as recommended"). Applied.

### 17. *Molucæ*

**Forms:** *Molucās* L1.46.

**Evidence:** Portuguese *Molucas* (https://pt.wikipedia.org/wiki/Ilhas_Molucas), by its spelling stressed on *-lu-* (no pronunciation seen). The origin of *Maluku* is disputed, and no form with length was found.

**Step:** 3; confidence medium. **Proposed:** *Molūcās*.

**Apply:** in `works/maffei/text/L1.xml`:
- L1.46: `et Molucās` → `et Molūcās`

**Decision:** Accepted (Nathan, 2026-12-22: "Accept as recommended"). Applied.

## 18. Left unmarked

No Apply lines.

**On the earlier list, looked up now:**

| Name | Form | Section | Confidence | Reason |
|---|---|---|---|---|
| Alvarus | *Alvarō* | L1.40 | high | Portuguese *Álvaro* is proparoxytone (https://pt.wiktionary.org/wiki/Álvaro): the penult is unstressed. |
| Baius | *Baiō* | L1.18 | medium | Nothing found on the man; *ai* is a diphthong. Gaffiot's *Bāius* is another name. |
| Samanus | *Samanō* | L1.18 | low | Nothing found on the man. *-ānus* would give *Samānō*, but whether *-an-* is the Latin suffix or part of an African name is unknown. The earlier file called this a plain step 2 case; that was too strong. |
| Isundī | *Isundōs* | L1.29 | high | Closed (*-nd-*). |
| Japonii | *Japoniōs* | L1.46 | medium | Wiktionary marks *Iapō̆nia*, long or short, so the source itself is undecided. Portuguese *Japão* /ʒɐˈpɐ̃w̃/ (https://en.wiktionary.org/wiki/Japão) stresses the vowel, but in *Japonius* it is the antepenult. |
| Java | *Javās* | L1.46 | medium | Wiktionary's *javānus* leaves the first *a* unmarked, and the Sanskrit usually compared, *yáva*, has it short (https://en.wiktionary.org/wiki/यव; the link is not certain). Step 3 alone would give *Jāva*: Portuguese /ˈʒa.vɐ/ (https://en.wiktionary.org/wiki/Java). |
| Lequiī | *Lequiōs* | L1.46 | medium | Portuguese *Léquias* (https://pt.wikipedia.org/wiki/Ilhas_Ryūkyū): the stressed *e* is the Latin antepenult. |
| Magadaxum | *Magadaxō* | L1.75 | medium | Arabic *Maqdīshū* (https://en.wikipedia.org/wiki/Mogadishu): a long *ī* where Maffei has *a*, so it does not decide his vowel. The syllable is closed by *x*. No Portuguese pronunciation found. |
| Mundequetī | *Mundequetī* | L1.28 | low | Nothing found under this name, in Portuguese or otherwise. |
| Nonnius | *Nonniō* | L1.55 | high | Closed (*-nn-*). Gaffiot's *Nōnĭus* has one *n*; Portuguese *Nunes* (https://en.wiktionary.org/wiki/Nunes). |
| Obiī | *Obiōs* | L1.45 | low | Not identified (`L1-notes.md`); not looked up further. |
| Pagelungī | *Pagelungōs* | L1.45 | medium | Closed (*-ng-*); not identified, not looked up further. |
| Sonum | *Sonum* | L1.24 | low | Portuguese *Sonho*, now Soyo (https://pt.wikipedia.org/wiki/Soyo). Step 3 would give *Sōnum* by the spelling alone, for a word of two syllables; no pronunciation of the place-name seen. Thin. |

**Not on the earlier list, checked and in order:**

| Name | Forms | Section | Reason |
|---|---|---|---|
| Alencastria | *Alencastriā* | L1.9 | closed |
| Beniēnsēs | *Beniēnsium* | L1.37 | Wiktionary *Beninum* has no mark; the suffix is marked |
| Blasius | *Blasiī* | L1.57, L1.75 | Gaffiot heads *Blasĭus* with no mark on the *a* |
| Conimbricēnsis | *Conimbricēnsem* | L1.55 | Gaffiot *Cŏnimbrica*, no long vowel; the suffix is marked |
| Curucēnsis | *Curucēnsis* | L1.52 | Portuguese *Coruche* /kuˈɾuʃɨ/ (https://en.wikipedia.org/wiki/Coruche) stresses the second *u*, which is not the penult here; the base name does not occur |
| Eduardus | *Eduardus, Eduardum, Eduardī* | L1.9, L1.14 | Wiktionary *Eduardus*, no mark; closed |
| Fullī | *Fullōrum* | L1.41 | closed; the ending is marked |
| Rapta, Raptum | *Raptæ, Raptī* | L1.49 | closed |
| Tambul | *Tambul* | L1.72 | a word for betel, not a name, kept as the Arabic one; Arabic *tunbūl* is long (https://en.wiktionary.org/wiki/تنبول), so *Tambūl* if you want it marked. Treated as *xeque* was |

**Decision:** Accepted (Nathan, 2026-12-22: "Accept as recommended").

## 19. Stem rows for the later books

For the proposed names that recur in the read lines of books 2–5. Each stem was run through `propose.apply_stems` on every word of
those lines (counts are of the read lines, before any correction).

| Stem | Catches in books 2–5 | Anything else caught |
|---|---|---|
| *abrahem* | *Abrahemi, Abrahemum, Abrahemus, Abrahemo* (6) | no |
| *cafr* | *Cafres, Cafribus, Cafrum* (6) | no |
| *guine* | *Guineæ* (1) | no |
| *malaca*, *malacæ* | *Malaca, Malacam*; *Malacæ* (26) | no |
| *malacens* | *Malacensis* and its cases (21) | no |
| *moluc* | *Moluca, Molucæ …, Molucensium*, and *Moluccensium* (9), which would become *Molūccēns-* once its ending is marked | no |
| *goæ* | *Goæ* (7) | no |

- **Not *malac***, which would also catch *malacia*, *malaciam*, 'calm at sea' (books 2 and 5). Two rows are needed for *Malaca*, because the
  code compares the first letters of the word one for one, and *æ* does not match *a*.
- **The same gap is in the approved row *goa*:** it does not catch *Goæ*, so those 7 copies would come out unmarked. The *goæ* row
  mends it, and does not depend on the items above.
- **No row for *Tōrum*, *Cōrī* or *Cānus*:** the stems would catch *torum* ('couch'), *corium*, *canibus*, *Cananor-* and others. Later copies
  of these need forms lines.
- The other proposed names were not found in the read lines of books 2–5.

**Apply:** append to `works/maffei/data/rules/macrons.tsv` (tab-separated), only the rows whose item is accepted:
```
abrahem	abrahēm	approved	names rule, accepted for book 1 (L1-names-quantities-3.md, Abrahemus; Nathan, 2026-12-22)
cafr	cāfr	approved	names rule, accepted for book 1 (L1-names-quantities-3.md, Cafres; Nathan, 2026-12-22)
guine	guinē	approved	names rule, accepted for book 1 (L1-names-quantities-3.md, Guinea; Nathan, 2026-12-22)
malaca	malāca	approved	names rule, accepted for book 1 (L1-names-quantities-3.md, Malaca; Nathan, 2026-12-22)
malacæ	malācæ	approved	names rule, accepted for book 1 (L1-names-quantities-3.md, Malaca; Nathan, 2026-12-22)
malacens	malācēns	approved	names rule, accepted for book 1 (L1-names-quantities-3.md, Malaca; Nathan, 2026-12-22)
moluc	molūc	approved	names rule, accepted for book 1 (L1-names-quantities-3.md, Molucæ; Nathan, 2026-12-22)
goæ	gōæ	approved	the row goa does not catch Goæ (L1-names-quantities-3.md; Nathan, 2026-12-22)
```

**Decision:** Accepted (Nathan, 2026-12-22: "Accept as recommended"). All eight rows applied.

## Not done or not found

- Searches for *Mundequetī*, for the rulers *Baius Samanus* and *Caramansa* in Barros, and for *Abdutī* under that name found nothing
  useful. The *Obiī* and *Pagelungī* were not searched for.
- `data/places.tsv` labels: *Comorinī prōm.* and *Torum* would need the accepted marks (*Malaca*, *Guinea* and *Molucæ* have no row).
  Not written.
