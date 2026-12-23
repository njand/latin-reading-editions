# Book 1: names no source marked, rechecked under the names rule (proposal)

**Status (2026-12-22):** complete, for Nathan's decision. All 115 forms of `L1-propose.md`, "Words no source marks", checked;
47 names proposed for marking (153 copies in `text/L1.xml`, footnotes included), 40 names left unmarked, 6 ordinary
words kept apart. **Decided 2026-12-22:** Nathan, "Accept the name
recommendations": 40 names applied (137 copies); seven stay unmarked (*Naires*, *Somatra*, *Chaunaria*, *Ganaria*,
*Maddena*, *Terzanabale*, *Aquitimus*).
**Apply lines:** 153, each checked by script to match exactly once in its section (and once in the whole file), to change
only macrons, and still to match once when all are applied one after another.

The rule (root `HUMAN.md` decided 18): (1) the source language's own length, from a source read; (2) Latin tendencies;
(3) modern stress, a stressed penult taken as long; else unmarked. Before the three steps, `brief.md` puts Gaffiot, the
Greek's long letters, and another dictionary; "source" in the tables means one of those decided.

**How it was read**

- **Text.** All 115 forms still occur in `text/L1.xml`, spelled and counted as the list has them (checked by script). One,
  *Mahomēticæ*, was already marked (`names.md` 1). Other forms of the same names that the list omits are included.
- **Tools.** `python -m pipeline latin macron` on the names and on related words (2026-12-22). "Tool" below is its answer.
- **Pages.** Wiktionary and Wikipedia pages were read through their public API, by script, on 2026-12-22. Portuguese
  pronunciations are what Wiktionary's own templates produce for the entry. Portuguese Wiktionary gives the stress by name
  (oxytone, paroxytone, proparoxytone).
- **"By its spelling"** means no pronunciation was seen and the stress is inferred from Portuguese spelling (no accent mark:
  a word in *-a, -e, -o* is stressed on the penult, one in *-l, -r, -im* on the last syllable). This is weaker evidence.
- **How step 3 was applied.** Only where the stressed vowel is the Latin form's penult and its syllable is open. In a closed
  syllable (*Melinde*, *Fernandus*, *Congus*) the syllable is heavy anyway, so the stress shows nothing about the vowel, and
  `brief.md` does not mark vowels long only by position. Diphthongs (*Paiva*) take no macron.

## Summary

| Name | Present | Proposed | Step | Confidence |
|---|---|---|---|---|
| Emmanuel | *Emmanuel*, *Emmanuelem*, *Emmanuelī*, *Emmanuele*, *Emmanuelis* | *Emmanuēl*, *Emmanuēlem*, *Emmanuēlī*, *Emmanuēle*, *Emmanuēlis* | source | high |
| Stachir | *Stachirim* | *Stachīrim* | source | high |
| Elana | *Elanam* | *Elānam* | source | medium |
| Rhotericus | *Rhotericus*, *Rhotericō* | *Rhōterīcus*, *Rhōterīcō* | source | medium |
| Calecutum | *Calecutum*, *Calecutī*, *Calecutō*, *Calecutānam*, *Calecutānus*, *Calecutānī* | *Cālecūtum*, *Cālecūtī*, *Cālecūtō*, *Cālecūtānam*, *Cālecūtānus*, *Cālecūtānī* | 1 | medium |
| Cananor | *Cananorem* | *Cananōrem* | 1 | high |
| Catuales | *Catuales*, *Catualī* | *Catuāles*, *Catuālī* | 1 | medium |
| Gates (the Ghats) | *Gatem*, *Gatis* | *Gātem*, *Gātis* | 1 | medium |
| Jogues | *Joguēs*, *Joguibus* | *Jōguēs*, *Jōguibus* | 1 | medium |
| Malabar | *Malabaris* | *Malabāris* | 1 | high |
| Malabaricus | *Malabaricī*, *Malabaricum*, *Malabaricam* | *Malabāricī*, *Malabāricum*, *Malabāricam* | 1 | medium |
| Mosambicum | *Mosambicum*, *Mosambicō* | *Mosambīcum*, *Mosambīcō* | 1 | high |
| Naires | *Nairēs*, *Nairum*, *Nairem* | *Nāirēs*, *Nāirum*, *Nāirem* | 1 | low |
| Panane | *Pananem* | *Panānem* | 1 | high |
| Sofala | *Sofalam*, *Sofalæ* | *Sofālam*, *Sofālæ* | 1 | high |
| Somatra | *Somatram*, *Somatrā* | *Sōmatram*, *Sōmatrā* | 1 | low |
| Zamorinus | *Zamorinus*, *Zamorinum*, *Zamorinō* | *Zāmōrīnus*, *Zāmōrīnum*, *Zāmōrīnō* | 1 and 2 | medium |
| Zanaga | *Zanaga*, *Zanagæ*, *Zanagam* | *Zanāga*, *Zanāgæ*, *Zanāgam* | 1 | medium |
| Zanguebar | *Zanguebaris* | *Zanguebāris* | 1 | high |
| Zanzibar | *Zanzibarem* | *Zanzibārem* | 1 | high |
| Catharina | *Catharinæ* | *Catharīnæ* | 1 | high |
| Ophir | *Ophir* | *Ophīr* | 1 | medium |
| Abassini | *Abassinōrum*, *Abassinum*, *Abassinōs*, *Abassinō*, *Abassinīs* | *Abassīnōrum*, *Abassīnum*, *Abassīnōs*, *Abassīnō*, *Abassīnīs* | 2 | high |
| Arsinarium | *Arsinarium* | *Arsinārium* | 2 | medium |
| Bemoinus | *Bemoinus* | *Bemoīnus* | 2 | medium |
| Caucincina | *Caucincinæ* | *Caucincīnæ* | 2 | high |
| Chaunaria | *Chaunariæ* | *Chaunāriæ* | 2 | low |
| Ganaria | *Ganariam*, *Ganariā* | *Ganāriam*, *Ganāriā* | 2 | low |
| Cocinum | *Cocinum* | *Cocīnum* | 2 | medium |
| Consalvus | *Consalvus*, *Consalvō* | *Cōnsalvus*, *Cōnsalvō* | 2 | medium |
| Covillanius | *Covillanium*, *Covillanius*, *Covillaniī* | *Covillānium*, *Covillānius*, *Covillāniī* | 2 | high |
| Lauranus | *Lauranus* | *Laurānus* | 2 | high |
| Maddena | *Maddena* | *Maddēna* | 2 | low |
| Pansus | *Pansus*, *Pansum*, *Pansī* | *Pānsus*, *Pānsum*, *Pānsī* | 2 | medium |
| Terzanabale | *Terzanabale* | *Terzanabāle* | 2 | low |
| Tristanus | *Tristanus* | *Tristānus* | 2 | high |
| Ceilanum | *Ceilanum* | *Ceilānum* | 2 | high |
| Eleonora | *Eleonora*, *Eleonoræ*, *Eleonoram* | *Eleonōra*, *Eleonōræ*, *Eleonōram* | 3 | high |
| Anchediva | *Anchedivam* | *Anchedīvam* | 3 | medium |
| Aquitimus | *Aquitimus* | *Aquitīmus* | 3 | low |
| Borneum | *Borneum* | *Bornēum* | 3 | low |
| Cuama | *Cuama* | *Cuāma* | 3 | medium |
| Goa | *Goam* | *Gōam* | 3 | low |
| Jalophi | *Jalophōs*, *Jalophōrum*, *Jalophī*, *Jalophum* | *Jalōphōs*, *Jalōphōrum*, *Jalōphī*, *Jalōphum* | 3 | medium |
| Mombaza | *Mombazam* | *Mombāzam* | 3 | medium |
| Sosa | *Sosa* | *Sōsa* | 3 | medium |
| Zacuta | *Zacutā*, *Zacutæ*, *Zacutam* | *Zacūtā*, *Zacūtæ*, *Zacūtam* | 3 | medium |
| Adenum | unmarked | the same | 1: short | high |
| Caimales, Caimalibus | unmarked | the same | 1: short | high |
| Parabramma | unmarked | the same | 1: short | high |
| Ciampa | unmarked | the same | 1: short | high |
| Prasum, Prasō, Prasiæ | unmarked | the same | source: short | high |
| Septon (and Septam) | unmarked | the same | source | medium |
| Barptolemæus | unmarked | the same | source: short | high |
| Autololas | unmarked | the same | source: short | high |
| Hesperidas | unmarked | the same | source: short | high |
| Daratus | unmarked | the same | source: silent | medium |
| Agesymba | unmarked | the same | no answer | medium |
| Ambasse | unmarked | the same | no answer | medium |
| Bandam | unmarked | the same | no answer | medium |
| Barrius | unmarked | the same | no answer | high |
| Berrium | unmarked | the same | no answer | high |
| Cambojæ | unmarked | the same | no answer | high |
| Congus (all cases) | unmarked | the same | no answer | high |
| Fernandus (all cases) | unmarked | the same | no answer | high |
| Gamma (all cases) | unmarked | the same | no answer | high |
| Mandingæ | unmarked | the same | no answer | high |
| Melinde (all cases) | unmarked | the same | no answer | high |
| Sengi | unmarked | the same | no answer | medium |
| Genne | unmarked | the same | no answer | medium |
| Gambea | unmarked | the same | no answer | high |
| Quiloa (all cases) | unmarked | the same | no answer | high |
| Madagascar | unmarked | the same | no answer | high |
| Alanquerius | unmarked | the same | no answer | medium |
| Diazius, Diaziī | unmarked | the same | no answer | medium |
| Pegusia | unmarked | the same | no answer | medium |
| Suezium | unmarked | the same | no answer | medium |
| Paiva (all cases) | unmarked | the same | no answer | high |
| Zaires | unmarked | the same | no answer | high |
| Monzaides | unmarked | the same | no answer | low |
| Capocate | unmarked | the same | no answer | low |
| Guardafu | unmarked | the same | no answer | high |
| Tungubutu | unmarked | the same | no answer | medium |
| Nahu | unmarked | the same | no answer | medium |
| Sersadeneghil | unmarked | the same | no answer | medium |
| Pretejannes | unmarked | the same | no answer | medium |
| Tharsis | unmarked | the same | source: silent | medium |
| *Mahomēticæ* | already marked | the same | source | high |

