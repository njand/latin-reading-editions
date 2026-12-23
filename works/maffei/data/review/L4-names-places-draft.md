# Maffei book 4: people and places (draft for phase 2)

**Status (2026-12-22, resumed after the stop):** sections 1–4 drafted. Identifications rest on the pages listed under
"Sources read"; anything not on one of them is marked **unverified**. Not done: Kerr/Castanheda for book 4's minor
Portuguese names, a page on Utimuti Raja, Taracolum, Nabandes, Gogala/Rumepolis and the Sumatran places; Portuguese
pronunciations (step 3 of the names rule is applied **by spelling** only, the weaker evidence `L1-names-quantities.md`
already names). **Nothing here is applied.**

Book 4 runs p. 69.7 – p. 88.46 (`data/witnesses/read/L4/n0079.tsv` … `n0098.tsv`). Places in the text are cited as
**printed page . the read file's own `line` column** (as `L2-names-places-draft.md` does). `L3-names-places-draft.md`
counts text lines instead, so its numbers run a few lower than the `line` column (its *Campsone* 49.20 is `line`
49.27).

**How it was made.** Every line of book 4 read once for names. Each name compared with `names.md` (book 1),
`places.tsv`, the L2 and L3 drafts, and (by script, capitalized words) the read lines of books 1, 2, 3 and 5.
Quantities: `python -m pipeline latin macron` on every name and every Latin word of the notes (2026-12-22): G
Gaffiot, W Wiktionary, M Macronizer; "none" = "no source knows this form". Names no source marks go through the
names rule (root `HUMAN.md` decided 18; `brief.md` Names): (1) the source language's length, from a source read;
(2) Latin tendencies; (3) modern stress, a stressed penult taken long, only where the Latin penult is an open
syllable; else unmarked. Book 1 names are not re-decided here: their evidence is in `L1-names-quantities.md`
(proposed, **not accepted**: its forms are not treated as decided).

**Sources read (2026-12-22, through the public Wikipedia/Wiktionary APIs, plain text):**
- W1 https://en.wikipedia.org/wiki/Battle_of_Chaul
- W2 https://en.wikipedia.org/wiki/Battle_of_Diu (coordinates 20.72, 70.99)
- W3 https://en.wikipedia.org/wiki/Malik_Ayyaz
- W4 https://en.wikipedia.org/wiki/Malik_Ayaz (the Ghaznavid Ayaz: used only for the name's Persian spelling)
- W5 https://en.wikipedia.org/wiki/Mahmud_Begada
- W6 https://en.wikipedia.org/wiki/Ahmad_Nizam_Shah
- W7 https://en.wikipedia.org/wiki/Yusuf_Adil_Shah
- W8 https://en.wikipedia.org/wiki/Ismail_Adil_Shah
- W9 https://en.wikipedia.org/wiki/Timoji
- W10 https://en.wikipedia.org/wiki/Paolo_Giovio
- W11 https://en.wikipedia.org/wiki/Diogo_Lopes_de_Sequeira
- W12 https://en.wikipedia.org/wiki/Mahmud_Shah_of_Malacca
- W13 https://en.wikipedia.org/wiki/Capture_of_Malacca_(1511)
- W14 https://en.wikipedia.org/wiki/Krishnadevaraya
- W15 https://en.wikipedia.org/wiki/Bendahara (opened; nothing used)
- P1 https://pt.wikipedia.org/wiki/Andr%C3%A9_do_Amaral
- P2 https://pt.wikipedia.org/wiki/Fernando_Coutinho_(marechal)
- P3 https://pt.wikipedia.org/wiki/Conquista_portuguesa_de_Goa
- K1–K5 Wiktionary: https://en.wiktionary.org/wiki/محمود (*maḥmūd*), /حسين (*ḥusayn*), /كمال (*kamāl*), /نظام
  (*niẓām*), /عادل (*ʿādil*). *خان* opened but its transliteration did not come through the API: khān's ā
  **unverified**. Persian ایاز (Ayaz) and إياز: no Wiktionary entry.
- Coordinates: the Wikipedia API (`prop=coordinates`) for the titles named in the rows.

Pages tried and not found (so nothing from them): en "Amir Husain al-Kurdi", "André do Amaral", "Fernando Coutinho",
"Battle of Calicut (1510)", "Capture of Goa"; pt "António de Noronha (1485-1510)"; any page for Utimuti Raja.

