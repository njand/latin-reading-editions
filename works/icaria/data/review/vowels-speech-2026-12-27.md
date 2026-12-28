# Icaria: long vowels on the evidence, and the colon before speech

*Prepared 2026-12-27, after Nathan's answers of the same day. The evidence for the vowels is in `docs/vowel-evidence.md`; the speech rule is style-rules 2.2.*

## A. Vowels (7)

**Decision:** accepted, all (Nathan, 2026-12-27: "Apply all").

1. **Ic.49**
   **Apply:** `icaria:Ic.49` text: `triduō` → `trīduō`

2. **Ic.68**
   **Apply:** `icaria:Ic.68` text: `deesset` → `dēesset`

3. **Ic.105**
   **Apply:** `icaria:Ic.105` text: `triduī` → `trīduī`

4. **Ic.2** (the shared rule, as in Maffei and Rougemont)
   **Apply:** `icaria:Ic.2` text: `nūptiās` → `nuptiās`

5. **Ic.6** (the shared rule, as in Maffei and Rougemont)
   **Apply:** `icaria:Ic.6` text: `nūptiæ` → `nuptiæ`

6. **Ic.23** (the shared rule, as in Maffei and Rougemont)
   **Apply:** `icaria:Ic.23` text: `īnfestō` → `īnfēstō`

7. **Ic.119** (the shared rule, as in Maffei and Rougemont)
   **Apply:** `icaria:Ic.119` text: `īnstillātus` → `īnstīllātus`

## B. A colon before speech (1)

**Decision:** accepted, all (Nathan, 2026-12-27: "Apply all").

8. **Ic.5**
   **Apply:** `icaria:Ic.5` text: `Et “Hī,` → `Et: “Hī,`

**Left:** 106, *relinquere, “ut cidarī,” inquit*: the quoted words carry on the narrator's sentence, so no colon.

## C. What the metre asks for (11)

All 446 lines of verse were scanned by script (`pipeline/scansion.py`), and the 31 it refused by hand. Four words cannot stand as marked:
- ***Bunadius***, the Danube: both verses of 174 need *Būnadiī* (*Tunc, cum | Būnadi|ī flue|ret*; *Fulmine|ō vada | Būnadi|ī*). The prose follows, and *Būnadius* in the printed key (`data/velum.tsv`).
- ***Islēbidēs*** (78): the hexameter needs a short *e* (*Omne ma|lum ferus | Islebi|dēs bacu|lōque su|perbē*). 79 follows.
- ***Lothis*** (183): the hendecasyllable needs *Lōthis*; Gaffiot has *Lōtis*.
- ***nōrīs*** (92): the iambic trimeter needs *nōris*, which Gaffiot's verb allows.

These are five of the 31 lines. The other 26 scan: the script misread some (*queīs*, *cui*, *Zephyrō iaspidēs*, *mē coeuntia*), some are broken off, and the rest take a poet's ordinary licences: a short final *-o* (*agŏ, laudŏ, nēmŏ, grandŏ, virāgŏ*, Martial's *Catŏ*), *Typhōeī* and *sēipsam* run together, *mihī*.

**Decision:** accepted, all (Nathan, 2026-12-27: "Apply all").

9. **Ic.78**
   **Apply:** `icaria:Ic.78` text: `Islēbidēs` → `Islebidēs`

10. **Ic.79**
   **Apply:** `icaria:Ic.79` text: `Islēbidæ` → `Islebidæ`

11. **Ic.92**
   **Apply:** `icaria:Ic.92` text: `Modo nōrīs` → `Modo nōris`

12. **Ic.183**
   **Apply:** `icaria:Ic.183` text: `Lothis` → `Lōthis`

13. **Ic.1**
   **Apply:** `icaria:Ic.1` text: `Bunadiī` → `Būnadiī`

14. **Ic.61**
   **Apply:** `icaria:Ic.61` text: `Bunadium` → `Būnadium`

15. **Ic.143**
   **Apply:** `icaria:Ic.143` text: `Bunadiī` → `Būnadiī`

16. **Ic.169**
   **Apply:** `icaria:Ic.169` text: `in Bunadium` → `in Būnadium`

17. **Ic.169**
   **Apply:** `icaria:Ic.169` text: `sublābentem Bunadium` → `sublābentem Būnadium`

18. **Ic.174**
   **Apply:** `icaria:Ic.174` text: `cum Bunadiī` → `cum Būnadiī`

19. **Ic.174**
   **Apply:** `icaria:Ic.174` text: `vada Bunadiī` → `vada Būnadiī`