## Most in need of your judgment

1. ***Cālecūtum* and *Zāmōrīnus*:** step 1 marks vowels far from the stress. The minimum would be *Calecūtum*, *Zamorīnus*. The
   same question will come back with every Malayalam name in the later books.
2. ***Gōa*, *Bornēum*, *Nāirēs*:** the rule gives a long vowel before another vowel. Latin usually shortens there, but borrowed
   words and names often keep the length (*Mūsēum*, *Mēdēa*, *Ænēās*), so that is no reason against *Gōa* and *Bornēum*:
   recommended as proposed. *Nāirēs* is the doubtful one: its *ai* may be a diphthong, which would take no macron.
3. ***Cōnsalvus*, *Pānsus*:** long before *ns* by Latin habit. If accepted, *Alphonsus* (settled, unmarked, not on the list)
   should follow; Wiktionary has *Alphōnsus*.
4. ***Rhōterīcus*:** if accepted, *Henricus* (settled, unmarked) has the same kind of evidence, Wiktionary's *Hēnrīcus*.
5. ***Cocīnum*:** the Malayalam *i* is short; the proposal follows the Portuguese *Cochim*.
6. ***Malabāricus*:** goes against Wiktionary's unmarked *malabaricus*, to keep one stem with *Malabāris*.
7. ***Sōmatra*, *Chaunāria*, *Ganāria*, *Maddēna*, *Terzanabāle*, *Aquitīmus*:** thin evidence; unmarked is a fair answer for each.
8. ***Ophīr* beside *Tharsis*:** follows the settled Castellio text, which marks the first and not the second.

## A. A dictionary or the Greek already marks the name

### 1. *Emmanuel*

**Forms:** *Emmanuel* L1.25, L1.26, L1.51 ×2, L1.53, L1.54, L1.56, L1.76; *Emmanuelem* L1.24, L1.63, L1.72; *Emmanuelī* L1.51, L1.71; *Emmanuele* L1.55; *Emmanuelis* L1.72, L1.74.