**Counts.** People: **25 new** in book 4 (1c; titles, words and the unnamed kings set apart), plus Nuno Vaz Pereira
(new or L3's, item 1b); **12** met first in books 2–3; **10** from book 1. Peoples and groups: **13 new**, about 12 known. Places: **36 new rows** drafted (2b), **13** rows of
`places.tsv` and **11** places of the L2/L3 drafts met again. Notes drafted: **15** (11 recommended, 4 optional), and
**1** misnaming footnote. Quantities: 21 names marked by the names rule (5 by step 1, 8 by step 2, 8 by step 3,
all by spelling), the rest unmarked with the step that failed.

---

## 1. People and peoples

### 1a. Already in book 1 (form decided in `names.md`): listed only

| Printed (first) | Form | Who | Note |
|---|---|---|---|
| *Emmanuel* 69.33 … (×c. 20) | *Emmanuel* (re-proposed *Emmanuēl* in `L1-names-quantities.md`, not accepted) | Manuel I | at L1.51 |
| *Zamorino* 69.30, *Zamorinus* 69.31 … | *Zamorinus* (L1-names-quantities: *Zāmōrīnus*, proposed) | the Zamorin | — |
| *Vasci Gammæ* 80.35 | *Vascus Gamma* | Vasco da Gama | at L1.55 |
| *Alphonso Rege* 88.42 | *Alphonsus* | Afonso I of Kongo | at L1 |
| *Diui Iacobi Apostoli* 88.24 | *Jācōbus* | St James | — |
| *Diuæ Catharinæ* 87.47 | *Catharina* (L1-names-quantities: *Catharīna*, proposed) | St Catherine | — |
| *Liberi, et Herculis, et Alexandri* 74.43 | G *Lībĕr*, *Hercŭlēs*, *Alexander* | the gods and Alexander as conquerors of India | known |
| *Annibal* 79.54 | W/G *Annĭbal*: unmarked | Hannibal | known |
| *Christus*, *Deus* | as decided | | |

*Sosa* is in book 1 (*Consalvus Sosa*, L1 p. 19 l. 6); book 4's *Pelagius Sosa* is another man (1c).

### 1b. Met first in books 2–3: their form and note belong there

| Printed in book 4 (first) | Earlier | Remark |
|---|---|---|
| *Laurentii Almeidæ* 69.8; *Laurentius* … | L3 | killed at Chaul. W1: Mamluk victory, 1508; W2: March 1508, three days; Maffei: two days' fighting, the ship lost on the third. Agrees |
| *Franciscus* Almeida (*Prætor*; *Francisco parenti* 72.45) | L3 | his death at the Cape (78.38–54): no page read on it this time (L3's Almeida page) |
| *Campsonem* 69.29; *Campson* 69.32 | L3 | |
| *Maimames* 70.12; *Maimami* 73.40 | L3 (Mayimama Marakkar) | W1 has "the ambassador of the Zamorin … Mayimama Marakkar" aboard the Mamluk fleet: confirms L3's inference. Killed 72.13 (Maffei); W1 is silent on his death |
| *ex Mauro monacho* 69.33 | L3 *Maurum* (open there) | the same monk; book 4 does not settle name or "Moor" |
| *Albuquercius* 71.33 … | L2 | |
| *Ataris* 74.8; *Zeifadini* 74.13 | L3 | |
| *Sabaium* 75.16; *Sabaii* 83.6 | L3 (Yusuf Adil Shah) | dies 83.13–17: see 4b |
| *Idalcanem* 83.18; *Idalcan* 84.12, 84.22, 85.41, 86.43, 87.18; *Idalcanis* 84.33; *Idalcani* 85.22; *Idalcane* 83.43 | L3 *Idalcanem* (nominative open there) | **the nominative is printed: *Idalcan*, *-anis*** (also L5 p. 94.38). For L3's draft. Who: 4b |
| *Emmanuelem Passanium* 79.36 | L3 | |
| *Antonius Laurerius, Franciscanus, cuius ante meminimus* 79.42 | L3 | wrecked at Surat, captive of Mahmud (no page read) |
| *Naubeadoræ propinquum* 87.14 | L3 *Naubeadoram* | a kinsman of the Cochin king who claims the throne: no entry |
| *Nonnio Vasæo Pereriæ* 76.34; *Nonnius* 76.39 …; *Nonnij* 77.27 | L3 *Nonnius Vascus* (L3 read file n0065 l. 48) | W2 lists "Espírito Santo (captain Nuno Vaz Pereira)" at Diu: Maffei's *Vasæus Pereria*. If L3's *Nonnius Vascus* is the same man (L3 inferred so from Kerr), **one man, two printed forms**: *Vasæus* (here, L5 *Vasæo* 103.12; L1's *Petrus Vasæus* is Pêro Vaz, so *Vasæus* is Maffei's Latin for Vaz) against *Vascus* (L3 once). For L3's draft: check L3's line on the page (misprint?) and take *Nonnius Vasæus Pereria* |
| *Antonium Noroniam sororis filium* 83.35; *Antonio Noroniæ* 86.51; *Noroniæ* 87.5 | L3 has another Noronha (*Alphonsō Noroniæ*) | the stem *Noronia* is L3's; the man is new (1c) |

### 1c. New people

Quantities column: the source, or the names-rule step and what decided it; "unmarked" with the step that failed.
Spelling: the series' (u/v, i/j, æ).

| Printed (p.line) | Proposed | Quantities | Who; dates | Source read |
|---|---|---|---|---|
| *Mamudium Cambaiæ Regem* 69.19; *Mamudius* 69.28; *Mamudii* 70.27; *Mamudium* 79.44 | *Mamūdius* | step 1: Arabic *maḥmūd* (K1) | Mahmud Begada, Sultan of Gujarat 1459–1511, b. 20 Dec. 1445 – d. 23 Nov. 1511 | W5; W1 ("Sultan Mahmud Begada of Gujarat Sultanate") |
| *Andreas Amaralius Lusitanus* 70.3; *Andrea Amaralio* 78.26 | *Andrēās Amaralius* | G *Andrēās*; *Amaralius*: steps 1–2 none; step 3 (Port. *Amaral*, oxytone by spelling) falls on *-ra-*, the Latin penult *-li-* short before a vowel: stress automatic, **unmarked** | Frei André do Amaral, chancellor of the Order of Rhodes, "Capitão da Armada dos Cristãos" who took the Turk's fleet loading timber for the Sultan's ships "destinados a danificar as Armadas … da Índia"; b. c. 1450/1455, d. after 1523 or c. 1525 (the page also has him beheaded for treason at the 1522 siege of Rhodes) | P1; W1 (timber "intercepted by the Hospitallers of St. John in Rhodes") |
| *Hocenus Persa* 70.15; *Hocenum* 70.52; *Hoceni* 71.49 … | *Hocēnus* | step 1: Arabic *ḥusayn* (K2), the diphthong *ay* giving Maffei's *e* (a long syllable): *ē* (medium) | Amir Husain al-Kurdi, "a Kurdish Mamluk, former governor of Jeddah … Mirocem in Portuguese"; fled after Diu, later murdered on the Red Sea by Selman Reis; no dates | W2, W1. *Persa*: see 4c |
| *Iazius, natione Sarmata* 70.22; *Iazium* 71.43; *Iazio* 78.11 | *Iāzius* | step 1: Persian ایاز, *Ayāz* (the same name, W4's Ghaznavid, with its Persian spelling): *ā* (medium) | Malik Ayyaz, "Meliqueaz", governor of Diu c. 1507–1509 under Mahmud Begada; "died a wealthy man … in 1522" (W2) | W3, W2. *Sarmata*: see 4d |
| *Regi Madrafaxao Mamudii parenti* 70.27 | *Madrafaxa*? (nominative open) | none; unmarked (no step: the name is not identified) | not identified. See 4e | — |
| *Nizamalucus* 71.9; *Nizamaluco* 71.11; *Nizamalucum* 78.22 | *Nizāmalucus* | step 1: Arabic/Persian *niẓām* (K4; W6 prints نظام): *ā*; *-mulk* short | Ahmad Nizam Shah, founder of the Ahmadnagar Sultanate, title "Nizam ul-Mulk Bahri" from 1486, independent from 1490 (Victory of the Garden, 28 May 1490), d. 1508 or 1509. Maffei's *ūnus è Decanī rēgnī præfectīs* agrees with the Bahmani break-up | W6 |
| *Pelagio Sosa trierarcho* 72.39 | *Pelagius Sosa* | G *Pĕlăgĭus*; *Sosa* as L1 (L1-names-quantities proposes *Sōsa*, not accepted) | **inferred**: Paio de Sousa (Paio = Pelágio), "captain of the galley São Miguel", killed at Dabul shortly after (W2). Maffei has him at Chaul only; W2 does not list the Chaul captains | W2 |
| *Laurentium Frerium Catum* 73.24 | *Laurentius Frerius Catus* | G *Laurentĭus*; *Frerius* unmarked (step 3: Port. *Freire*, the stress on the Latin antepenult: automatic); *Catus*: G *cătus* is the adjective, the name unmarked | Almeida's servant (*vernaculus*), killed defending his master's body. **Not identified** on a page (Lourenço Freire Gato? unverified). Maffei explains him | — |
| *Andreas nomine Portuensis* 73.30 | *Andrēās Portuēnsis* | G *Andrēās*; M *Portuēnsis* (G *portŭēnsis*, ū short; the ē of *-ēnsis* stands) | the lookout who fought two days from the masthead. Not identified. Maffei explains | — |
| *Nonnio Vasæo Pereriæ* 76.34 | *Nonnius Vasæus Pereria* | *Vasæus* W *Vasaeus* (unmarked); *Pereria* unmarked (step 3: Port. *Pereira*, stress on the Latin antepenult: automatic) | Nuno Vaz Pereira, captain of the *Espírito Santo* at Diu (3 Feb. 1509). Maffei: died of the arrow three days later. W2 lists him; no dates | W2. See 1b |
| *Rhotericus Soarius* 77.15 | *Rhotericus Soarius* | as L1 (*Rhotericus*) and L2 (*Soarius*) | **inferred**: Rui Soares, captain of the caravel *Santa Maria da Ajuda* at Diu (Rui = Rodrigo: the equation is ours) | W2 |
| *Paulo Iouio* 78.8 | *Paulus Jovius* | G *Paulus*; W *Iovius* (G *Jŏvĭus*: short): unmarked | Paolo Giovio, "Latin: Paulus Jovius", 19 Apr. 1483 – 11 Dec. 1552, of Como; *Historiarum sui temporis* (1550–52) | W10 |
| *Fernandum Cotinium* 78.29; *Cotinij* 78.34; *Cotinius* 79.3 … | *Fernandus Cotinius* | *Fernandus* L1; *Cotinius* unmarked (step 3: Port. *Coutinho*, paroxytone by spelling, stress on the Latin antepenult *-ti-*: automatic) | D. Fernando Coutinho, marshal of Portugal, sailed 1509 with 15 ships and 1,600 soldiers (Maffei: 15 ships, 3,000 men), killed at Calicut 4 Jan. 1510; born before 1475 ("a. 1475") | P2 |
| *Didacus Lupius Sequeria* 79.44; *Sequeria* 80.21 …; *Sequeriam* 81.4; *Sequeriæ* 81.19 | *Dīdacus Lupius Sequeria* | W *Dīdacus*; *Lupius* (L3, unmarked); *Sequeria* unmarked (step 3: Port. *Sequeira*, stress on the Latin antepenult: automatic) | Diogo Lopes de Sequeira, 1465–1530; at Malacca 11 Sep. 1509; governor of Portuguese India 1518–1522 | W11, W13 |
| *Mamudij alterius tyranni* 80.24; *Mamudius* 81.14; *Mamudio* 81.28 | *Mamūdius* (as above: **two men, one form**) | step 1 as above | Mahmud Shah, Sultan of Malacca 1488–1511, pretender 1513–1528, d. 1528. See 4f (*ex Arabiā oriundus*) | W12, W13 |
| *Sionis seu Sabanni Rege* 80.25 | *Sabannus* | none; unmarked (no step: the form not identified) | the king of Siam (Ayutthaya). W13: Malacca's land "was once subject to the Kingdom of Siam" (Maffei: *dēscīverat*: agrees). *Sabannus* not explained | W13 |
| *Hieronymum Texeriam* 80.27 | *Hierōnymus Texeria* | G *Hierōnymus*; *Texeria* unmarked (step 3: Port. *Teixeira*, stress on the Latin antepenult: automatic) | Jerónimo Teixeira, Sequeira's envoy. **Unverified**: no page read names him | — |
| *Bendaram* 80.41 | (a title) | — | Maffei: *præfectum urbis quem vocant Bendaram*: the *bendahara* (W12: "the prime minister (bendahara in Malay)"; in 1509 Tun Mutahir, W12). A title, glossed: no entry, no note | W12 |
| *Vtimutis* 81.31, 81.48; *Raiam* 81.32 | *Utimutis* (nominative open: *Utimutis*? *Utimuti*?) | none; unmarked (Malay/Javanese mark no length; step 3 not read) | Utimuti Raja, the Javanese merchant chief of Malacca. **Unverified**: no page read names him (W13 has the Javanese merchants turning the sultan against Sequeira). *Raia* a title (G *raia* is the fish: another word) | — |
| *Patiacus* 81.33, 81.54 | *Patiacus* | none; unmarked | Utimuti's son (Maffei). Not identified | — |
| *Timoia* 83.5; *Timoiæ* 83.27; *Timoiam* 83.35 | *Timōia* | step 3, by spelling: Port. *Timoja* (P3), paroxytone, the Latin penult *-mo-* open: *ō* (low). Step 1 (Kannada *Timmayya*?) not read | Timoji, "privateer and pirate … served the Vijayanagara Empire and the Portuguese"; operated from Honavar and Anjediva; d. 1512 (opium, at the Vijayanagara capital) | W9, P3 |
| *Camalcanem* 84.16; *Camalcan* 84.19 … | *Camālcan* (*Camālcanem*) | step 1: Arabic *kamāl* (K3): *ā*; *khān*'s ā not read: the second stem left unmarked | **inferred**: Kamal Khan, who managed Bijapur for the boy Ismail (W8, W7: "aided in his rule by a certain Kamal Khan"). But P3 names the general who retook Goa "Pulatecão" (Pulad Khan): see 4b. Maffei explains (*ducem*) | W8, W7, P3 |
| *Miracenum è principibus ciuitatis* 84.46 | *Miracenus* | none; unmarked | a Goan Muslim notable executed for treason. Not identified. Maffei explains | — |
| *Zufolarinus* 85.10 | *Zufolarīnus* | step 2: the suffix *-īnus* (as *Zamorīnus*, L1-names-quantities, proposed) (low) | the vanguard captain of 11 May 1510. Not identified (P3's *Pulatecão*? unverified) | — |
| *Ioannem Machiadum* 85.22 | *Jōannēs Machiādus* | *Jōannēs* L1; *Machiādus* step 3, by spelling: Port. *Machado*, paroxytone, Latin penult *-a-* open (low) | João Machado, "um renegado português que era agora um capitão prestigiado sob as ordens do Hidalcão, embora permanecesse cristão", sent to treat with Albuquerque | P3 |
| *Antonium Noroniam* 83.35 | *Antōnius Noronia* | G *Antōnius*; *Noronia* as L3 | D. António de Noronha, Albuquerque's nephew (Maffei: *sorōris fīlium*; P3: "seu popular sobrinho"); led the landing at Panjim 16 Feb. 1510; killed in the second siege (1510). Birth not read (the pt page "António de Noronha (1485-1510)" not found) | P3 |
| *Ioannes Marianus* 88.41 | *Jōannēs Mariānus* | G *Mărĭānus* | head of the twelve *fratres Cærulei* sent to Kongo. **Not identified** (the order of the "Lóios"? unverified) | — |
| *Narsingæ Reges* 84.5; *Narsingæ Rex* 87.16 | — (place, 2b) | | in 1510: Krishnadevaraya, emperor of Vijayanagara 1509–1529 (W14). Unnamed by Maffei: no entry | W14 |
| *Sultani* 77.51, 78.30 | — | | the Mamluk sultan (Campson, L3) | — |

Titles and words, not names: *Mir* (70.16, *{ar:Mir}*, glossed *dux sīve præfectus*; W2 *Mirocem* = Amir Husain);
*Melicum vocabulo gentis* (70.33; W3: "Malik being the equivalent of Lord"; G's *Mēlicus* is another word); *zalam*
(73.41, glossed: the words list); *Bendara*, *Raia* (above).

Unnamed persons (no entry): the *Calecutanus* 69.11; *regulus Baticalæ* 78.25 (W2: a dispute "between its king and …
Timoja"); the Saracen *præfectus* of Dabul 75.42; the king of Malacca's courtiers; the *Pedirensis* and *Acenorum*
kings (80.21–22); the Goan *Domīnicānæ familiæ* friar 83.49.

### 1d. Peoples and groups

| Printed (p.line) | Proposed | Quantities | Who | Note |
|---|---|---|---|---|
| *Guzarates* 69.26 | *Guzarates* | none; unmarked (step 1: Gujarati, not read) | the people of Gujarat (Maffei explains: *populī … Guzarates appellantur*) | none |
| *Nautacos, seu Gedrosios* 69.24 | *Nautacōs*, *Gedrōsiōs* | M *Nautaca*; G *Gĕdrōsĭa* | the peoples west of Gujarat by the classical names; Gedrosia is the Makran (W lemma) | none (classical) |
| *Mammalucorum* 69.37; *Mammaluci* 70.14, 77.32; *Mammalucis* 70.5 | *Mammalūcī*? | none; step 1: Arabic *mamlūk* (not read in Wiktionary: **unverified**); else unmarked | the Mamluks (W1, W2) | none (known) |
| *Turcæ* 70.22, 70.45 | *Turcæ* | G *Turcæ* | Turks | none |
| *Rumes … quasi Romæos* 70.49 | *Rumēs*, *Rōmæōs* | *Rōmæus* W; *Rumes*: nominative plural *-ēs* by morphology (stem unmarked) | Maffei's account of the name *Rūmī* for the European Turks. W2: "the rumes", the Portuguese term for Hussain's force | none (Maffei explains) |
| *Dienses* 70.43, 76.25 | *Diēnsēs* | step 2: *-ēnsis* | the people of Diu | none |
| *Sarmata* 70.22 | *Sarmata* | M | see 4d | — |
| *Malacensibus* 79.45; *Malacensis* 80.31; *Malacensium* 82.38 | *Malacēnsēs* | step 2: *-ēnsis* (the stem *Malac-* as L1; G *Mălăca* is Málaga: another place) | the people of Malacca | none |
| *Pedirensi* 80.21 | *Pedirēnsī* | step 2 | the king of Pedir | see 2b |
| *Acenorum* 80.22 | *Acenōrum* | ending only | the people of Aceh? see 4g | — |
| *Canarini* 84.4; *ora Canarina* 78.25 | *Canarīnī* | step 2: *-īnus* (W *canarinus* is another word) | the people of Kanara (L2 row *concanium*) | none |
| *Pœnos* 77.42 | *Pœnōs* | G | Carthaginians (Hannibal at Capua) | none |
| *fratres Cæruleos (vt appellant)* 88.36 | *Cæruleōs* | G *cærŭlĕus* | the blue-habited canons (Lóios?) sent to Kongo: **unverified** | none |
| *ex Dominicana familia* 83.49 | *Domīnicānā* | as L1 | Dominicans | none |
| *Iacobeæ militiæ* 88.32 | *Jacobeæ* | none; unmarked (no step) | the Order of Santiago (its convent at Palmela): **unverified** | none |

Known: *Lusitani*, *Arabes*, *Saraceni*, *Indi*, *Persæ*, *Afri*, *Æthiopes* (78.52), *Numidæ* (73.7), *Malabares*,
*Nairi* (79.19), *Goani* (L3), *Cocinenses* (L2), *Romani*, *Sinæ*, *Græci*.

---

## 2. Places

### 2a. Known

`places.tsv`: cocinum (69.9 …), ceilanum (*Ceilano* 69.10, *Ceilanum* 79.49), suezium (70.10), calecutum (76.26 …),
cananor (74.18 …), anchediva (74.32, 87.10), goa (75.23 …), bonaespei (78.40, 82.39), hierosolyma (*Hierosolymæ*
77.54), tertiae (82.40), chersonesus (*Chersonesum auream* 80.5, given as Sumatra: see 4i), congus (88.36), olisipo
(*Olisiponensis agri* 88.32). In `names.md` without a row: *Malaca* 79.50 …, *Somatra* 79.48, *Iaua* 81.31 (L1
*Javās*), *Cori promontorium* 79.47, *Ganges* 80.26, *Indus* 69.21 (G), *Nilus* 70.8, *Aegyptus*, *Syria* 77.42,
*Arabia*, *Persicus sinus* 70.18, *Asia*, *Europa*, *Africa*, *Roma* 70.48, *Lusitania*, *Hispaniæ* 88.24.
Drafted in L2/L3 (their rows stand): *Cairum* 70.8 (L3 *cairus*), *Meca* 71.25, *Socotora* 73.53, *Armuzia* 73.54,
*Calaiatum* 74.4, *Persis* 84.3, *Carmania* 70.19 (here only as others' error, see 4j), *Gangeticus sinus* 79.47,
*Canarina ora* 78.25 (L2 *concanium*), *Decanium* 69.25 (L3 *decanum*), *Colanum* — (not in book 4).

### 2b. New rows (draft; columns as `places.tsv`; `first` as p.line)

Latin labels: quantities as section 1 (G for the classical names; the names rule for the rest, step given in the
note).

```
id	latin	forms	first	modern	region	lat	lon	kind	status	source	note
cambaia	Cambaia	Cambaiæ Cambaia Cambaicæ Cambaica Cambaianum	69.19	Gujarat Sultanate (Gujarat)	India	23.22	72.655	region	stated	https://en.wikipedia.org/wiki/Battle_of_Diu ; https://en.wikipedia.org/wiki/Gujarat (API)	W2: Gujarat "known to the Portuguese as Cambaia". Unmarked (Port. Cambaia: the stress on a diphthong; step 3 gives nothing).
mandoa	Mandoa terra	Mandoam	69.23	Mandu (Malwa Sultanate)	India (Madhya Pradesh)	22.3353	75.4158	region	inferred	https://en.wikipedia.org/wiki/Mandu,_Madhya_Pradesh (API coordinates only)	By the name, east of Gujarat; page not read. W5 has Gujarat–Malwa relations. Unmarked.
sanga	Sanga	Sangæ	69.24	(Sind?)				region	inferred	—	Maffei: Gujarat bounded on the north by the kingdoms of Sanga and Dulcinda. Not identified; no page. G Sanga is a Roman cognomen: another word. No map point.
dulcinda	Dulcinda	Dulcindæ	69.24	(not identified)				region	inferred	—	As sanga. No map point.
cilicia	Cilicia	Ciliciam Cilicia	69.38	Cilicia (Ayas coast)	Turkey	36.985	35.12	region	stated	https://en.wikipedia.org/wiki/Cilicia (API) ; https://pt.wikipedia.org/wiki/Andr%C3%A9_do_Amaral	G Cĭlĭcĭa. Where the Sultan's timber ships loaded (Maffei); P1: the Turk's fleet "que ia carregar de madeira". Map only.
rhodus	Rhodus	Rhodiæ Rhodio	70.4	Rhodes (the Hospitallers)	Greece	36.17	27.92	isles	stated	https://en.wikipedia.org/wiki/Rhodes (API) ; https://en.wikipedia.org/wiki/Battle_of_Chaul	Named only in Rhodia militia, Rhodium mare. G Rhŏdius. Map only.
pelusium	Pēlūsium	Pelusium	70.8	Pelusium	Egypt	31.0417	32.545	town	stated	https://en.wikipedia.org/wiki/Pelusium (API)	G. Maffei: ten ships reached Pelusium, the timber taken up the Nile to Cairo and by camel to Suez (W1: "brought overland on camel back, and assembled at Suez").
dium	Dium	Dium Dio Dij Dienses	70.19	Diu	India (Diu)	20.7158	70.9858	isles	stated	https://en.wikipedia.org/wiki/Battle_of_Diu ; https://en.wikipedia.org/wiki/Diu,_India (API)	Maffei: insula et oppidum. W/G Dīum is the Macedonian town: another place, so unmarked (no step answers).
patalena	Patalēna ōra	Patalenæ	70.19	(Maffei: another name for the Gujarat coast)	India			coast	inferred	—	W Patalēnē: "an island situated at the mouth of the Indus" (W lemma via the tool). Maffei uses it for the Cambay coast: a loose classical name, no footnote. No map point.
gogala	Gogala	Gogala	70.44	Ghogla (the mainland town opposite Diu)?	India (Diu)			town	inferred	—	Maffei: the town Iazius founded across the channel, first Gogala, then Rumepolis. Ghogla: our guess by the name, unverified (the en page "Ghoghla" not found). Read lines: the last a damaged (doubt n0080 l. 44).
rumepolis	Rumepolis	Rumepolis	70.45	(the same town)				town	inferred	—	Maffei explains the name (Rumes + polis). No row needed if gogala takes it as a second name.
byzantium	Bȳzantium	Byzantio	70.47	Istanbul (Constantinople)	Turkey	41.0125	28.98	town	stated	https://en.wikipedia.org/wiki/Constantinople (API)	G/W. Map only.
ciaulum	Ciaulum	Ciaulum Ciaulo	71.4	Chaul	India (Maharashtra)	18.5461	72.9272	town	stated	https://en.wikipedia.org/wiki/Battle_of_Chaul ; https://en.wikipedia.org/wiki/Chaul (API)	Maffei: two leagues from the sea, on a river of its name, in Nizamalucus's share of the Deccan; W6 (Ahmad's conquests along the Konkan). Unmarked (Port. Chaul: the Latin penult a diphthong).
nabandes	Nabandes	Nabandem	74.12	(a mainland town facing Hormuz)	Iran			town	inferred	—	Maffei: continentis oppidum è regione Armuziæ, held by a garrison of Zeifadinus. Not identified (Bandar Abbas, 27.1961 56.2878 by the API, is a guess, unverified). Nominative doubtful.
dabulum	Dabūlum	Dabulum Dabuli Dabulo	75.25	Dabhol	India (Maharashtra)	17.5868	73.1752	town	stated	https://en.wikipedia.org/wiki/Battle_of_Diu ; https://en.wikipedia.org/wiki/Dabhol (API)	W2: "Dabul, an important fortified port city belonging to the Sultanate of Bijapur", razed by the viceroy (Maffei agrees, 75.49–76.17; W2's attack on Paio de Sousa and "about 6,000 men"; Maffei: a garrison of about 6,000). Quantity: step 3 by spelling (Port. Dabul, oxytone: the Latin penult bu): ū (low).
capua	Capua	Capuam	77.42	Capua	Italy			town	stated	—	G Căpŭa. Classical allusion (Hannibal's army softened at Capua); no map point.
tomarium	Nabantia seu Tomarium	Nabantiam Tomarium	77.52	Tomar (Convent of Christ)	Portugal	39.6047	-8.4175	town	stated	https://en.wikipedia.org/wiki/Battle_of_Diu ; https://en.wikipedia.org/wiki/Convent_of_Christ_(Tomar) (API)	W2: "three royal flags of the Mamlûk Sultan … displayed in the Convento de Cristo, in Tomar"; Maffei: tria vexilla … in templo Christi ad Nabantiam, seu Tomarium: agrees. Unmarked (Port. Tomar oxytone: Latin penult ri short).
baticala	Baticāla	Baticalæ Baticala	78.25	Bhatkal	India (Karnataka)	13.967	74.567	town	stated	https://en.wikipedia.org/wiki/Battle_of_Diu ; https://en.wikipedia.org/wiki/Bhatkal (API)	W2: "Baticala". Maffei: 25 leagues beyond Goa on the Canara coast. Quantity: step 3 by spelling (Port. Baticala, paroxytone): ā (low).
surratum	Surrātum	Surratum	79.43	Surat	India (Gujarat)	21.205	72.84	town	inferred	https://en.wikipedia.org/wiki/Surat (API coordinates only)	By the name (oræ Cambaicæ). Page not read. Quantity: step 3 by spelling (Port. Surrate, paroxytone): ā (low).
sicilia	Sicilia	Siciliam Siciliensis	79.53	Sicily	Italy	37.5	14.0	isles	stated	https://en.wikipedia.org/wiki/Sicily (API)	G. Map only, if at all.
aetna	Ætna	Aetnæ	80.8	Mount Etna	Italy	37.755	14.995	mountain	stated	https://en.wikipedia.org/wiki/Mount_Etna (API)	G. Comparison only; no map point.
balaluanum	Balaluanum mōns	Balaluanum	80.7	(a volcano of Sumatra)	Indonesia			mountain	inferred	—	Maffei: incolæ vocant. Not identified. No map point.
pedir	Pedir	Pedirensi	80.21	Pidie (Pedir), northern Sumatra	Indonesia (Aceh)	4.6667	96.0	region	stated	https://en.wikipedia.org/wiki/Capture_of_Malacca_(1511) ; https://en.wikipedia.org/wiki/Pidie_Regency (API)	W13: Sequeira "well treated by the kings of Pedir and Pasai … erected crosses at both places" (Maffei: columnam in utrōque lītore). Named only in the adjective; Pedirēnsis step 2.
aceni	Acenī	Acenorum	80.22	(Aceh? Maffei's second Sumatran kingdom)	Indonesia			region	inferred	https://en.wikipedia.org/wiki/Capture_of_Malacca_(1511)	W13 names Pasai, not Aceh, as Sequeira's second ally: item 4g. No coordinates until decided.
sion	Sion seu Sabannus	Sionis Sabanni	80.25	Siam (Ayutthaya Kingdom)	Thailand			region	stated	https://en.wikipedia.org/wiki/Capture_of_Malacca_(1511)	W13: "the Kingdom of Siam". G Sīōn is the biblical hill: another word, unmarked. No coordinates (the API gave none for Ayutthaya Kingdom).
ticuarinum	Ticuarīnum	Ticuarino	82.53	Tiswadi (the island of Goa, Ilhas)	India (Goa)	15.4986	73.8293	isles	inferred	https://en.wikipedia.org/wiki/Tiswadi_taluka (API; "Ilhas de Goa" redirects there)	By the sense (Goa est urbs in Ticuarino insula). Page not read. Quantity: step 2, -īnus (low).
onor	Onor	Onoris Onore Onorem	83.4	Honavar	India (Karnataka)	14.28	74.4439	town	stated	https://en.wikipedia.org/wiki/Timoji ; https://pt.wikipedia.org/wiki/Conquista_portuguesa_de_Goa ; https://en.wikipedia.org/wiki/Honnavar (API)	W9: Timoji "rendered" horses "to the raja of Honavar"; P3: "a cidade de Onor". Quantity: step 3 by spelling (Port. Onor, oxytone): Onōris (low).
panginum	Panginum castellum	Panginum Pangino	83.38	Panjim (Panaji)	India (Goa)	15.4989	73.8278	fort	stated	https://pt.wikipedia.org/wiki/Conquista_portuguesa_de_Goa ; https://en.wikipedia.org/wiki/Panaji (API)	P3: the fort at "Pangim" taken by António de Noronha, 16 Feb. 1510 (Maffei 83.35–39: agrees). Quantity: step 3 by spelling (Port. Pangim, oxytone): Pangīnum (low).
bardesium	Bardesium castellum	Bardesium Bardesio	83.38	Bardez (the fort on the mainland side; Reis Magos?)	India (Goa)	15.5894	73.8183	fort	inferred	https://en.wikipedia.org/wiki/Bardez_taluka (API coordinates only)	By the name. Which fort: not read (Reis Magos 15.4969 73.8089, a guess). Unmarked (Latin penult si short).
narsinga	Narsinga	Narsingæ	84.5	Vijayanagara Empire	India	15.3333	76.46	region	stated	https://en.wikipedia.org/wiki/Krishnadevaraya ; https://en.wikipedia.org/wiki/Vijayanagara (API)	The Portuguese Narsinga for Vijayanagara: by W9/P3's "Bisnaga" and the context; the form Narsinga is on no page read (unverified). Unmarked (closed penult).
duaearbores	Duæ Arborēs	duas arbores	85.21	(a place near Goa, Duas Árvores?)	India (Goa)			place	inferred	—	Maffei: ita locum appellant. Not identified. No map point.
taracolum	Taracōlum	Taracolum	87.17	(a Bijapur town attacked by Vijayanagara in 1510)	India			town	inferred	—	Not identified (no page read). Quantity: step 3 by spelling (Port. *Taracol*?, oxytone, unverified): ō (low).
palmula	Palmula	Palmulano	88.32	Palmela (the Order of Santiago's convent)	Portugal	38.5667	-8.9	town	inferred	https://en.wikipedia.org/wiki/Palmela (API coordinates only)	Maffei: Palmulano Jacobeæ militiæ contubernio, Olisiponensis agri. By the name; page not read. Adj. Palmulānus: step 2.
compostella	Compostella	Compostellano	88.33	Santiago de Compostela (the cathedral)	Spain (Galicia)	42.8778	-8.5444	town	stated	https://en.wikipedia.org/wiki/Santiago_de_Compostela (API)	Maffei's Compostellanum templum. Adj. Compostellānus: step 2.
callaica	Callaica terra	Callaicæ	88.34	Galicia	Spain	42.8	-7.9	region	stated	https://en.wikipedia.org/wiki/Galicia_(Spain) (API)	G Callăĭcus (short). L2's Callæcus (João da Nova) is the same name in another spelling: for the names list.
indicus	Ōceanus Indicus	Oceano Indico	85.29	Indian Ocean	Indian Ocean			sea	stated	—	Known; map label only.
```

(*Rhodium mare* 78.27 needs no row of its own: row *rhodus*.)

Places described but not named (no row): the shoals at Chaul's river mouth; the *Mandovī* estuary at Goa (P3:
"rio Mandovi"); the palace and arsenal of Goa; the Cape where Almeida died (bonaespei).

Endings fixed by morphology (for the forms lines later): *Diō* 71.50, *Dī(j)* 75.27 (gen.), *Ciaulō* 72.31,
*Pēlūsium*, *Cairum*, *Dabulō*? (not printed), *Goæ*, *Onōre* 83.7, *Pangīnō* 85.42, *Bardesiō* 85.42,
*Palmulānō*, *Compostellānō*, *Callaicæ* (G short), *Ticuarīnō*, *Siciliēnsis* (G), *Indicō Ōceanō*.

---

## 3. Identifying notes (Latin, book 1's formulas), at first mention in book 4

Words checked with the pipeline (2026-12-22): *rēx*, *dux*, *nauarchus* (book 1's), *gubernātor*, *posteā*, *nātus*,
*ante*, *eques* (G *ĕquĕs*), *Rhodius* (G short), *historicus* (G short), *Cōmēnsis* (G), *pīrāta* (G), *classis*,
*præfectus*. *Gujarat*, *Ahmadnagar*, *Bijapur*, *Diī* (the stem unmarked, see row *dium*), *Malacæ* (book 1's stem)
modern or unmarked. R recommended, O optional.

| # | p.line | Word | Note | Source | |
|---|---|---|---|---|---|
| 1 | 69.19 | *Mamudium* | *Gujarat rēx 1459–1511.* | W5 | R |
| 2 | 70.4 | *Lusitanus* (after *Amaralius*) | *Eques Rhodius, nātus circā 1450, obiit post 1523.* | P1 (the page's alternative, executed 1522, left out: see 4a) | R |
| 3 | 70.15 | *Persa* (after *Hocenus*) | *Rēctē Kurdus: Ægyptiæ classis præfectus.* | W2 ("a Kurdish Mamluk"); item 4c. *Kurdus*: no source knows it | O (Nathan: footnote the misnaming, or the plain *Ægyptiæ classis præfectus.*) |
| 4 | 70.22 | *Iazius* | *Diī præfectus sub Gujarat rēge, obiit 1522.* | W3, W2 | R |
| 5 | 71.9 | *Nizamalucus* | *Ahmadnagar rēx 1490–1508 vel 1509.* | W6 | R |
| 6 | 76.34 | *Pereriæ* | *Lūsītānus nauarchus, obiit 1509.* (the year Maffei's: three days after Diu) — **only if L3's *Nonnius Vascus* is another man**; if the same, the note is L3's and none here | W2; 1b | O |
| 7 | 78.8 | *Iouio* | *Historicus Cōmēnsis, 1483–1552.* | W10 | R |
| 8 | 78.29 | *Cotinium* | *Lūsītānus dux, nātus ante 1475, obiit 1510.* | P2 | R |
| 9 | 79.44 | *Sequeria* | *Lūsītānus nauarchus, posteā Indiæ Lūsītānicæ gubernātor 1518–1522, 1465–1530.* | W11 | R |
| 10 | 80.24 | *Mamudij* | *Malacæ rēx 1488–1511, obiit 1528.* | W12 | R |
| 11 | 83.5 | *Timoia* | *Pīrāta Indus, obiit 1512.* | W9 | R |
| 12 | 83.18 | *Idalcanem* | *Ismail Adil Shah, Bijapur rēx 1510–1534.* (only if 4b is decided for Maffei's account) | W8, W7, P3 | O |
| 13 | 83.35 | *Noroniam* | *Lūsītānus nauarchus, obiit 1510.* | P3 | R |
| 14 | 77.15 | *Soarius* | *Lūsītānus nauarchus.* (**inferred** Rui Soares) | W2 | O |
| 15 | 72.39 | *Sosa* | *Lūsītānus nauarchus, obiit 1508 vel 1509.* (**inferred** Paio de Sousa; W2 undated, between Chaul and Diu) | W2 | R |

Draft Apply lines (ids to be set when the sections are cut; each to be checked to land once, as in `L1-notes.md`):
```
L4.?#1	Mamudium	Gujarat rēx 1459–1511.
L4.?#1	Lusitanus	Eques Rhodius, nātus circā 1450, obiit post 1523.
L4.?#1	Iazius	Diī præfectus sub Gujarat rēge, obiit 1522.
L4.?#1	Nizamalucus	Ahmadnagar rēx 1490–1508 vel 1509.
L4.?#1	Sosa	Lūsītānus nauarchus, obiit 1508 vel 1509.
L4.?#1	Iouio	Historicus Cōmēnsis, 1483–1552.
L4.?#1	Cotinium	Lūsītānus dux, nātus ante 1475, obiit 1510.
L4.?#1	Sequeria	Lūsītānus nauarchus, posteā Indiæ Lūsītānicæ gubernātor 1518–1522, 1465–1530.
L4.?#1	Mamudij	Malacæ rēx 1488–1511, obiit 1528.
L4.?#1	Timoia	Pīrāta Indus, obiit 1512.
L4.?#1	Noroniam	Lūsītānus nauarchus, obiit 1510.
```
(*sub*, *rēge* not separately looked up; *Lusitanus* at 70.4 may need a copy number: the word recurs.)

**No note proposed** (book 1's reasons, `L1-notes.md` 16). *Maffei explains them:* Laurentius Frerius Catus, Andreas
Portuensis, Camalcan (*ducem*), Miracenus, Zufolarinus, Joannes Machiadus (*exsulem*), the *Bendara*, Utimutis
(*Raiam*), Patiacus (*filius*). *Not identified:* Madrafaxa, Sabannus, Joannes Marianus, Hieronymus Texeria (no page).
*Known:* Hannibal, Liber, Hercules, Alexander, St James, St Catherine. *First in books 2–3:* see 1b.

**Place footnote:** none recommended. Optional, on *Acenorum* 80.22: *Rēctē Pasai (W13).* Held until 4g is checked
in a chronicle.

---

## 4. What Maffei confuses or misnames (with the evidence seen)

**a. Amaral's capture of the timber fleet (70.3–11) before Chaul.** W1: half the timber "was intercepted by the
Hospitallers of St. John in Rhodes, so that only a fraction of the planned fleet could be assembled at Suez", before
the fleet left (Feb. 1507). P1: Amaral, captain of the Christian fleet, "tomou e desbaratou a armada do Turco que ia
carregar de madeira", rewarded in 1514 (no year given for the fight). **Maffei agrees with W1.** (My earlier
lead, a 1510 date, came from memory and is withdrawn: no page read gives 1510.) P1's own dates conflict (d. after
1523 or c. 1525; also beheaded at the 1522 siege): note 2 takes "post 1523" only if Nathan accepts; else
*nātus circā 1450* alone.

**b. Sabaius's death and *Idalcan filius* (83.13–18 and after).** Maffei: Sabaius died just before Albuquerque's first
taking of Goa (Feb. 1510); his young son Idalcan then retook it. P3 agrees: "Yusuf havia morrido recentemente e seu
herdeiro Ismail Adil Shah era jovem", and "Ismail retomou então a posse da cidade" (31 May 1510). W7 disagrees: Yusuf
was "killed in the Battle of Koilkonda … on 5 December 1510, shortly after the loss of Goa"; W9 has Timoji report only
"the illness of the Sultan Yusuf". **The sources disagree; Maffei follows one side.** P3 also calls the ruler
throughout "o Hidalcão" and names his general "Pulatecão" (Maffei: *Camalcan*, with *Zufolarinus* leading the
vanguard). Note 12 optional for that reason. For L3's draft: its *Idalcanes* (nominative) is *Idalcan*.

**c. *Hocenus Persa* (70.15).** W2: "a Kurdish Mamluk … Mirocem in Portuguese". Maffei makes him a Persian (and
glosses *Mir* as his *patria lingua*). Note 3 optional.

**d. *Iazius, natione Sarmata* (70.22).** W1: "a former Russian slave"; W2: "possible Georgian or Dalmatian origin";
W3: "of Dalmatian Christian origin". The sources disagree; Maffei's *Sarmata* fits W1. No note.

**e. *Regi Madrafaxao Mamudii parenti* (70.27).** W5: Mahmud Begada was "the son of Muhammad Shah II"; his son and
successor was Khalil Khan, "Muzaffar Shah II". That *Madrafaxa* is Muzaffar (as the Portuguese spelt it) is **not on
any page read**; if it is, Maffei puts the son for the father. W3 and W2 put Ayaz in Mahmud's own service. Left open;
no note until a source for *Madrafaxa* is read.

**f. Mahmud of Malacca *ex Arabia oriundus*, a rebel against Siam (80.24–26).** W12: son of Sultan Alauddin Riayat
Shah, of the Malacca house; W13: Malacca was founded early in the fifteenth century and its land "was once subject to
the Kingdom of Siam until about ninety years prior". The rebellion is right in substance (an old secession, not
Mahmud's); the Arabian origin has no support on the pages read. For Nathan's later pass; no note.

**g. Pedir and the *Aceni* (80.21–22).** W13: "he was well treated by the kings of Pedir and Pasai … Sequeira erected
crosses at both places". Maffei has Pedir and the *Aceni* (Aceh?). If *Aceni* is Aceh, he names the wrong second
kingdom; that *Aceni* means Aceh is **unverified**. Optional footnote held (section 3).

**h. Smaller points, agreements checked:**
- Chaul: Maffei's dead *sexcentōs* of the enemy against 140 Portuguese; W1: Hussain lost "between 600 and 700". Agrees.
- Diu: three of the Sultan's flags to Tomar (W2: "three royal flags … Convento de Cristo, in Tomar"). Agrees.
- Diu: the great ship that sank last (77.21–27; W2: "a great carrack … took a continuous bombardment … to sink it by
  dusk"). Agrees. Hussain's flight on horseback (77.10; W2: "flee Diu along with 22 other Mamluks on horseback"). Agrees.
- Dabul razed (75.49–76.17; W2). Agrees. The garrison "about 6,000" (75.41; W2 "about 6,000 men"). Agrees.
- Coutinho: 15 ships (P2, "quinze naus"; Maffei *quīndecim*). Agrees; men 3,000 (Maffei) against 1,600 (P2). Small; no action.
- Sequeira at the chess board when the attack came (81.48 *latrunculōrum lūsū*; W13 "playing chess aboard his
  flagship"). Agrees (both have him aboard: Maffei 81.9–10, he had not set foot ashore).
- Goa: first taken without blood (Maffei 83.50 *sine cruōre*; P3: "sem resistência", 17 Feb. 1510); retaken on St
  Catherine's day (Maffei *VII. Kal. Decembris*; P3 "25 de novembro, dia de Santa Catarina"). Agrees.
- João Machado sent to treat (85.22; P3). Agrees. António de Noronha's death in the second siege (86.51; P3). Agrees.
- Giovio's silence on Diu (78.7–9): Maffei's own judgment of a source; not checked.

**i. *Chersonesum auream prisci appellarunt* of Sumatra (80.5).** `places.tsv` row *chersonesus* (book 1) is the
Malay peninsula; here Maffei gives the name to Sumatra. For the row's note (Maffei uses it of both); no footnote.

**j. *Carmaniam … nonnulli recentiores falso putarunt* (70.19–21).** Maffei himself rejects the identification of the
Gujarat coast with Carmania: not his error.

**Uncertain identifications, in one list:** Pelagius Sosa (= Paio de Sousa, by name and W2), Rhotericus Soarius (=
Rui Soares), Camalcan (= Kamal Khan; P3 names Pulatecão), Hocenus/Iazius quantities (step 1 from related entries),
Madrafaxa, Sabannus, Utimutis, Patiacus, Miracenus, Zufolarinus, Laurentius Frerius Catus, Andreas Portuensis, Joannes
Marianus and the *fratres Cærulei*, Hieronymus Texeria (no page); places: Mandoa, Sanga, Dulcinda, Gogala/Rumepolis,
Nabandes, Balaluanum, *Aceni*, Ticuarinum, Bardesium (which fort), Narsinga (form), Duæ arbores, Taracolum, Palmula,
Surratum (coordinates only).

## 5. Calls for Nathan

1. *Idalcan* (4b): follow Maffei's account in the notes (note 12) or leave Idalcan unnoted because the sources
   disagree on who held Goa in 1510.
2. *Hocenus Persa* (4c): misnaming footnote (*Rēctē Kurdus*) or the plain note.
3. *Nonnius Vasæus* / L3's *Nonnius Vascus*: one man, one form (*Vasæus*)? Then L3's draft takes it and its note.
4. *Mammaluci*: mark *Mammalūcī* by Arabic *mamlūk* once a source is read, or leave unmarked.
5. The step-3 "by spelling" marks (*Dabūlum*, *Baticāla*, *Surrātum*, *Onōris*, *Pangīnum*, *Taracōlum*, *Timōia*,
   *Machiādus*): accept on spelling, or wait for pronunciations read (as `L1-names-quantities.md` grades them, low).
6. Amaral's death date in note 2 (P1 conflicts with itself).

**Decision:** (open)