**Evidence:** Not really unmarked by the sources: Gaffiot heads *Emmănŭēl*, which the propose step missed. The Greek is Ἐμμανουήλ, with η (https://en.wiktionary.org/wiki/Ἐμμανουήλ; its *ᾱ* disagrees with Gaffiot's short *a*, and Gaffiot decides). The settled Castellio text has *Emmanuēl*, *Emmanuēlem* (its Isa.forms.tsv, Isa 7:14), and book 1 already has *Raphaēlis*, *Gabriēle*. The oblique forms are "no source knows" and keep the stem.

**Step:** source; confidence high. **Proposed:** *Emmanuēl*, *Emmanuēlem*, *Emmanuēlī*, *Emmanuēle*, *Emmanuēlis*.

**Apply:** in `works/maffei/text/L1.xml`:
- L1.24: `nōmine Emmanuelem` → `nōmine Emmanuēlem`
- L1.25: `animātus, Emmanuel` → `animātus, Emmanuēl`
- L1.26: `stīpātōrēs Emmanuel` → `stīpātōrēs Emmanuēl`
- L1.51: `attingēbat Emmanuel` → `attingēbat Emmanuēl`
- L1.51: `virtūtēs Emmanuel` → `virtūtēs Emmanuēl`
- L1.51: `præsertim Emmanuelī` → `præsertim Emmanuēlī`
- L1.53: `vestibulō Emmanuel` → `vestibulō Emmanuēl`
- L1.54: `videat Emmanuel` → `videat Emmanuēl`
- L1.55: `ab Emmanuele` → `ab Emmanuēle`
- L1.56: `tempore Emmanuel` → `tempore Emmanuēl`
- L1.63: `ad Emmanuelem` → `ad Emmanuēlem`
- L1.71: `et Emmanuelī` → `et Emmanuēlī`
- L1.72: `expōnit: Emmanuelem` → `expōnit: Emmanuēlem`
- L1.72: `breviter: Emmanuelis` → `breviter: Emmanuēlis`
- L1.74: `ad Emmanuelis` → `ad Emmanuēlis`
- L1.76: `Emmanuel advenientī` → `Emmanuēl advenientī`

**Decision:** Accepted (Nathan, 2026-12-22: "Accept the name recommendations"). Applied, 16 copies.

### 2. *Stachir*

**Forms:** *Stachirim* L1.38.

**Evidence:** Wiktionary heads the Latin *Stachīr*, from Στάχειρ, with ει (https://en.wiktionary.org/wiki/Stachir, and the tool). *Stachirim* itself is unknown to the tool; the accusative keeps the stem.

**Step:** source; confidence high. **Proposed:** *Stachīrim*.

**Apply:** in `works/maffei/text/L1.xml`:
- L1.38: `meminimus. Stachirim` → `meminimus. Stachīrim`

**Decision:** Accepted (Nathan, 2026-12-22: "Accept the name recommendations"). Applied, 1 copy.

### 3. *Elana*

**Forms:** *Elanam* L1.48.

**Evidence:** Gaffiot heads *Ælāna*; the tool finds nothing under *Elana*. Maffei's *Elanam* is that name with *E-*. He puts it at Torum (`places.tsv`, row elana), not at the ancient site, but the name is the same. Spelling untouched.

**Step:** source; confidence medium. **Proposed:** *Elānam*.

**Apply:** in `works/maffei/text/L1.xml`:
- L1.48: `urbem Elanam` → `urbem Elānam`

**Decision:** Accepted (Nathan, 2026-12-22: "Accept the name recommendations"). Applied, 1 copy.

### 4. *Rhotericus*

**Forms:** *Rhotericus* L1.23; *Rhotericō* L1.18.

**Evidence:** Tool: *Rhotericus*, *Rhodericus* unknown; Wiktionary marks *Rōderīcus*, the same name. The stress agrees on the *i*: Portuguese *Rodrigo* /ʁuˈdɾi.ɡu/ (https://en.wiktionary.org/wiki/Rodrigo). Against: the settled text leaves *Henricus* unmarked although Wiktionary marks *Hēnrīcus* (forms line, "native stem unmarked"), so this makes the two uneven. Two men bear the name (L1.18, L1.23), treated alike.

**Step:** source; confidence medium. **Proposed:** *Rhōterīcus*, *Rhōterīcō*.

**Apply:** in `works/maffei/text/L1.xml`:
- L1.18: `mathēmaticīs Rhotericō` → `mathēmaticīs Rhōterīcō`
- L1.23: `absūmptō, Rhotericus` → `absūmptō, Rhōterīcus`

**Decision:** Accepted (Nathan, 2026-12-22: "Accept the name recommendations"). Applied, 2 copies.

## B. Step 1, the source language

### 5. *Calecutum*

**Forms:** *Calecutum* L1.46, L1.49, L1.71 ×2; *Calecutī* L1.64; *Calecutō* L1.75; *Calecutānam* L1.65; *Calecutānus* L1.71; *Calecutānī* L1.72.

**Evidence:** Malayalam *kōḻikkōṭŭ*, /koːɻikkoːɖɨ/: long first and third vowels, short second (https://en.wiktionary.org/wiki/കോഴിക്കോട്; also https://en.wikipedia.org/wiki/Kozhikode). Arabic *qālīqūṭ*, long in all three, is given as the possible channel of Portuguese *Calecute* (https://en.wiktionary.org/wiki/Calecute). Both languages make the first and third long; they disagree on the second, and the source language has it short. Portuguese stresses the *u* (*Ca-le-cu-te*, paroxytone: https://pt.wiktionary.org/wiki/Calecute). The *ū* is safe on every step; the *ā* rests on step 1 alone. If Nathan wants only the *ū*: *Calecūt-*.

**Step:** 1; confidence medium. **Proposed:** *Cālecūtum*, *Cālecūtī*, *Cālecūtō*, *Cālecūtānam*, *Cālecūtānus*, *Cālecūtānī*.

**Apply:** in `works/maffei/text/L1.xml`:
- L1.46: `continet, Calecutum` → `continet, Cālecūtum`
- L1.49: `Calecutum,` → `Cālecūtum,`
- L1.64: `ad Calecutī` → `ad Cālecūtī`
- L1.65: `ad Calecutānam` → `ad Cālecūtānam`
- L1.71: `ad Calecutum` → `ad Cālecūtum`
- L1.71: `urbem Calecutum` → `urbem Cālecūtum`
- L1.71: `rē Calecutānus` → `rē Cālecūtānus`
- L1.72: `Rēgem, Calecutānī` → `Rēgem, Cālecūtānī`
- L1.75: `ā Calecutō` → `ā Cālecūtō`

**Decision:** Accepted (Nathan, 2026-12-22: "Accept the name recommendations"). Applied, 9 copies.

### 6. *Cananor*

**Forms:** *Cananorem* L1.46.

**Evidence:** Malayalam *Kaṇṇūr*, /kɐɳɳuːr/, long last vowel (https://en.wiktionary.org/wiki/കണ്ണൂർ, which gives Portuguese *Cananor* as its descendant; https://en.wikipedia.org/wiki/Kannur). The first vowel is short. The second *a* has no counterpart in the Malayalam and stays unmarked.

**Step:** 1; confidence high. **Proposed:** *Cananōrem*.

**Apply:** in `works/maffei/text/L1.xml`:
- L1.46: `, Cananorem` → `, Cananōrem`

**Decision:** Accepted (Nathan, 2026-12-22: "Accept the name recommendations"). Applied, 1 copy.

### 7. *Catuales*

**Forms:** *Catuales* L1.71; *Catualī* L1.73.

**Evidence:** Hindi *kotvāl* (https://en.wiktionary.org/wiki/कोतवाल); Persian *kutvâl*, Wiktionary's *â* being the long vowel (https://en.wiktionary.org/wiki/کوتوال). Portuguese *catual* is oxytone, the same vowel (https://pt.wiktionary.org/wiki/catual). That *catual* is this word is believed, not seen stated on a page read (unverified). The ending *-es* of L1.71 stays open, as `names.md` left it.

**Step:** 1; confidence medium. **Proposed:** *Catuāles*, *Catuālī*.

**Apply:** in `works/maffei/text/L1.xml`:
- L1.71: `fuit Catuales` → `fuit Catuāles`
- L1.73: `iīs Catualī` → `iīs Catuālī`

**Decision:** Accepted (Nathan, 2026-12-22: "Accept the name recommendations"). Applied, 2 copies.

### 8. Gates (the Ghats)

**Forms:** *Gatem* L1.64; *Gatis* L1.64.

**Evidence:** Hindi *ghāṭ*, given as the source of Portuguese *Gate* (https://en.wiktionary.org/wiki/घाट). Gaffiot's and Wiktionary's *Gātēs* are the Aquitanian tribe and are no evidence. The ending of *Gātis* (gen. sg. by its forms line) is untouched.

**Step:** 1; confidence medium. **Proposed:** *Gātem*, *Gātis*.

**Apply:** in `works/maffei/text/L1.xml`:
- L1.64: `cis Gatem` → `cis Gātem`
- L1.64: `trāns Gatis` → `trāns Gātis`

**Decision:** Accepted (Nathan, 2026-12-22: "Accept the name recommendations"). Applied, 2 copies.

### 9. *Jogues*

**Forms:** *Joguēs* L1.66; *Joguibus* L1.66.

**Evidence:** Malayalam *yōgi*, /joːɡi/ (https://en.wiktionary.org/wiki/യോഗി); Sanskrit *yogin* (https://en.wiktionary.org/wiki/योगिन्), whose transliteration does not mark the *o*, so it is no evidence. The second vowel is short.

**Step:** 1; confidence medium. **Proposed:** *Jōguēs*, *Jōguibus*.

**Apply:** in `works/maffei/text/L1.xml`:
- L1.66: `vocābulō Joguēs` → `vocābulō Jōguēs`
- L1.66: `suus Joguibus` → `suus Jōguibus`

**Decision:** Accepted (Nathan, 2026-12-22: "Accept the name recommendations"). Applied, 2 copies.

### 10. *Malabar*

**Forms:** *Malabaris* L1.64, L1.65.

**Evidence:** Arabic *malabār* and Malayalam *malabāṟ*, /mɐlɐbaːr/ (https://en.wiktionary.org/wiki/മലബാർ; https://en.wikipedia.org/wiki/Malabar_Coast). First two vowels short.

**Step:** 1; confidence high. **Proposed:** *Malabāris*.

**Apply:** in `works/maffei/text/L1.xml`:
- L1.64: `tōtam Malabaris` → `tōtam Malabāris`
- L1.65: `eā Malabaris` → `eā Malabāris`

**Decision:** Accepted (Nathan, 2026-12-22: "Accept the name recommendations"). Applied, 2 copies.

### 11. *Malabaricus*

**Forms:** *Malabaricī* L1.46, L1.65; *Malabaricum* L1.64, L1.72; *Malabaricam* L1.73.

**Evidence:** Not on the list; the adjective of item *Malabar*. Kept separate because Wiktionary has the word with no mark, *malabaricus* (https://en.wiktionary.org/wiki/malabaricus), which may be silence rather than a statement that the *a* is short. The proposal keeps one stem, as was done for *Mahomēticus* (`names.md` 1). Rejecting it leaves *Malabāris* beside *Malabaricum*.

**Step:** 1; confidence medium. **Proposed:** *Malabāricī*, *Malabāricum*, *Malabāricam*.

**Apply:** in `works/maffei/text/L1.xml`:
- L1.46: `Malabaricī rēgnī` → `Malabāricī rēgnī`
- L1.64: `ad Malabaricum` → `ad Malabāricum`
- L1.65: `ex Malabaricī` → `ex Malabāricī`
- L1.72: `tenēns Malabaricum` → `tenēns Malabāricum`
- L1.73: `compendiīs Malabaricam` → `compendiīs Malabāricam`

**Decision:** Accepted (Nathan, 2026-12-22: "Accept the name recommendations"). Applied, 5 copies.

### 12. *Mosambicum*

**Forms:** *Mosambicum* L1.45, L1.59, L1.61 ×3, L1.62, L1.75; *Mosambicō* L1.59, L1.61.

**Evidence:** Arabic *mōzambīq* or *mūzambīq*, /-biːq/ (https://en.wiktionary.org/wiki/موزمبيق); Portuguese *Moçambique* /mu.sɐ̃ˈbi.kɨ/, stressed there (https://en.wiktionary.org/wiki/Moçambique). The island's name is traced to its ruler Musa Mbiki (https://en.wikipedia.org/wiki/Island_of_Mozambique). The Arabic entry also has a long first vowel, but gives no etymology and may be a modern loan, so the *o* is left unmarked. The Latin adjective ending *-icus* is short, but this is not that ending.

**Step:** 1; confidence high. **Proposed:** *Mosambīcum*, *Mosambīcō*.

**Apply:** in `works/maffei/text/L1.xml`:
- L1.45: `hodiē Mosambicum` → `hodiē Mosambīcum`
- L1.59: `Mosambicum accēdunt.` → `Mosambīcum accēdunt.`
- L1.59: `Mosambicō explōrandī` → `Mosambīcō explōrandī`
- L1.61: `Mosambicum rēs` → `Mosambīcum rēs`
- L1.61: `Mosambicum ēditā` → `Mosambīcum ēditā`
- L1.61: `Mosambicum acceptō` → `Mosambīcum acceptō`
- L1.61: `Mosambicō profectī` → `Mosambīcō profectī`
- L1.62: `nūper ad Mosambicum` → `nūper ad Mosambīcum`
- L1.75: `tractātus, Mosambicum` → `tractātus, Mosambīcum`

**Decision:** Accepted (Nathan, 2026-12-22: "Accept the name recommendations"). Applied, 9 copies.

### 13. *Naires*

**Forms:** *Nairēs* L1.65, L1.68, L1.69; *Nairum* L1.68; *Nairem* L1.69.

**Evidence:** Malayalam *nāyaṟ*, /n̪aːjɐr/ (https://en.wiktionary.org/wiki/നായർ; https://en.wikipedia.org/wiki/Nair). Following the rule gives an odd result: with the macron the word reads *Nā-i-rēs*; without it *ai* can be a diphthong, as in *Paiva* and *Zaires*, which stay unmarked. Leaving it unmarked is a fair alternative.

**Step:** 1; confidence low. **Proposed:** *Nāirēs*, *Nāirum*, *Nāirem*.

**Apply:** in `works/maffei/text/L1.xml`:
- L1.65: `quī Nairēs` → `quī Nāirēs`
- L1.68: `Nairēs autem,` → `Nāirēs autem,`
- L1.68: `multitūdō Nairum` → `multitūdō Nāirum`
- L1.69: `summovent Nairēs` → `summovent Nāirēs`
- L1.69: `forte Nairem` → `forte Nāirem`

**Decision:** Not accepted: stays unmarked (Nathan, 2026-12-22: "Accept the name recommendations"; the evidence is thin, and *ai* may be a diphthong).

### 14. *Panane*

**Forms:** *Pananem* L1.71 ×2.

**Evidence:** Malayalam /ponːaːni/ (https://en.wikipedia.org/wiki/Ponnani). The first vowel is short.

**Step:** 1; confidence high. **Proposed:** *Panānem*.

**Apply:** in `works/maffei/text/L1.xml`:
- L1.71: `ad Pananem` → `ad Panānem`
- L1.71: `inde Pananem` → `inde Panānem`

**Decision:** Accepted (Nathan, 2026-12-22: "Accept the name recommendations"). Applied, 2 copies.

### 15. *Sofala*

**Forms:** *Sofalam* L1.49 ×2, L1.58; *Sofalæ* L1.59.

**Evidence:** Arabic *sufāla*, /su.faː.la/, the proper name (https://en.wiktionary.org/wiki/سفالة); Portuguese /suˈfalɐ/ agrees (https://en.wikipedia.org/wiki/Sofala; https://pt.wiktionary.org/wiki/Sofala paroxytone).

**Step:** 1; confidence high. **Proposed:** *Sofālam*, *Sofālæ*.

**Apply:** in `works/maffei/text/L1.xml`:
- L1.49: `Sofalam lītoribus` → `Sofālam lītoribus`
- L1.49: `ad Sofalam` → `ad Sofālam`
- L1.58: `Sofalam regiōnem` → `Sofālam regiōnem`
- L1.59: `dextrā Sofalæ` → `dextrā Sofālæ`

**Decision:** Accepted (Nathan, 2026-12-22: "Accept the name recommendations"). Applied, 4 copies.

### 16. *Somatra*

**Forms:** *Somatram* L1.46; *Somatrā* L1.46.

**Evidence:** Arabic *sūmaṭra*, given as the source of the Portuguese (https://en.wiktionary.org/wiki/Sumatra). The rule picks the long *ū*, but the same page traces the word to Sanskrit *samudra*, short there, so the Arabic length may only be a spelling of a foreign vowel. Portuguese stress, *Samatra* / *Sumatra*, falls on the closed *a* and says nothing about the *o*.

**Step:** 1; confidence low. **Proposed:** *Sōmatram*, *Sōmatrā*.

**Apply:** in `works/maffei/text/L1.xml`:
- L1.46: `īnsulam Somatram` → `īnsulam Sōmatram`
- L1.46: `Ā Somatrā` → `Ā Sōmatrā`

**Decision:** Not accepted: stays unmarked (Nathan, 2026-12-22: "Accept the name recommendations"; the evidence is thin).

### 17. *Zamorinus*

**Forms:** *Zamorinus* L1.71, L1.72 ×2, L1.74; *Zamorinum* L1.65, L1.74; *Zamorinō* L1.73.

**Evidence:** Malayalam *sāmūtiri*, *sāmūri*, /saːmuː(d̪i)ɾi/ (https://en.wiktionary.org/wiki/സാമൂതിരി; https://en.wikipedia.org/wiki/Zamorin): long first and second vowels. The page's Arabic *sāmuri* has the second short; the source language is followed. The *-īnus* is the Latin suffix, and Portuguese *samorim* is oxytone (https://pt.wiktionary.org/wiki/samorim). Three macrons on one name may look heavy; *-īnus* alone is the minimum.

**Step:** 1 and 2; confidence medium. **Proposed:** *Zāmōrīnus*, *Zāmōrīnum*, *Zāmōrīnō*.

**Apply:** in `works/maffei/text/L1.xml`:
- L1.65: `sermōne Zamorinum` → `sermōne Zāmōrīnum`
- L1.71: `Zamorinus ipse, quō` → `Zāmōrīnus ipse, quō`
- L1.72: `grātiā. Zamorinus` → `grātiā. Zāmōrīnus`
- L1.72: `ea Zamorinus` → `ea Zāmōrīnus`
- L1.73: `tamen Zamorinō` → `tamen Zāmōrīnō`
- L1.74: `sē Zamorinus` → `sē Zāmōrīnus`
- L1.74: `ad Zamorinum` → `ad Zāmōrīnum`

**Decision:** Accepted (Nathan, 2026-12-22: "Accept the name recommendations"). Applied, 7 copies.

### 18. *Zanaga*

**Forms:** *Zanaga* L1.38; *Zanagæ* L1.14, L1.40; *Zanagam* L1.40.

**Evidence:** Arabic *Znāga* (زناگة), beside *Ṣanhāja* (https://en.wikipedia.org/wiki/Sanhaja). The river's name is said to be probably from the *Azenegue*, the Zenaga people, though that page also reports a rival derivation (https://en.wikipedia.org/wiki/Senegal_River, whose Arabic is *Siniġāl*, also with *ā*). The first *a* unmarked.

**Step:** 1; confidence medium. **Proposed:** *Zanāga*, *Zanāgæ*, *Zanāgam*.

**Apply:** in `works/maffei/text/L1.xml`:
- L1.14: `fluviō Zanagæ` → `fluviō Zanāgæ`
- L1.38: `et Zanaga` → `et Zanāga`
- L1.40: `in Zanagæ` → `in Zanāgæ`
- L1.40: `ad Zanagam` → `ad Zanāgam`

**Decision:** Accepted (Nathan, 2026-12-22: "Accept the name recommendations"). Applied, 4 copies.

### 19. *Zanguebar*

**Forms:** *Zanguebaris* L1.57.

**Evidence:** Persian *zangibār*, the source of the Arabic *zanjibār* (https://en.wiktionary.org/wiki/زنجبار, https://en.wiktionary.org/wiki/زنگبار; https://en.wikipedia.org/wiki/Zanzibar). Genitive, the stem's *ā* kept.

**Step:** 1; confidence high. **Proposed:** *Zanguebāris*.

**Apply:** in `works/maffei/text/L1.xml`:
- L1.57: `ōram Zanguebaris` → `ōram Zanguebāris`

**Decision:** Accepted (Nathan, 2026-12-22: "Accept the name recommendations"). Applied, 1 copy.

### 20. *Zanzibar*

**Forms:** *Zanzibarem* L1.75.

**Evidence:** The same word: Arabic *zanjibār*, Persian *Zangebār* (https://en.wikipedia.org/wiki/Zanzibar); Portuguese /zɐ̃.ziˈbaɾ/ stressed there (https://en.wiktionary.org/wiki/Zanzibar).

**Step:** 1; confidence high. **Proposed:** *Zanzibārem*.

**Apply:** in `works/maffei/text/L1.xml`:
- L1.75: `lēgātō, Zanzibarem` → `lēgātō, Zanzibārem`

**Decision:** Accepted (Nathan, 2026-12-22: "Accept the name recommendations"). Applied, 1 copy.

### 21. *Catharina*

**Forms:** *Catharinæ* L1.14.

**Evidence:** Greek Αἰκατερῑ́νη, long *ι* (https://en.wiktionary.org/wiki/Αἰκατερίνη); Latin *-īna*; Portuguese /kɐ.tɐˈɾi.nɐ/ (https://en.wiktionary.org/wiki/Catarina) and Italian *Caterìna* (https://en.wiktionary.org/wiki/Caterina). All agree.

**Step:** 1; confidence high. **Proposed:** *Catharīnæ*.

**Apply:** in `works/maffei/text/L1.xml`:
- L1.14: `Dīvæ Catharinæ` → `Dīvæ Catharīnæ`

**Decision:** Accepted (Nathan, 2026-12-22: "Accept the name recommendations"). Applied, 1 copy.

### 22. *Ophir*

**Forms:** *Ophir* L1.46.

**Evidence:** Gaffiot heads *Ophir* with no mark. Hebrew *ʼŌfīr* (https://en.wikipedia.org/wiki/Ophir), long in both. The settled Castellio text has *Ophīr*, the *O-* left unmarked (its Job.forms.tsv, Job 22:24), and the proposal follows it. The strict rule would give *Ōphīr*. *Tharsis*, beside it in L1.46, stays unmarked in both works.

**Step:** 1; confidence medium. **Proposed:** *Ophīr*.

**Apply:** in `works/maffei/text/L1.xml`:
- L1.46: `terram Ophir` → `terram Ophīr`

**Decision:** Accepted (Nathan, 2026-12-22: "Accept the name recommendations"). Applied, 1 copy.

## C. Step 2, Latin tendencies

### 23. *Abassini*

**Forms:** *Abassinōrum* L1.41, L1.47, L1.50 ×3; *Abassinum* L1.48; *Abassinōs* L1.49, L1.59; *Abassinō* L1.49; *Abassinīs* L1.50, L1.59, L1.61.

**Evidence:** Latin *-īnus*. Portuguese *abexim* is oxytone, stressed on the same vowel (https://pt.wiktionary.org/wiki/abexim). Endings as settled (`names.md` 2). The notes' copies are included.

**Step:** 2; confidence high. **Proposed:** *Abassīnōrum*, *Abassīnum*, *Abassīnōs*, *Abassīnō*, *Abassīnīs*.

**Apply:** in `works/maffei/text/L1.xml`:
- L1.41: `Abassinōrum Rēgem,` → `Abassīnōrum Rēgem,`
- L1.47: `Abassinōrum,` → `Abassīnōrum,`
- L1.48: `alter Abassinum` → `alter Abassīnum`
- L1.49: `in Abassinōs` → `in Abassīnōs`
- L1.49: `cum Abassinō` → `cum Abassīnō`
- L1.50: `Abassinōrum rēx 1478–1494.` → `Abassīnōrum rēx 1478–1494.`
- L1.50: `Abassinōrum rēx 1563–1597.` → `Abassīnōrum rēx 1563–1597.`
- L1.50: `Abassinōrum rēx 1494–1507.` → `Abassīnōrum rēx 1494–1507.`
- L1.50: `Imperābat Abassinīs` → `Imperābat Abassīnīs`
- L1.59: `per Abassinōs` → `per Abassīnōs`
- L1.59: `rēbus Abassinīs` → `rēbus Abassīnīs`
- L1.61: `Chrīstiānīs Abassinīs` → `Chrīstiānīs Abassīnīs`

**Decision:** Accepted (Nathan, 2026-12-22: "Accept the name recommendations"). Applied, 12 copies.

### 24. *Arsinarium*

**Forms:** *Arsinarium* L1.14, L1.38.

**Evidence:** Latin *-ārium*. An ancient name (Maffei says it is the older name of Caput Viride). The Greek form was looked for and not found, so the rest is unmarked.

**Step:** 2; confidence medium. **Proposed:** *Arsinārium*.

**Apply:** in `works/maffei/text/L1.xml`:
- L1.14: `ad Arsinarium` → `ad Arsinārium`
- L1.38: `in Arsinarium` → `in Arsinārium`

**Decision:** Accepted (Nathan, 2026-12-22: "Accept the name recommendations"). Applied, 2 copies.

### 25. *Bemoinus*

**Forms:** *Bemoinus* L1.38.

**Evidence:** Latin *-īnus* on Portuguese *Bemoim* (https://en.wikipedia.org/wiki/Jelen_(bumi)), which ends in *-im* and so by Portuguese spelling is stressed there (no pronunciation seen). The Wolof title is *bumi*, no length shown.

**Step:** 2; confidence medium. **Proposed:** *Bemoīnus*.

**Apply:** in `works/maffei/text/L1.xml`:
- L1.38: `nōmine Bemoinus` → `nōmine Bemoīnus`

**Decision:** Accepted (Nathan, 2026-12-22: "Accept the name recommendations"). Applied, 1 copy.

### 26. *Caucincina*

**Forms:** *Caucincinæ* L1.46.

**Evidence:** Latin *-īna*; Portuguese *Cochinchina* /ku.ʃĩˈʃi.nɐ/, stressed there (https://en.wiktionary.org/wiki/Cochinchina). The page derives it from *Cochim* + *China*, so the first *-cin-* is that of *Cocīnum*, but here it is closed by *c* and stays unmarked.

**Step:** 2; confidence high. **Proposed:** *Caucincīnæ*.

**Apply:** in `works/maffei/text/L1.xml`:
- L1.46: `Ciampæ, Caucincinæ` → `Ciampæ, Caucincīnæ`

**Decision:** Accepted (Nathan, 2026-12-22: "Accept the name recommendations"). Applied, 1 copy.

### 27. *Chaunaria*

**Forms:** *Chaunariæ* L1.8.

**Evidence:** Latin *-ārius, -āria*; compare Gaffiot's *Cănārĭa* for the islands off the same coast. The name is Ptolemy's, so *-aria* is the end of a Greek name, not a Latin suffix; its Greek form was looked for and not found.

**Step:** 2; confidence low. **Proposed:** *Chaunāriæ*.

**Apply:** in `works/maffei/text/L1.xml`:
- L1.8: `extrēmæ Chaunariæ` → `extrēmæ Chaunāriæ`

**Decision:** Not accepted: stays unmarked (Nathan, 2026-12-22: "Accept the name recommendations"; the evidence is thin).

### 28. *Ganaria*

**Forms:** *Ganariam* L1.11, L1.12; *Ganariā* L1.12, L1.13.

**Evidence:** As *Chaunaria*, and still closer to Gaffiot's *Cănārĭa*. Decide the two alike. The spelling *Ganaria* is Maffei's and stays (`names.md`).

**Step:** 2; confidence low. **Proposed:** *Ganāriam*, *Ganāriā*.

**Apply:** in `works/maffei/text/L1.xml`:
- L1.11: `ad Ganariam` → `ad Ganāriam`
- L1.12: `recessūque, Ganariam` → `recessūque, Ganāriam`
- L1.12: `Ganariā trecentīs` → `Ganāriā trecentīs`
- L1.13: `Ganariā ad` → `Ganāriā ad`

**Decision:** Not accepted: stays unmarked (Nathan, 2026-12-22: "Accept the name recommendations"; the evidence is thin).

### 29. *Cocinum*

**Forms:** *Cocinum* L1.46, L1.49.

**Evidence:** Latin *-īnus*; Portuguese *Cochim* is oxytone, stressed there (https://pt.wiktionary.org/wiki/Cochim). The Malayalam disagrees: *kocci*, /kot͡ʃt͡ʃi/, both vowels short (https://en.wiktionary.org/wiki/കൊച്ചി). Strictly, step 1 would leave the *i* short; but the Malayalam has no *-n-*, and the syllable *-in-* is the Portuguese form's, so the name is taken from the Portuguese, as *Ceilānum* was.

**Step:** 2; confidence medium. **Proposed:** *Cocīnum*.

**Apply:** in `works/maffei/text/L1.xml`:
- L1.46: `itemque Cocinum` → `itemque Cocīnum`
- L1.49: `, Cocinum` → `, Cocīnum`

**Decision:** Accepted (Nathan, 2026-12-22: "Accept the name recommendations"). Applied, 2 copies.

### 30. *Consalvus*

**Forms:** *Consalvus* L1.12, L1.23; *Consalvō* L1.55.

**Evidence:** Latin lengthens a vowel before *ns* (the text has *cōnsilium*, *cōnsalūtāverint*). Portuguese *Gonçalo* /ɡõˈsa.lu/ (https://en.wiktionary.org/wiki/Gonçalo) says nothing about it. Decide together with *Pansus*; the settled *Alphonsus* (not on the list) is unmarked though Wiktionary has *Alphōnsus*, and would then be the odd one out.

**Step:** 2; confidence medium. **Proposed:** *Cōnsalvus*, *Cōnsalvō*.

**Apply:** in `works/maffei/text/L1.xml`:
- L1.12: `Jōannēs Consalvus` → `Jōannēs Cōnsalvus`
- L1.23: `vir, Consalvus` → `vir, Cōnsalvus`
- L1.55: `ā Consalvō` → `ā Cōnsalvō`

**Decision:** Accepted (Nathan, 2026-12-22: "Accept the name recommendations"). Applied, 3 copies.

### 31. *Covillanius*

**Forms:** *Covillanium* L1.48, L1.50 ×2; *Covillanius* L1.49 ×2, L1.50; *Covillaniī* L1.51, L1.55.

**Evidence:** Latin *-ānus, -ānius*; Portuguese *Covilhã* /ku.viˈʎɐ̃/, older *Covilhãa*, stressed there (https://en.wiktionary.org/wiki/Covilhã). The case is that of *Ceilānum*.

**Step:** 2; confidence high. **Proposed:** *Covillānium*, *Covillānius*, *Covillāniī*.

**Apply:** in `works/maffei/text/L1.xml`:
- L1.48: `Petrum Covillanium` → `Petrum Covillānium`
- L1.49: `At Covillanius` → `At Covillānius`
- L1.49: `nūntiō, Covillanius` → `nūntiō, Covillānius`
- L1.50: `sē Covillanium` → `sē Covillānium`
- L1.50: `litterīs Covillanium` → `litterīs Covillānium`
- L1.50: `Ita Covillanius` → `Ita Covillānius`
- L1.51: `et Covillaniī` → `et Covillāniī`
- L1.55: `rēgēs, Covillaniī` → `rēgēs, Covillāniī`

**Decision:** Accepted (Nathan, 2026-12-22: "Accept the name recommendations"). Applied, 8 copies.

### 32. *Lauranus*

**Forms:** *Lauranus* L1.52.

**Evidence:** Latin *-ānus*, as *Rōmānus*. The place is perhaps Lavre (`L1-notes.md`, with a question mark); the suffix does not depend on it.

**Step:** 2; confidence high. **Proposed:** *Laurānus*.

**Apply:** in `works/maffei/text/L1.xml`:
- L1.52: `et Lauranus` → `et Laurānus`

**Decision:** Accepted (Nathan, 2026-12-22: "Accept the name recommendations"). Applied, 1 copy.

### 33. *Maddena*

**Forms:** *Maddena* L1.48.

**Evidence:** Latin *-ēnus*, *-ēna* in names of peoples (the text's *Saracēnī*; Wiktionary *Damascēnus*). Gaffiot has a *Madēna*; the tool shows the headword only, so whether it is the same place was not seen. The Greek form was not looked for.

**Step:** 2; confidence low. **Proposed:** *Maddēna*.

**Apply:** in `works/maffei/text/L1.xml`:
- L1.48: `mūnītissimum, Maddena` → `mūnītissimum, Maddēna`

**Decision:** Not accepted: stays unmarked (Nathan, 2026-12-22: "Accept the name recommendations"; the evidence is thin).

### 34. *Pansus*

**Forms:** *Pansus* L1.28, L1.32, L1.34, L1.36; *Pansum* L1.32, L1.34, L1.35; *Pansī* L1.34, L1.36 ×2.

**Evidence:** Latin long vowel before *ns*, as Gaffiot's *Pānsa*. The Kongo name is *Mpanzu a Kitima* (https://en.wikipedia.org/wiki/Afonso_I_of_Kongo), no length shown; Portuguese *Panso Aquitimo* (https://medievalslavery.org/?p=4388). Decide with *Consalvus*.

**Step:** 2; confidence medium. **Proposed:** *Pānsus*, *Pānsum*, *Pānsī*.

**Apply:** in `works/maffei/text/L1.xml`:
- L1.28: `alter, Pansus` → `alter, Pānsus`
- L1.32: `fīlius Pansus` → `fīlius Pānsus`
- L1.32: `aliquot Pansum` → `aliquot Pānsum`
- L1.34: `Intereā Pansus` → `Intereā Pānsus`
- L1.34: `est. Pansum` → `est. Pānsum`
- L1.34: `neu Pansī` → `neu Pānsī`
- L1.35: `ad Pansum` → `ad Pānsum`
- L1.36: `sē Pansus` → `sē Pānsus`
- L1.36: `quī Pansī` → `quī Pānsī`
- L1.36: `vīsō Pansī` → `vīsō Pānsī`

**Decision:** Accepted (Nathan, 2026-12-22: "Accept the name recommendations"). Applied, 10 copies.

### 35. *Terzanabale*

**Forms:** *Terzanabale* L1.10.

**Evidence:** Latin *-ālis, -āle*. The Portuguese village is *Terçanabal* (https://en.wikipedia.org/wiki/Sagres_Point), by its spelling stressed on the last syllable (no pronunciation seen). One article found by a search has *Terça Naval*; if the second half is *naval*, it would be *nāvāle* (Gaffiot), but no source for that etymology was found, so *-nab-* is unmarked.

**Step:** 2; confidence low. **Proposed:** *Terzanabāle*.

**Apply:** in `works/maffei/text/L1.xml`:
- L1.10: `condendō Terzanabale` → `condendō Terzanabāle`

**Decision:** Not accepted: stays unmarked (Nathan, 2026-12-22: "Accept the name recommendations"; the evidence is thin).

### 36. *Tristanus*

**Forms:** *Tristanus* L1.12.

**Evidence:** Latin *-ānus*; Italian *Tristàno* (https://en.wiktionary.org/wiki/Tristano); Portuguese *Tristão* /tɾiʃˈtɐ̃w̃/ (https://en.wiktionary.org/wiki/Tristão). The *i* is closed and unmarked; *trīstis* is a different word.

**Step:** 2; confidence high. **Proposed:** *Tristānus*.

**Apply:** in `works/maffei/text/L1.xml`:
- L1.12: `et Tristanus` → `et Tristānus`

**Decision:** Accepted (Nathan, 2026-12-22: "Accept the name recommendations"). Applied, 1 copy.

### 37. *Ceilanum*

**Forms:** *Ceilanum* L1.46.

**Evidence:** Settled by Nathan as the first case (root `HUMAN.md` decided 18); the master still has it unmarked. Seen again: Portuguese *Ceilão* /sɐjˈlɐ̃w̃/, from Persian *saylān* through French (https://en.wiktionary.org/wiki/Ceilão), so step 1 gives the same *ā*.

**Step:** 2; confidence high. **Proposed:** *Ceilānum*.

**Apply:** in `works/maffei/text/L1.xml`:
- L1.46: `īnsula Ceilanum` → `īnsula Ceilānum`

**Decision:** Accepted (Nathan, 2026-12-22: "Accept the name recommendations"). Applied, 1 copy.

## D. Step 3, modern stress

### 38. *Eleonora*

**Forms:** *Eleonora* L1.22; *Eleonoræ* L1.28; *Eleonoram* L1.51.

**Evidence:** Italian *Eleonòra*, stressed there (https://en.wiktionary.org/wiki/Eleonora); Portuguese *Leonor* /ljuˈnoɾ/ (https://en.wiktionary.org/wiki/Leonor). The queens of L1.22 and L1.51 and the Congo queen of L1.28 alike.

**Step:** 3; confidence high. **Proposed:** *Eleonōra*, *Eleonōræ*, *Eleonōram*.

**Apply:** in `works/maffei/text/L1.xml`:
- L1.22: `et Eleonora` → `et Eleonōra`
- L1.28: `hæc Eleonoræ` → `hæc Eleonōræ`
- L1.51: `ipsīus Eleonoram` → `ipsīus Eleonōram`

**Decision:** Accepted (Nathan, 2026-12-22: "Accept the name recommendations"). Applied, 3 copies.

### 39. *Anchediva*

**Forms:** *Anchedivam* L1.75.

**Evidence:** Portuguese *Angediva* (https://en.wikipedia.org/wiki/Anjediva_Island), by its spelling stressed on *-di-* (no pronunciation seen). The *-diva* is commonly explained as "island", which would be Sanskrit *dvīpa*, also long, but no source read says so with the length marked: unverified.

**Step:** 3; confidence medium. **Proposed:** *Anchedīvam*.

**Apply:** in `works/maffei/text/L1.xml`:
- L1.75: `Gamma Anchedivam` → `Gamma Anchedīvam`

**Decision:** Accepted (Nathan, 2026-12-22: "Accept the name recommendations"). Applied, 1 copy.

### 40. *Aquitimus*

**Forms:** *Aquitimus* L1.28, L1.32.

**Evidence:** Portuguese *Aquitimo* (https://medievalslavery.org/?p=4388), by its spelling stressed on *-ti-*; Kongo *a Kitima* (https://en.wikipedia.org/wiki/Afonso_I_of_Kongo), no length shown. No pronunciation seen.

**Step:** 3; confidence low. **Proposed:** *Aquitīmus*.

**Apply:** in `works/maffei/text/L1.xml`:
- L1.28: `Aquitimus nōmine,` → `Aquitīmus nōmine,`
- L1.32: `Aquitimus adjuvāret,` → `Aquitīmus adjuvāret,`

**Decision:** Not accepted: stays unmarked (Nathan, 2026-12-22: "Accept the name recommendations"; the evidence is thin).

### 41. *Borneum*

**Forms:** *Borneum* L1.46.

**Evidence:** Portuguese *Bornéu* /buɾˈnɛw/ (https://en.wiktionary.org/wiki/Bornéu, https://pt.wiktionary.org/wiki/Bornéu) stresses the *e*, so the rule gives *ē*. Odd: a Latin vowel before a vowel is normally short, though *-ēum* occurs in words from Greek; and English *Borneo* is stressed on the first syllable (https://en.wiktionary.org/wiki/Borneo).

**Step:** 3; confidence low. **Proposed:** *Bornēum*.

**Apply:** in `works/maffei/text/L1.xml`:
- L1.46: `minōrem, Borneum` → `minōrem, Bornēum`

**Decision:** Accepted (Nathan, 2026-12-22: "Accept the name recommendations"). Applied, 1 copy.

### 42. *Cuama*

**Forms:** *Cuama* L1.28.

**Evidence:** Portuguese *Cuama*, the Zambezi (https://en.wikipedia.org/wiki/Zambezi), by its spelling stressed on the first *a* (no pronunciation seen). No African form with length was found.

**Step:** 3; confidence medium. **Proposed:** *Cuāma*.

**Apply:** in `works/maffei/text/L1.xml`:
- L1.28: `internum, Cuama` → `internum, Cuāma`

**Decision:** Accepted (Nathan, 2026-12-22: "Accept the name recommendations"). Applied, 1 copy.

### 43. *Goa*

**Forms:** *Goam* L1.46, L1.49.

**Evidence:** Portuguese /ˈɡo.ɐ/ (https://en.wiktionary.org/wiki/Goa); Konkani /ɡɔ̃j/ (https://en.wikipedia.org/wiki/Goa), no length. The letter of the rule gives *Gōa*. Odd: the *o* stands before a vowel, where Latin normally has a short one, and in a word of two syllables the accent falls there whatever its length. Leaving it unmarked is a fair alternative.

**Step:** 3; confidence low. **Proposed:** *Gōam*.

**Apply:** in `works/maffei/text/L1.xml`:
- L1.46: `Goam aliāsque` → `Gōam aliāsque`
- L1.49: `emporia, Goam` → `emporia, Gōam`

**Decision:** Accepted (Nathan, 2026-12-22: "Accept the name recommendations"). Applied, 2 copies.

### 44. *Jalophi*

**Forms:** *Jalophōs* L1.38; *Jalophōrum* L1.38; *Jalophī* L1.39, L1.40; *Jalophum* L1.40.

**Evidence:** Portuguese *jalofo* (https://pt.wikipedia.org/wiki/Império_Uolofe), by its spelling stressed on *-lo-*; the dictionaries tried gave no pronunciation. Wolof length not found. The note's copy (L1.38) is included.

**Step:** 3; confidence medium. **Proposed:** *Jalōphōs*, *Jalōphōrum*, *Jalōphī*, *Jalōphum*.

**Apply:** in `works/maffei/text/L1.xml`:
- L1.38: `vulgus Jalophōs` → `vulgus Jalōphōs`
- L1.38: `Jalophōrum prīnceps,` → `Jalōphōrum prīnceps,`
- L1.39: `quibus Jalophī` → `quibus Jalōphī`
- L1.40: `enim Jalophī` → `enim Jalōphī`
- L1.40: `Rēgem Jalophum` → `Rēgem Jalōphum`

**Decision:** Accepted (Nathan, 2026-12-22: "Accept the name recommendations"). Applied, 5 copies.

### 45. *Mombaza*

**Forms:** *Mombazam* L1.62, L1.63.

**Evidence:** Portuguese *Mombaça*, paroxytone (https://pt.wiktionary.org/wiki/Mombaça). The Arabic name appeared only as *Manbasa*, without length marks, so step 1 is silent. (Latin *z* between vowels counts double, so the verse quantity of the syllable is long either way.)

**Step:** 3; confidence medium. **Proposed:** *Mombāzam*.

**Apply:** in `works/maffei/text/L1.xml`:
- L1.62: `sint, Mombazam` → `sint, Mombāzam`
- L1.63: `postrīdiē Mombazam` → `postrīdiē Mombāzam`

**Decision:** Accepted (Nathan, 2026-12-22: "Accept the name recommendations"). Applied, 2 copies.

### 46. *Sosa*

**Forms:** *Sosa* L1.23, L1.26, L1.29, L1.30.

**Evidence:** Portuguese *Sousa* /ˈso(w).zɐ/ (https://en.wiktionary.org/wiki/Sousa), Spanish *Sosa* (https://en.wiktionary.org/wiki/Sosa). In a word of two syllables the accent does not depend on the vowel's length, so this is the letter of the rule; the older Portuguese *ou* also favours a long vowel.

**Step:** 3; confidence medium. **Proposed:** *Sōsa*.

**Apply:** in `works/maffei/text/L1.xml`:
- L1.23: `Sosa.` → `Sōsa.`
- L1.26: `præsidiō, Sosa` → `præsidiō, Sōsa`
- L1.29: `Abeuntī Sosa` → `Abeuntī Sōsa`
- L1.30: `revertit Sosa` → `revertit Sōsa`

**Decision:** Accepted (Nathan, 2026-12-22: "Accept the name recommendations"). Applied, 4 copies.

### 47. *Zacuta*

**Forms:** *Zacutā* L1.22; *Zacutæ* L1.22; *Zacutam* L1.22.

**Evidence:** Portuguese *Caçuta* (also *Kasuka*; https://medievalslavery.org/?p=4388), by its spelling stressed on *-çu-*. The page gives no pronunciation, and no Kongo form with length was found.

**Step:** 3; confidence medium. **Proposed:** *Zacūtā*, *Zacūtæ*, *Zacūtam*.

**Apply:** in `works/maffei/text/L1.xml`:
- L1.22: `præfectō Zacutā` → `præfectō Zacūtā`
- L1.22: `Et Zacutæ` → `Et Zacūtæ`
- L1.22: `uxor Zacutam` → `uxor Zacūtam`

**Decision:** Accepted (Nathan, 2026-12-22: "Accept the name recommendations"). Applied, 3 copies.

## E. Left unmarked

No Apply lines. "Short" means a source shows the vowels short, so the unmarked form is right; "no answer" means none of the
three steps gives one.

### 48. Adenum

L1.48. Arabic *ʿAdan*, /ʕa.dan/, both vowels short (https://en.wikipedia.org/wiki/Aden). **Left unmarked** (1: short; confidence high).

**Decision:**

### 49. Caimales, Caimalibus

L1.65, L1.72. Malayalam *kaimaḷ*, /kɐi̯mɐɭ/, short *a* (https://en.wiktionary.org/wiki/കൈമൾ). A stress on the last syllable of a Portuguese *caimal* would point the other way; step 1 comes first. **Left unmarked** (1: short; confidence high).

**Decision:**

### 50. Parabramma

L1.67. Sanskrit *parabrahma*, in a transliteration that marks length, with none (https://en.wikipedia.org/wiki/Para_Brahman). **Left unmarked** (1: short; confidence high).

**Decision:**

### 51. Ciampa

L1.46. Sanskrit *Campā*: the first vowel short; the last is the Latin ending here (https://en.wikipedia.org/wiki/Champa). **Left unmarked** (1: short; confidence high).

**Decision:**

### 52. Prasum, Prasō, Prasiæ

L1.45 ×2, L1.7, L1.45, L1.59. Gaffiot *prăsŏn*, Greek πρᾰ́σον (https://en.wiktionary.org/wiki/πράσον), the word behind the name (`names.md` 3). **Left unmarked** (source: short; confidence high).

**Decision:**

### 53. Septon (and Septam)

L1.9. The Greek form Maffei cites. The Greek spelling was looked for on two pages (Ceuta, English and Greek Wikipedia) and not found there; that it is Σέπτον, with short vowels, is unverified. Latin *septem* has no long vowel (tool). **Left unmarked** (source; confidence medium).

**Decision:**

### 54. Barptolemæus

L1.44. Gaffiot *Barthŏlŏmæus*, *Ptŏlĕmæus*: every vowel but the diphthong short. **Left unmarked** (source: short; confidence high).

**Decision:**

### 55. Autololas

L1.45. Gaffiot *Autŏlŏles*; Greek accusative *-as* short, as the text's *Æthiopas*. **Left unmarked** (source: short; confidence high).

**Decision:**

### 56. Hesperidas

L1.75. Gaffiot *Hespĕrĭdes*; Greek accusative *-as* short. **Left unmarked** (source: short; confidence high).

**Decision:**

### 57. Daratus

L1.38. Gaffiot heads *Darat* and Wiktionary *Daradus* (Δάραδος), neither with a mark (https://en.wiktionary.org/wiki/Daradus). **Left unmarked** (source: silent; confidence medium).

**Decision:**

### 58. Agesymba

L1.45. Greek Ἀγίσυμβα (https://en.wikipedia.org/wiki/Agisymba): short ι; υ and α not marked on the page. Penult closed. **Left unmarked** (no answer; confidence medium).

**Decision:**

### 59. Ambasse

L1.26, L1.34. Kongo *Mbânza*, no length mark explained (https://en.wikipedia.org/wiki/M'banza-Kongo); stressed vowel closed (*-ss-*). **Left unmarked** (no answer; confidence medium).

**Decision:**

### 60. Bandam

L1.46. No length shown (https://en.wikipedia.org/wiki/Banda_Islands); closed. **Left unmarked** (no answer; confidence medium).

**Decision:**

### 61. Barrius

L1.46. Portuguese *Barros*; closed (*-rr-*). **Left unmarked** (no answer; confidence high).

**Decision:**

### 62. Berrium

L1.55. Closed (*-rr-*). Wiktionary has no entry for *Bérrio*. **Left unmarked** (no answer; confidence high).

**Decision:**

### 63. Cambojæ

L1.46. Portuguese *Camboja*, stressed *o* (https://en.wiktionary.org/wiki/Camboja), but it stands before consonantal *j*, which closes the syllable; the text leaves such vowels unmarked (*majōrem*, *ejus*, *cujus*). Khmer length not looked for. **Left unmarked** (no answer; confidence high).

**Decision:**

### 64. Congus (all cases)

L1.20–37. Kongo *Kôngo*, the circumflex not explained as length (https://en.wikipedia.org/wiki/Congo_River); Portuguese /ˈkõ.ɡu/ (https://en.wiktionary.org/wiki/Congo); closed. **Left unmarked** (no answer; confidence high).

**Decision:**

### 65. Fernandus (all cases)

L1.42–58. Stressed *a* closed: /fɨɾˈnɐ̃.du/ (https://en.wiktionary.org/wiki/Fernando). Wiktionary's Latin *Ferdinandus* has no mark. **Left unmarked** (no answer; confidence high).

**Decision:**

### 66. Gamma (all cases)

L1.55–76. Closed (*-mm-*); as printed. **Left unmarked** (no answer; confidence high).

**Decision:**

### 67. Mandingæ

L1.41. Closed: /mɐ̃ˈdĩ.ɡɐ/ (https://en.wiktionary.org/wiki/mandinga). **Left unmarked** (no answer; confidence high).

**Decision:**

### 68. Melinde (all cases)

L1.49–75. Portuguese *Me-lin-de*, stressed vowel closed (https://pt.wiktionary.org/wiki/Melinde). The Arabic form was looked for and not found. **Left unmarked** (no answer; confidence high).

**Decision:**

### 69. Sengi

L1.49. Arabic *zanj*, /zand͡ʒ/, short and closed (https://en.wikipedia.org/wiki/Zanj), if this is the same name. **Left unmarked** (no answer; confidence medium).

**Decision:**

### 70. Genne

L1.14. Bambara *Jɛ̀nɛ́*, Songhay *Jenne*: no length shown (https://en.wikipedia.org/wiki/Djenné); closed. **Left unmarked** (no answer; confidence medium).

**Decision:**

### 71. Gambea

L1.38. Portuguese *Gâmbia* /ˈɡɐ̃.bjɐ/ (https://en.wiktionary.org/wiki/Gâmbia): stressed on the closed first syllable, not the penult. **Left unmarked** (no answer; confidence high).

**Decision:**

### 72. Quiloa (all cases)

L1.49–62. Portuguese *Quí-lo-a*, proparoxytone (https://pt.wiktionary.org/wiki/Quíloa): the penult is unstressed, which agrees with a short *o*. Arabic length not found. **Left unmarked** (no answer; confidence high).

**Decision:**

### 73. Madagascar

L1.45. Portuguese *Madagáscar* /mɐ.dɐˈɡaʃ.kaɾ/ (https://en.wiktionary.org/wiki/Madagáscar): stressed on the closed syllable, the last *a* unstressed. Wiktionary's Latin *Madagascaria* has no mark. **Left unmarked** (no answer; confidence high).

**Decision:**

### 74. Alanquerius

L1.55. *Alenquer* /ɐ.lẽˈkɛɾ/ (https://en.wiktionary.org/wiki/Alenquer): the stressed *e* is the Latin antepenult, not the penult, so step 3 does not reach it. **Left unmarked** (no answer; confidence medium).

**Decision:**

### 75. Diazius, Diaziī

L1.44 ×2, L1.57. The *a* is the antepenult; the *i* before it stands before a vowel. The Portuguese entry for *Dias* gave no pronunciation. **Left unmarked** (no answer; confidence medium).

**Decision:**

### 76. Pegusia

L1.46. Burmese /bəɡó/ (https://en.wikipedia.org/wiki/Bago,_Myanmar), no length. The *u* is the Latin antepenult. **Left unmarked** (no answer; confidence medium).

**Decision:**

### 77. Suezium

L1.47. Arabic *as-Suways*, /as.su.wajs/ (https://en.wiktionary.org/wiki/السويس): a short *u*, then a diphthong, not a long vowel. The *e* is the Latin antepenult. **Left unmarked** (no answer; confidence medium).

**Decision:**

### 78. Paiva (all cases)

L1.48–49. /ˈpaj.vɐ/ (https://en.wiktionary.org/wiki/Paiva): the stressed vowel is a diphthong, which takes no macron. **Left unmarked** (no answer; confidence high).

**Decision:**

### 79. Zaires

L1.19, L1.28. /ˈzaj.ɾɨ/ (https://en.wiktionary.org/wiki/Zaire): the same. The ending *-es* is not fixed by anything read and stays. **Left unmarked** (no answer; confidence high).

**Decision:**

### 80. Monzaides

L1.74. The same diphthong. No page for the man was found, and the Arabic behind the name was not established. **Left unmarked** (no answer; confidence low).

**Decision:**

### 81. Capocate

L1.71. If this is Kappad (https://en.wikipedia.org/wiki/Kappad; the identification is not stated by any source here), its two Malayalam forms disagree: /kaːpːaːɖə̆/, long, and *Kappakadavu* /kɐpːɐ(l)kːɐɖɐʋə̆/, short. The second is nearer to *Ca-po-ca-te*. A stressed penult in the Portuguese form was not confirmed. **Left unmarked** (no answer; confidence low).

**Decision:**

### 82. Guardafu

L1.45. Indeclinable. No length found; not the penult. **Left unmarked** (no answer; confidence high).

**Decision:**

### 83. Tungubutu

L1.41. Songhay *Tunbutu*, no length shown (https://en.wikipedia.org/wiki/Timbuktu). Stress of the Portuguese form not found. **Left unmarked** (no answer; confidence medium).

**Decision:**

### 84. Nahu

L1.50. Geʽez *Na'od* (https://en.wikipedia.org/wiki/Na%27od), no length shown. **Left unmarked** (no answer; confidence medium).

**Decision:**

### 85. Sersadeneghil

L1.50. Geʽez *śärṣä dəngəl* (https://en.wikipedia.org/wiki/Sarsa_Dengel), no long vowel marked. **Left unmarked** (no answer; confidence medium).

**Decision:**

### 86. Pretejannes

L1.41. Portuguese *Preste João* (https://en.wiktionary.org/wiki/Preste_João); stressed *a* closed. The ending could be marked *-ēs* on the pattern of the text's *Jōannēs*, but endings are not reopened here. **Left unmarked** (no answer; confidence medium).

**Decision:**

### 87. Tharsis

L1.46. Gaffiot heads *Tharsis* with no mark, and the settled Castellio text keeps it so. The Greek is Θαρσεῖς, with ει (https://en.wikipedia.org/wiki/Tarshish), which `brief.md` would read as *Tharsīs*; see *Ophir*. **Left unmarked** (source: silent; confidence medium).

**Decision:**

## F. Ordinary words, outside the names rule

`brief.md`, "Words no dictionary marks": the stem unmarked unless a dictionary or a classical analogue marks it. No change is
proposed to any of the six.

| Word | What the dictionaries say | Recommendation |
|---|---|---|
| *percuperet* (L1.9) | Gaffiot *percŭpĭō*: all short; the form is regular | right as it stands |
| *cacodæmonis* (L1.25) | Gaffiot *dæmōn, ŏnis*, so *-onis* is short; Greek κᾰκοδαίμων, first *a* short (https://en.wiktionary.org/wiki/κακοδαίμων) | right as it stands |
| *præfulgidum* (L1.27) | Gaffiot *præfulgĭdus* | right as it stands |
| *antipodas* (L1.55) | Gaffiot *antĭpŏdes*; Greek accusative *-as* short | right as it stands (*antipodēs* L1.64 has the Latin nominative ending) |
| *intermicantia* (L1.60) | Gaffiot *intermĭcō*; *a* before *nt* short | right as it stands |
| *xequem*, *xeque* (L1.59) | No Latin source. Arabic *šayḵ*, /ʃajx/, a diphthong; /ʃeːx/ in Egyptian and Hijazi (https://en.wiktionary.org/wiki/شيخ). Portuguese *xeque* /ˈʃɛ.kɨ/, stressed there (https://en.wiktionary.org/wiki/xeque) | a title, lower case in the text, so left unmarked by `brief.md`; if you want it under the names rule, step 3 gives *xēquem*, *xēque* |

The numeral *vii* (L1.56) is not a word to mark.

**Decision:**

## Not done, and noticed on the way

- **Other unmarked names in book 1, not on the list.** Their endings were decided by forms lines, so the list omits them, but
  the rule covers them too: *Abdutōs, Abrahemō, Alphonsus, Alvarō, Amocōs, Baiō, Bezeguicō, Bohemō, Cafrēs, Caramansā,
  Comorinī, Guinea, Henricus, Isundōs, Japoniōs, Javās, Lequiōs, Magadaxō, Malaca, Martiniō, Molucās, Mundequetī, Nonniō,
  Obiōs, Pagelungōs, Samanō, Sonum, Transtaganō*. *Comorīnī*, *Samānō* and *Transtagānō* look like plain step 2 cases. Not looked up.
- **Endings not reopened:** *Catuales*, *Zaires* and *Pretejannes* (nominative *-es*); *Sengi* (*Raptī hodiē Sengi flūminis*
  reads like a genitive, *Sengī*).
- **Elsewhere:** if items are accepted, the labels in `data/places.tsv`, the register in `names.md` and the later books' name
  drafts need the same marks. For names that recur, rows in `data/rules/macrons.tsv` would do it.
- **Not readable or not found:** the Ptolemy page tried for the Greek of *Chaunaria*, *Ganaria* and *Arsinarium*
  (penelope.uchicago.edu, book 4.6) did not load, and the part of topostext.org/work/209 read stops before book 4; Wiktionary has no
  Arabic entry under the spellings of Mombasa and Malindi tried, and none for Portuguese *jalofo* or *tercena*.
