# Maffei book 3: people and places (draft for phase 2)

**Draft, 2026-12-22. Nothing here is applied.** It prepares book 3's names, places and identifying notes the way
book 1's were done (`names.md`, `L1-notes.md`, `places.tsv`, `HUMAN.md` decided 7 and 11). Sections are not cut
yet, so everything is cited by printed page and line: **p.line counts the text lines of the page** in the read lines
(`data/witnesses/read/L3/n0060.tsv` … `n0078.tsv`, p. 60 from `read/L3/granada/p60.tsv`; leaf n0071 is p. 61, printed
"67"). Book 3 runs p. 49.1 – p. 68.49.

**How it was made.** Every capitalized word of the read lines was gone through by hand (the whole book read once
for this purpose); each name was compared with the register in `names.md` (book 1) and with book 2's read lines
(`read/L2/`, grep only, to flag names book 2 meets first; book 2's own draft, `L2-names-places-draft.md`, was not
opened). Quantities: `python -m pipeline latin macron` for every name (2026-12-22); "unknown" below means the tool
answered "no source knows this form". Identifications: pages opened with a fetch tool on 2026-12-22, each URL
given; English Wikipedia unless stated. Kerr's *General History and Collection of Voyages* (vol. 6, ch. 1, a
translation of Castanheda; franpritchett.com) was opened for the 1505–1508 names Wikipedia lacks: an old
translation, good for the names, not for dates. Coordinates: the Wikipedia API (`prop=coordinates`, read
2026-12-22) unless the row says a page. **Search-result excerpts that were not opened are marked unverified.**

**Counts.** People: 55 named in book 3: 10 already in book 1's register (form and, where due, note decided), 5 met first in book 2, and **40 new** (2 of them, the second and third *Abrahemus*, take book 1's form; *Cananorius* is only an epithet), plus 2 ships. Peoples: **6 new** (one a church, the Jacobites) and 11 known. Places: **38 new rows** drafted (4 of them met first in book 2); **38 known** (22 rows of `places.tsv`, 16 names in `names.md` without a row). Notes drafted: **18** (16 recommended, 2 optional), and 1 place footnote drafted but held back.

---

## 1. People and peoples

Columns: printed forms with p.line (first first); proposed form (series spelling: æ, j, v by the approved rules;
quantities and their source); who; dates; source read.

### 1a. Already in book 1 (form decided in `names.md`): listed only

| Printed (first) | Form as decided | Who here | Note |
|---|---|---|---|
| *Emmanuel* 49.1 (×c. 25) | *Emmanuel*, *Emmanuēlī* … (L1 forms lines) | Manuel I | note given at L1.51 |
| *Zamorino* 49.17, *Zamorinus*, *Zamorini* | *Zamorinus* | the Zamorin of Calicut | no note in L1 (explained there) |
| *Fernando* 50.37, 51.31; *Fernandi* 51.15 | *Fernandus* | Ferdinand II of Aragon (*socer*) | note at L1.42 |
| *Alexandrum* 50.35, *Alexander* 51.3 | *Alexander* (L1 dictionary) | Maffei: Alexander VI, but see item 4a | **misnaming**: footnote proposed (3, no. 3) |
| *Abrahemum* 51.44, *Abrahemo* 52.49 | *Abrahemō* (L1.59) | Ibrahim of Kilwa, the same man as L1.59 ("Mir Habraemo", https://en.wikipedia.org/wiki/Kilwa_Sultanate) | no note in L1 |
| *Abrahemo* 57.19 | *Abrahemō* | **another man**: the Fartak commander at Suq (Socotra), "Sheikh Ibrahim", killed (https://en.wikipedia.org/wiki/Battle_of_Socotra) | Maffei explains (*præfectō*) |
| *Abrahemum* 67.26 | *Abrahemum* | **a third man**: one at Hormuz, *Ataris inimīcum* (no page names him) | Maffei explains |
| *Iacobo* 52.3 | *Jācōbō* (L1 dictionary) | St James (the fort at Kilwa named for him) | — |
| *Ioannes Barrius* 55.33 | *Jōannēs Barrius* | João de Barros | note at L1.46 |
| *Catharinæ* 50.32 | *Catharinæ* (L1, unmarked) | St Catherine of Alexandria (L1.14's cape is named for her) | known to every reader |
| *Vascus* 54.44 | *Vascus* (L1 dictionary, Vasco da Gama's name) | the given name of Nonnius Vascus (1c) | — |
| *Nonnius* 54.44; *Nonnium* 61.4, *Nonnio* 61.29 | stem as L1 *Nonniō* (forms line, unmarked) | two men: Nuno Vaz Pereira (54.44) and Nuno da Cunha (61.4) | see 1c |
| *Tristanus* 56.15 … | *Tristanus* (L1.12, unmarked) | Tristão da Cunha (L1's was Tristão Vaz Teixeira) | see 1c |
| *Christus*, *IESVM*, *MARIAE*, *Thomæ* … | as decided | — | — |

### 1b. Met first in book 2 (by `read/L2/`): their form and first note belong to book 2

| Printed in book 3 | In book 2 | Who | Remark |
|---|---|---|---|
| *Alphonso Albuquercio* 56.15–16, *Albuquercius* (×c. 40) | *Albuquercius* ×2, *-ium*, *-ii*, *-ij* (L2 p. 54–56: *Franciscus Albuquercius*, *Albuquercius vterque*) | Afonso de Albuquerque, c. 1453 – 16 Dec. 1515 (https://en.wikipedia.org/wiki/Afonso_de_Albuquerque) | check that book 2 names Afonso, not only Francisco; if not, the note is book 3's (*Lūsītānus dux, circā 1453–1515.*) |
| *Trimumpara* 52.29, *Trimumparæ* 52.35 | ×31 | Unni Goda Varma, "Trimumpara Raja", Cochin, "(?-1503)" (https://en.wikipedia.org/wiki/Kingdom_of_Cochin) | — |
| *Petrus Aluarus Capralis* 55.14–15 | *Capralis* ×11 | Pedro Álvares Cabral | — |
| *Patiecum* 59.47 | ×6 | Duarte Pacheco Pereira | — |
| *Apostoli Thomæ* 56.48 | *Thomas* ×6 (L2 p. 48) | Thomas the Apostle | Gaffiot *Thōmās* → *Thōmæ* |

### 1c. New people

Quantities: G = Gaffiot (via the pipeline), W = Wiktionary, M = Macronizer; "unknown" = no source; endings marked
only where Latin morphology fixes them (`brief.md` Names).

| Printed (p.line) | Proposed | Quantities from | Who; dates | Source read |
|---|---|---|---|---|
| *Campsone* 49.20, *Campsonem* 49.23, 51.9, *Campson* 50.10, 50.35, 51.1 | *Campson* (*Campsone*, *Campsonem*) | unknown; nothing fixed | al-Ashraf Qansuh al-Ghawri, Mamluk sultan, reigned 20 Apr. 1501 – 24 Aug. 1516; born c. 1441 | https://en.wikipedia.org/wiki/Al-Ashraf_Qansuh_al-Ghawri |
| *Maimames* 49.21 | *Maimames* | unknown | **inferred**: Mayimama Marakkar, the Zamorin's ambassador to Egypt in 1504, killed at Chaul 1508; birth unknown. By the name and the embassy; the page names no envoy from Aden | https://en.wikipedia.org/wiki/Mayimama_Marakkar |
| *Maurum* 50.30 | *Maurum* (if a name) | (G *Maurus*, the adjective: no long) | the monk sent from Sinai: "the Grand Prior of the Saint Catherine's Monastery" in 1504, unnamed on the page. **Open:** whether *Maurum* is his name (as Maffei's capital suggests) or "a Moor"; a search for a Frei Mauro of Sinai found nothing | https://en.wikipedia.org/wiki/Portuguese%E2%80%93Mamluk_naval_war |
| *Franciscum Almeidam* 51.29–30; *Almeida* 51.45 … (×c. 25), *Almeidæ* 52.11, *Almeidę* 52.42 | *Franciscus Almeida* | W *Franciscus* (no marks); *Almeida* unknown | Francisco de Almeida, c. 1450 – 1 Mar. 1510, viceroy 12 Sep. 1505 – 4 Nov. 1509; left Lisbon 25 Mar. 1505 with 22 ships (Maffei: VIII Kal. Apr. 1505, 22 ships: agrees) | https://en.wikipedia.org/wiki/Francisco_de_Almeida |
| *Mahometem Anconinum* 51.46–47 | *Mahomētem Anconinum* | stem *Mahomēt-* by the work rule (`data/rules/macrons.tsv`, names.md 1; W *Mahomētēs*); *Anconinum* unknown | Muhammad "Arcone", installed by Almeida 1505 as vassal sultan of Kilwa, killed about a year later; Kerr: "Mohammed Ankoni", who "espoused the Portuguese interests" (Maffei's form is Kerr's) | https://en.wikipedia.org/wiki/Kilwa_Sultanate ; https://franpritchett.com/00generallinks/kerr/vol06chap01sect02.html |
| *Laurentius Almeida* 52.24; *Laurentium* 54.15, *Laurentius* … (×c. 15) | *Laurentius Almeida* | G *Laurentĭus* (no long) | Lourenço de Almeida, c. 1480 – Mar. 1508 (Chaul) | https://en.wikipedia.org/wiki/Louren%C3%A7o_de_Almeida |
| *Ioannis Hominis* 52.27 | *Jōannis Hominis* | *Jōannēs* (L1); G *hŏmō* (no long) | **inferred**: João Homem; Kerr names "Juan Homem" in Almeida's fleet (Wikipedia's Almeida page has a "João Homere"); no dates | Kerr sect. 2 (URL above) |
| *Naubeadoram* 52.30, 52.36 | *Naubeadora* | unknown | **inferred**: Trimumpara's nephew and heir, crowned by Almeida (Kerr: "Triumpara had abdicated in favour of his nephew Nambeadora"); Wikipedia's list has "Unniraman Koyikal II (1503-1537)" after Unni Goda Varma: the same man by the succession, not by name. **Not** book 2's *Naubeadarinus* (L2 p. 55, 58: a Calicut prince; Kerr's footnote, quoted by the page, notes the name clash) | Kerr sect. 2 ; https://en.wikipedia.org/wiki/Kingdom_of_Cochin |
| *Petrus Gnaia* 52.43; *Gnaia* 53.2, 53.13, 53.49, *Gnaiam* 54.8 | *Petrus Gnaia* | *Petrus* (L1); *Gnaia* unknown | Pêro de Anaia, son of the Castilian Diego de Anaya (per Barros, as the page says; Maffei: *Castellānō patre*), d. Sofala Mar. 1506; birth unknown | https://pt.wikipedia.org/wiki/P%C3%AAro_de_Anaia |
| *Izufus* 52.48, 53.17, 53.23; *Izufi* 53.46, 54.7; *Izufum* 53.48, 53.50 | *Izufus* | unknown | Sheikh Isuf (Yçuf, Çufe) of Sofala, "blind octogenarian", once Kilwa's appointee; killed early 1506 | https://en.wikipedia.org/wiki/Portuguese_expedition_to_Sofala_(Anaia,_1505) |
| *Mengo Musafo* 53.10; *Musafo* 53.21; *Musafus* 54.6 | *Mengō Musafō* (abl. abs., 53.10; 53.21 abl.); *Musafus* | unknown; *-ō* by morphology | Mengo Musaf, Isuf's son-in-law (Maffei: *gener*) | same page |
| *Mocondes* 53.22, 53.27, 53.34 | *Mocondes* | unknown (nom. *-es*, nothing fixed) | Moconde, a mainland chief, "possibly a Makonde chieftain and vassal of Monomatapa"; 5,000–6,000 men (Maffei: 6,000) | same page |
| *Solimanus* 54.8 | *Solimanus* | unknown | Suleiman, Isuf's son, installed ruler of Sofala by Anaia (Correia and Góis name "Acute" instead, per the page) | same page; Kerr sect. 4 ("Solyman") |
| *Ludouicus Patritius Romanus* 54.17–18 | *Lūdovīcus Patritius Rōmānus* | W *Lūdovīcus*; G *pătrĭtĭus* (no long); *Rōmānus* (L1) | Ludovico di Varthema, born c. 1470 **in Bologna**, d. 1517 (or 1518); interviewed three days by Lourenço and gave him "the particulars of the Zamorin's military and naval preparations". The page's bibliography has the Latin title "Ludouici Patritii Romani Nouum itinerarium": Maffei's name is the Latin translation's. See 4c | https://en.wikipedia.org/wiki/Ludovico_di_Varthema |
| *Nonnius Vascus* 54.44 | *Nonnius Vascus* | as L1 (1a) | **inferred**: Nuno Vaz Pereira; Kerr names "Nunno Vaz Pereyra" in the 1506 battle off Cannanore; no dates | Kerr sect. 4: https://franpritchett.com/00generallinks/kerr/vol06chap01sect04.html |
| *Sabaius* 55.10, *Sabaium* 55.16 | *Sabaius* | unknown | Yusuf Adil Shah, founder of Bijapur, reigned Aug./Sep. 1490 – 5 Dec. 1510, b. 1450. Hobson-Jobson: Sabaio, "the name generally given by the Portuguese writers to the Mahommedan prince who was in possession of Goa", founder of the Adil Shahi line. The Wikipedia page gives the Portuguese name "Hidalcão" to Yusuf himself | https://en.wikipedia.org/wiki/Yusuf_Adil_Shah ; https://www.bibliomania.com/2/3/260/1286/20203/1.html |
| *Idalcanem* 55.10 | *Idalcanes*? (acc. *Idalcanem*; nominative unknown) | unknown | **inferred**: Ismail Adil Shah, Yusuf's son and successor (Yusuf page; no reign dates there). Maffei explains (*quī Idalcanem genuit*); no note proposed | https://en.wikipedia.org/wiki/Yusuf_Adil_Shah |
| *Antonio Fernando* 55.13–14; *Abdalæ* 55.17, *Abdala* 55.24 | *Antōnius Fernandus*, *Abdala* | *Antōnius*, *Fernandus* (L1); *Abdala* unknown | "A Portuguese renegade named António Fernandes commanded the fleet" (Siege of Anjadiva, 1–16 Mar. 1506); the page gives no Muslim name. Maffei explains him | https://en.wikipedia.org/wiki/Siege_of_Anjadiva_(1506) |
| *Emmanuel Passanius* 55.21 | *Emmanuel Passanius* | *Emmanuel* (L1); *Passanius* unknown | Manuel Pessanha ("Passanha" in the infobox), commander of the fort at Anjediva 1506. His Genoese descent (Maffei) **unverified**: a search found only the 14th-c. Genoese admiral of the same name, no link shown | same page |
| *Eunuchum Candaces* 56.6 | *Candacēs* (gen.) | G *Candăcē, ēs* | the Ethiopian eunuch of Acts 8 and Queen Candace: biblical, no note | — |
| *Dorotheus Tyri Episcopus* 56.7 | *Dōrotheus* | G *Dōrŏthĕus* | Dorotheus of Tyre, c. 255–362, b. Antioch; works pseudepigraphically ascribed to him ("Pseudo-Dorotheus" in See also); the page does not mention the eunuch's preaching | https://en.wikipedia.org/wiki/Dorotheus_of_Tyre |
| *Constantino Magno* 56.7–8 | *Cōnstantīnō Magnō* | G *Cōnstantīnus* | Constantine the Great: known to every reader, no note | — |
| *Tristanus Acunia* 56.15; *Tristani* 56.31, *Tristanus* …; *Acuniæ* 60.29, *Acunia* 60.39, 61.49 | *Tristanus Acunia* | *Tristanus* (L1); *Acunia* unknown | Tristão da Cunha, c. 1460 – c. 1540 | https://en.wikipedia.org/wiki/Trist%C3%A3o_da_Cunha |
| *Alphonso Noronię* 57.37 | *Alphonsō Noroniæ* | *Alphonsus* (L1); *Noronia* unknown | Afonso de Noronha, first captain of the fort at Suq 1507 (Socotra list: Apr. 1507 – Nov. 1509, search excerpt, unverified); Kerr: "nephew to De Cunna" | https://en.wikipedia.org/wiki/Battle_of_Socotra ; Kerr sect. 4 |
| *Antonius Laurerius Franciscanus* 57.38 | *Antōnius Laurerius* | *Antōnius* (L1); *Laurerius* unknown | António do Loureiro, the Franciscan who said mass in the fort's church. (Antwerp 1605 prints *Laurentius*: read-lines doubt n0068 l. 42; Florence's *Laurerius* fits the name) | https://en.wikipedia.org/wiki/Battle_of_Socotra |
| *Laurentius Brittus* 58.24; *Brittus* 59.1, 60.5; *Brittum* 59.21 | *Laurentius Brittus* | G *Laurentĭus*; *Brittus* unknown | Lourenço de Brito, captain of the fort at Cannanore (from 23 Oct. 1505; the siege 27 Apr. – 27 Aug. 1507); no dates | https://en.wikipedia.org/wiki/Siege_of_Cannanore_(1507) ; https://en.wikipedia.org/wiki/Francisco_de_Almeida |
| *Thomæ Fernandi architecti* 58.37 | *Thōmæ Fernandī* | G *Thōmās*; *Fernandus* (L1) | Tomás Fernandes, architect of the fort at Suq (Battle of Socotra page; the Cannanore page does not name him) | https://en.wikipedia.org/wiki/Battle_of_Socotra |
| *Guadalaiara* 59.9 | *Guadalajara* (consonantal i → j, the approved rule) | unknown | Kerr: "a Spanish officer named Guadalaxara"; Maffei explains (*nātiōne Castellānus*) | Kerr sect. 4 |
| *Cananorius* 59.43, 60.9, 60.28, 60.35 | *Cananorius* | unknown | the Kolathiri, king of Cannanore (unnamed by Maffei and the page) | https://en.wikipedia.org/wiki/Siege_of_Cannanore_(1507) |
| *Nonnium* 61.4, *Nonnio* 61.29 | *Nonnius* | as L1 | Nuno da Cunha, son of Tristão, c. 1487 – 5 Mar. 1539, governor of Portuguese India 1529–1538 (the page does not mention Ponnani) | https://en.wikipedia.org/wiki/Nuno_da_Cunha |
| *Zeifadinus* 62.5, 65.49; *Zeifadino* 64.2, 66.21, 66.23; *Zeifaidinus* 65.26 (misprint, doubt n0075 l. 29); *Zeifadini* 65.34–35; *Zeifadinum* 66.6 | *Zeifadinus* (*Zeifadinō*, *Zeifadinī*) | unknown; *-ō*, *-ī* by morphology | Seyf ad-Din, king of Hormuz, aged 12 (Kerr; Wikipedia: 15) in 1507; "poisoned in 1512 by Rais Nur-ud-Din"; accession not found | https://en.wikipedia.org/wiki/Capture_of_Ormuz_(1507) ; https://en.wikipedia.org/wiki/Portuguese_intervention_in_Hormuz_(1514%E2%80%931515) |
| *Ismaelis, cognomento Sophi* 62.6; *Ismaelis* 66.21; *Ismaelem* 66.46 | *Ismaēlis*, *Ismaēlem*; *Sophī* | G *Ismăēl, ēlis* (the biblical name: the same name); W *Sophī* (gen.) | Ismail I, shah 22 Dec. 1501 – 23 May 1524, b. 17 July 1487 | https://en.wikipedia.org/wiki/Ismail_I |
| *Ataris* 62.7, 65.21, 67.27; *Atar* 63.39, 64.9 …; *Atare* 66.17, 66.22; *Atarem* 67.29 | *Atar* | unknown | Khwaja Atar ("Cogeatar", "Coge Atar"; Kerr "Khojah Attar"), the vizier; a search excerpt (unverified) calls him a Bengali eunuch. Maffei explains him | Capture of Ormuz page; Kerr sect. 4 |
| *Alphonsum Lupium Costam* 62.33 | *Alphonsum Lupium Costam* | *Alphonsus* (L1); *Lupius* unknown; G *costa* (no long) | Afonso Lopes da Costa, one of the captains who left Albuquerque (Jan. 1508); no dates | Capture of Ormuz page |
| *Antonium Campensem* 62.33–34 | *Antōnium Campēnsem* | *Antōnius* (L1); *-ēnsis* as *Curucēnsis* (L1 forms line) | António do Campo, likewise | Capture of Ormuz page |
| *Georgius Barretus Castrius* 68.4–5 | *Geōrgius Barretus Castrius* | W *Geōrgius*; rest unknown | Jorge Barreto de Castro, sent to block the wells (search excerpt from *The Portuguese in the Sea of Oman*, unverified) | — |
| *Laurentius Syluius Castellanus* 68.11 | *Laurentius Sylvius Castellānus* | G *Silvĭus* (no long); *Castellānus* (L1) | not identified (Lourenço da Silva? no page names him) | — |
| *Amis* 68.21 (*{und:xa}*) | *Amis* | unknown (W's *amīs* is *ama*: another word) | not identified; Maffei glosses the title *xa* | — |
| *Principem* 63.43, *Principe* 65.7; *Merim* 63.44, *Merin* 65.8 | ship names | G *prīnceps* | Hormuz's two great ships; the Capture of Ormuz page names neither. **Two printed forms** *Merim*/*Merin* (1:1): which is the form is open | — |

Unnamed persons (no entry): the *Adenī rēgulus* 50.9, the *Oiēnsis dynasta* 56.28, the *Lamēnsis rēgulus* 56.30,
the *Cocinī* and *Cananorī* kings, the *rēx Fartacum* 57.11, the holy man *ex Indiæ rēgnō Deli* 55.48, the
*præfectus* of Muscat, the *Larecius rēx* 68.38.

### 1d. Peoples

| Printed (p.line) | Proposed | Quantities | Who | Status |
|---|---|---|---|---|
| *Quiloanos* 52.48 | *Quiloanōs* | ending | people of Kilwa (place known) | no note |
| *Decaniorum* 55.11 | *Decaniōrum* | ending | the Deccan (Maffei: *quā in regiōne Goa urbs est*) | no note (explained) |
| *Goanos* 55.18 | *Goanōs* | ending | people of Goa | no note |
| *Iacobitarum* 57.3 | *Jacobitārum* | ending by the propose tool | the Jacobites (a church, not a people); see 4f | no note |
| *Fartacum* 57.11, *Fartacas* 57.15, *Fartaces* 57.25, 57.41, 68.43, 68.48 | *Fartacēs*, *Fartacās*, *Fartacum* | endings (nom. pl. *-ēs*, acc. pl. *-ās*) | the Mahra: "Fartaques (a name that comes from Cape Fartak, in Arabia)" (citation quoted on the page); Mahri settled Socotra c. 1480 (Maffei 57.11: *annīs jam sex et vīgintī*: agrees) | **note** (3, no. 14) |
| *Socotoranis* 68.48 | *Socotoranīs* | ending | people of Socotra | no note |
| *Oiensis* 56.28, *Lamensis* 56.30, *Cananorensem* 58.12 | *Oiēnsis*, *Lamensis*?, *Cananorēnsem* | *-ēnsis* as L1 | adjectives of places (2) | see 2 (*Lamensis*) |

Known peoples (book 1): *Saraceni*, *Arabes*, *Brachmanæ*, *Cafres*, *Malabares*, *Persæ*, *Mauri*, *Æthiopes*,
*Joguēs* (56.2), *Indi*, *Lusitani*.

---

## 2. Places

### 2a. Known (in `places.tsv`, by id)

olisipo (51.37), hesperides (*Hesperidas* 51.39), bonaespei (51.40), quiloa (51.44 …), mombaza (52.6), anchediva
(52.17, 55.13, 55.19, 55.25), cananor (52.19, 55.6, 58.4 …), cocinum (52.34 …), calecutum (54.17, 55.1), sofala
(52.44), magadaxum (*Magadaxo* 52.46), melinde (56.27), madagascar (56.17, 56.27), adenum (49.6, 50.9, 62.2), goa
(55.11), ceilanum (*Ceilani* 55.32; *Taprobanam* 55.33, *Taprobana* 56.9), suezium (50.25), memphis (*Mempheos*
50.24: see 4d), baetica (50.38, 51.17, 51.31), chersonesus (*aurea Chersoneso* 55.29), panane (60.42, 60.48),
lequii (*Lequiorum* 49.10). In `names.md` without a row: *Malacam* 49.9, *Sinarum* 49.10, *Molucis*
55.28, *Cori promontorio* 55.36 (L1 *Corī*, not identified there), *Nilo*, *Aegypto*, *Syria*, *Arabia*, *Persicus
sinus*, *Hispania*, *Roma*, *Europa*, *Asia*, *India*, *Africa*, *Lusitania*. Met first in book 2: *Socotoram*
(L2 p. 48), *Colanum* (L2), *Mecam* (L2), *Braua* (*Brauæ* L2 p. 55): their rows are drafted below all the same,
for book 2's draft to take or drop.

### 2b. New rows (draft; same columns as `places.tsv`, `first` as p.line)

```
id	latin	forms	first	modern	region	lat	lon	kind	status	source	note
armuzia	Armuzia	Armuziam Armuziæ Armuzianas Armuzianæ Armuziana Armuziani Armuzia	49.7	Hormuz (the city on Hormuz Island)	Iran	27.0675	56.46	town	stated	https://en.wikipedia.org/wiki/Hormuz_Island ; https://en.wikipedia.org/wiki/Capture_of_Ormuz_(1507)	Coordinates: the island (API). The page: the mainland ruler moved to the island around 1300.
geru	Geru	Geru	49.7	Jarun (Hormuz Island)	Iran	27.0675	56.46	isles	stated	https://en.wikipedia.org/wiki/Hormuz_Island	The page: "known as Organa … and as Jarun in the Islamic period". Indeclinable (insulæ Geru). (The Wikipedia title "Jarun" is a place in Croatia: do not use its coordinates.)
ogyris	Ōgyris	Ogyrim	49.7	(classical Ogyris; Maffei reports others' conjecture that it is Jarun)				isles	inferred	(search excerpts only: Pleiades puts Ogyris in the Persian Gulf; an old gazetteer weighs Masirah; neither page opened)	Maffei only reports the conjecture (quīdam … conjiciunt): no footnote. No coordinates; probably no map point.
sincapuranum	Fretum Sincapurānum	Sincapurano	49.9	Singapore Strait	Singapore, Malaysia and Indonesia	1.22	103.92	strait	inferred	https://en.wikipedia.org/wiki/Singapore_Strait (API coordinates only)	By the name. Maffei sets Malacca on it (Malacam, Sincapurano impositam freto): see item 4i. Page not read.
meca	Meca	Mecanæ Mecam	50.11	Mecca	Saudi Arabia	21.4225	39.8233	town	stated	https://en.wikipedia.org/wiki/Mecca (API)	First in book 2 (Mecam ×2). Map only.
cairus	Cairus	Cairo	50.24	Cairo	Egypt	30.0444	31.2358	town	stated	https://en.wikipedia.org/wiki/Cairo (API)	Nominative doubtful (Cairus or Cairum). Maffei: Cairō seu Babylōne, facing Memphis's ruins across the Nile: see item 4d on row memphis.
babylon	Babylōn	Babilone	50.24	Babylon Fortress (Old Cairo)	Egypt	30.0061	31.2297	town	inferred	https://en.wikipedia.org/wiki/Babylon_Fortress (API coordinates only; page not read)	Maffei gives it as Cairo's other name. Spelling open: printed i; Gaffiot Babylōn (see the spelling questions below).
sina	Sīna mōns	Sina	50.32	Mount Sinai (St Catherine's Monastery)	Egypt (Sinai)	28.5556	33.9761	mountain	stated	https://en.wikipedia.org/wiki/Saint_Catherine%27s_Monastery (API) ; https://en.wikipedia.org/wiki/Mount_Sinai (API: 28.5394, 33.9754)	Map point: the monastery (Maffei's templum … in monte Sīnā). Pages not read beyond coordinates.
judaea	Jūdæa	Iudæa	50.46	Judea	Israel/Palestine	31.6667	35.0	region	stated	https://en.wikipedia.org/wiki/Judea (API)	Map only (known to every reader).
colanum	Colanum	Colanum	52.22	Kollam (Quilon)	India (Kerala)	8.8851	76.5914	town	stated	https://en.wikipedia.org/wiki/Kollam ; https://franpritchett.com/00generallinks/kerr/vol06chap01sect02.html	Kollam page: "also known as Quilon", "Coulão in Portuguese"; Kerr: the factor "at Coulan and all his men had been killed". First in book 2. Nominative doubtful (Colanum or Colanus).
monomotapa	Monomotapa	Monomotapę Monomotapæ	52.47	Kingdom of Mutapa	Zimbabwe and Mozambique			region	stated	https://en.wikipedia.org/wiki/Mutapa_Empire	The page: Mwenemutapa, "in Portuguese, Monomotapa", the ruler's title, later the kingdom's name. Maffei: Monomotapæ rēx. No coordinates (the page gives none).
genua	Genua	Genua	55.21	Genoa	Italy	44.4072	8.9339	town	stated	https://en.wikipedia.org/wiki/Genoa (API)	Map only.
italia	Ītalia	Italiæ	55.21	Italy	Italy	43.0	12.0	region	stated	https://en.wikipedia.org/wiki/Italy (API)	Map only (known to every reader).
decanum	Decaniī (the people)	Decaniorum	55.11	Deccan	India	15.0	77.0	region	stated	https://en.wikipedia.org/wiki/Deccan_Plateau (API)	Maffei names the people; the region for the map. Page not read.
maldivae	Maldīvæ	Maldiuas Maldiuana	55.30	Maldives	Maldives	4.18	73.51	isles	stated	https://en.wikipedia.org/wiki/Maldives (API)	W Māldīvae.
piscaria	Piscāria ōra	Piscariæ	55.37	Pearl Fishery Coast (Costa da Pescaria)	India (Tamil Nadu)			coast	stated	https://en.wikipedia.org/wiki/Pearl_Fishery_Coast	The page: "from Tuticorin to Comorin"; Portuguese Costa da Pescaria (language link). No coordinates on the page.
deli	Deli	Deli	55.49	Delhi (the Delhi Sultanate)	India	28.61	77.23	region	stated	https://en.wikipedia.org/wiki/Delhi (API)	Maffei: Indiæ rēgnum Deli. Indeclinable. Page not read.
tyrus	Tyrus	Tyri	56.7	Tyre	Lebanon	33.2708	35.1961	town	stated	https://en.wikipedia.org/wiki/Tyre,_Lebanon (API)	Map only (Dorotheus's see).
arabiafelix	Arabia Fēlīx	Arabia Felice	56.8	Arabia Felix (southern Arabia)	Yemen and Oman			region	stated	(no page read)	Classical name, known; no coordinates; probably no map point.
erythra	Erythra	Erythra	56.9	(the Erythraean coasts?)				region	inferred	(search excerpt only, unverified: "the Erythraean Sea … at most, the Red Sea, Persian Gulf and western Indian Ocean")	Maffei: in Arabiā Fēlīce, tōtāque Erythrā, et in Taprobanā. Meaning open; no map point.
calles	Calles portus	Calles	56.12	Galle	Sri Lanka	6.0328	80.2156	town	stated	https://en.wikipedia.org/wiki/Galle ; https://franpritchett.com/00generallinks/kerr/vol06chap01sect04.html	Kerr: the port "Galle", a cross set up (Maffei: columnam). The Galle page dates Lourenço's visit 1502; his own page, 1505 (the sources' conflict, not Maffei's).
oia	Oia	Oia Oiensis	56.28	Oja (Swahili town)	Kenya			town	stated	https://franpritchett.com/00generallinks/kerr/vol06chap01sect04.html	Kerr: "the city of Oja, on an open shore seventeen leagues from Melinda". Not located on a modern map; no coordinates.
lamu	Lamu	Lamensis	56.30	Lamu	Kenya	-2.2694	40.9022	town	stated	https://en.wikipedia.org/wiki/Lamu (API) ; Kerr sect. 4 ("the sheikh of Lamo")	Maffei names only the adjective; the Latin nominative is open. Gaffiot's Lamēnsis is another place (macrons: unmarked, as Prasiæ, names.md 3).
braua	Braua	Brauam Braua	56.32	Barawa (Brava)	Somalia	1.1133	44.0303	town	stated	https://en.wikipedia.org/wiki/Somali%E2%80%93Portuguese_conflicts ; Kerr sect. 4	The page: Cunha and Albuquerque attacked Barawa at Malindi's request, sacked it (dated 1505 in the text, 1507 in the heading). First in book 2 (Brauæ).
socotora	Socotora	Socotoram Socotora Socotoranis	56.47	Socotra	Yemen	12.51	53.92	isles	stated	https://en.wikipedia.org/wiki/Socotra ; https://en.wikipedia.org/wiki/Battle_of_Socotra	First in book 2 (L2 p. 48).
beninum	Beninum portus	Beninum	57.12	Suq (Socotra)	Yemen	12.6658	54.06	town	inferred	https://en.wikipedia.org/wiki/Battle_of_Socotra ; https://en.wikipedia.org/wiki/Suq,_Yemen (API)	Inferred: the fort the Fartaces held and Cunha took in 1507 is Suq (São Miguel de Socotorá); no page gives the form Beninum. W's Beninum is Benin in West Africa (macrons: none).
siagrum	Syagrus prōm.	Siagrum Rosalgatum	62.15	Ras al Hadd	Oman	22.517	59.767	cape	stated	https://en.wikipedia.org/wiki/Ras_al_Hadd	Maffei: Siagrum … quod Rosalgatum hodiē vocant. Rosalgatum = Ras al Hadd by the name (the page gives no Portuguese name). The ancient Syagros is put at Ras Fartak elsewhere: item 4b.
calaiatum	Calaiatum	Calaiatum	62.16	Qalhat	Oman	22.7	59.3667	town	stated	https://en.wikipedia.org/wiki/Afonso_de_Albuquerque ; Kerr sect. 4 ("Calayate"); https://en.wikipedia.org/wiki/Qalhat (API)	Albuquerque page: "the submission of Kalhat". (The title "Kalhat" is a place in India: do not use.)
curiatum	Curiatum	Curiatum	62.22	Qurayyat	Oman	23.32	58.908	town	stated	https://en.wikipedia.org/wiki/Afonso_de_Albuquerque ; https://en.wikipedia.org/wiki/Qurayyat,_Oman (API)	Albuquerque page: "Curiati (Kuryat)". Gaffiot's cūriātus is another word (no marks).
mascatum	Mascatum	Mascatum	62.44	Muscat	Oman	23.5889	58.4083	town	stated	https://en.wikipedia.org/wiki/Muscat (API) ; https://en.wikipedia.org/wiki/Afonso_de_Albuquerque	
xoar	Xoar	Xoarem	63.34	Sohar	Oman	24.342	56.7299	town	stated	https://en.wikipedia.org/wiki/Sohar ; Kerr sect. 4 ("Soar")	Coordinates from the page. Its Portuguese language link: "Soar". Nominative doubtful (Xoar).
orfazanum	Orfazanum	Orfazanum	63.36	Khor Fakkan	United Arab Emirates	25.3392	56.3561	town	stated	https://en.wikipedia.org/wiki/Khor_Fakkan ; Kerr sect. 4 ("Orfucam")	The page: "referred to as Corfacão", taken by Albuquerque. Coordinates from the page.
persis	Persis	Perside Persidem Persis	63.40	Persia (Iran)	Iran	32.0	53.0	region	stated	https://en.wikipedia.org/wiki/Iran (API)	Map only. W Persis (no marks).
carmania	Carmānia	Carmanicum Carmaniæ	65.18	Carmania (Kerman)	Iran	29.2167	57.4333	region	stated	https://en.wikipedia.org/wiki/Kerman_province (API)	Maffei: the mainland shore opposite Hormuz (Carmanicum ad littus), and Lara Carmaniæ urbs (item 4e). Page not read.
turumbacum	Turumbacum	Turumbacum	67.49	Turumbaque wells (Hormuz Island)	Iran			wells	stated	Kerr sect. 4 ("Turumbaka")	Maffei: four miles from the city. No coordinates.
quexome	Quexome	Quexomen	68.37	Qeshm Island	Iran	26.7675	55.7725	isles	stated	https://en.wikipedia.org/wiki/Qeshm_Island ; Kerr sect. 4 ("Queixome")	The page: a theory derives the name from Portuguese "queixume"; Portuguese language link "Queixome". Nominative doubtful (Quexome, Greek acc. -en?).
lara	Lara	Lara Larecij	68.40	Lar	Iran (Fars)	27.6619	54.3231	town	stated	https://en.wikipedia.org/wiki/Lar,_Iran ; Kerr sect. 4 ("Lar")	Larecij Rēgis 68.38: the king of Lar. Gaffiot's Lăra is a nymph (no marks). Item 4e.
baharenum	Baharenum	Bahareno	68.40	Bahrain	Bahrain	26.0764	50.5535	isles	stated	https://en.wikipedia.org/wiki/Bahrain (API) ; Kerr sect. 4 ("Bahrayn")	Nominative doubtful (Baharenum or Baharenus).
```

Places described but not named (no row proposed): the mountain with the footprint, 55.44–56.4 (Adam's Peak:
"iron stanchions with chains to help the pilgrims", Ibn Battuta, https://en.wikipedia.org/wiki/Adam%27s_Peak;
6.8094, 80.4997); the fort *ab Dīvō Jācōbō* at Kilwa; the temple of the Virgin at Cannanore. Not places: *Serafinum*
66.1 (a coin, glossed; the tribute "15,000 ashrafi" on the Capture of Ormuz page agrees with Maffei's *mīllia
quīndecim*).

Spelling questions for the names list: *Babilone* (Gaffiot *Babylōn*: whether names take the dictionary's y);
*Syluius* (Gaffiot *Silvius*); *Guadalaiara* → *Guadalajara* by the j rule; *Maldiuana* → *Māldīvānā* (W's stem;
the *-ān-* by analogy, unverified).

Endings fixed by morphology in the place names (for forms lines later): *Sincapuranō* 49.9 (dat. with *impositam*),
*Cairō* 50.24, *Sīnā* 50.32 (W *Sīna*, the mountain), *Jūdæā* 50.46 (G *Jūdæa*), *Genuā* 55.21, *Ītaliæ* 55.21 (M
*Ītalia*; Gaffiot's line did not show), *Tyrī* 56.7, *Arabiā Fēlīce* 56.8, *Erythrā* 56.9 (abl.; Gaffiot's
*Ĕrўthrās* is a king, the stem unmarked), *Melindiō* 56.28, *Brauā* 56.46, *Socotorā* 62.1, *Carmānicum*,
*Carmāniæ* (W *Carmānia*), *Larā* 68.40, *Baharenō* 68.40, *Ōgyrim* 49.7 (G *Ōgўris*), *Erythræī* 56.47 (G
*Erўthræus*: y short), *piscāriæ* (G *piscārius*). *Deli* and *Calles* unmarked: Gaffiot's *Dēlī* (Delos) and
*callis* are other words.

---

## 3. Identifying notes (Latin, book 1's formulas), at first mention in book 3

Words checked with the pipeline: *rēx*, *lēgātus*, *rēgulus*, *viātor*, *Bonōniēnsis*, *gubernātor*, *Jūlius*,
*rēctē* (Gaffiot); the rest are book 1's (*Lūsītānus nauarchus*, *Pontifex Maximus*, *Gēns*, *Arabiæ*, *hodiē*,
*circā*, *obiit*, *Persārum*, *Ægyptī*). *Bijapur*, *Mahra* modern, unmarked. *Calecutī*, *Cocinī*, *Quiloæ*,
*Sofalæ*, *Armuziæ* unmarked stems (book 1's forms). Each row: copy (p.line), word, note, source; R = recommended,
O = optional.

| # | p.line | Word | Note | Source | |
|---|---|---|---|---|---|
| 1 | 49.20 | *Campsone* | *Ægyptī rēx 1501–1516.* | Qansuh al-Ghawri page | R |
| 2 | 49.21 | *Maimames* | *Calecutī rēgis lēgātus, obiit 1508.* | Mayimama Marakkar page (**inferred**) | R |
| 3 | 50.35 | *sextum* (after *Alexandrum eō nōmine*) | *Rēctē Jūlius II: Pontifex Maximus 1503–1513.* | item 4a | R |
| 4 | 51.30 | *Almeidam* | (A) *Lūsītānus, Indiæ Lūsītānicæ gubernātor 1505–1509, circā 1450–1510.* (B) *Lūsītānus dux, circā 1450–1510.* | Francisco de Almeida page (viceroy; *prōrēx* has no source, so *gubernātor*) | R (A) |
| 5 | 51.47 | *Anconinum* | *Quiloæ rēx 1505 – circā 1506.* | Kilwa Sultanate page; Kerr | R |
| 6 | 52.24 | *Almeida* (after *Laurentius*) | *Lūsītānus nauarchus, circā 1480–1508.* | Lourenço de Almeida page | R |
| 7 | 52.31 | *Naubeadoram* | *Cocinī rēx 1503–1537.* | Kingdom of Cochin page; Kerr (**inferred**; and the date clashes with Maffei's 1505, item 4h) | O |
| 8 | 52.43 | *Gnaia* | *Lūsītānus nauarchus, obiit 1506.* | pt Pêro de Anaia page | R |
| 9 | 52.48 | *Izufus* | *Sofalæ rēgulus, obiit 1506.* | Sofala expedition page | R |
| 10 | 54.18 | *Rōmānus* (after *Lūdovīcus Patritius*) | *Viātor Bonōniēnsis (Varthema), circā 1470–1517.* | Varthema page; item 4c | R |
| 11 | 54.44 | *Vascus* | *Lūsītānus nauarchus.* | Kerr (**inferred**) | R |
| 12 | 55.10 | *Sabaius* | *Bijapur rēx 1490–1510.* | Yusuf Adil Shah page; Hobson-Jobson | R |
| 13 | 56.15 | *Acunia* | *Lūsītānus nauarchus, circā 1460–1540.* | Tristão da Cunha page | R |
| 14 | 57.11 | *Fartacum* | *Gēns Arabiæ (hodiē Mahra).* | Mahra Sultanate page | R |
| 15 | 56.7 | *Dorotheus* | *Circā 255–362.* (Maffei gives his see) | Dorotheus of Tyre page | O |
| 16 | 61.4 | *Nonnium* | *Lūsītānus, posteā Indiæ Lūsītānicæ gubernātor 1529–1538, circā 1487–1539.* (or *Lūsītānus nauarchus, circā 1487–1539.*) | Nuno da Cunha page | R |
| 17 | 62.5 | *Zeifadinus* | *Armuziæ rēx, obiit 1512.* | Hormuz 1514–15 page | R |
| 18 | 62.6 | *Sophi* (after *Ismaelis, cognōmentō*) | *Persārum rēx 1501–1524.* | Ismail I page | R |

Draft Apply lines (ids to be set when the sections are cut; each to be checked to land once, as in `L1-notes.md`):
```
L3.?#1	Campsone	Ægyptī rēx 1501–1516.
L3.?#1	Maimames	Calecutī rēgis lēgātus, obiit 1508.
L3.?#1	sextum	Rēctē Jūlius II: Pontifex Maximus 1503–1513.
L3.?#1	Almeidam	Lūsītānus, Indiæ Lūsītānicæ gubernātor 1505–1509, circā 1450–1510.
L3.?#1	Anconinum	Quiloæ rēx 1505 – circā 1506.
L3.?#1	Almeida	Lūsītānus nauarchus, circā 1480–1508.
L3.?#1	Gnaia	Lūsītānus nauarchus, obiit 1506.
L3.?#1	Izufus	Sofalæ rēgulus, obiit 1506.
L3.?#1	Rōmānus	Viātor Bonōniēnsis (Varthema), circā 1470–1517.
L3.?#1	Vascus	Lūsītānus nauarchus.
L3.?#1	Sabaius	Bijapur rēx 1490–1510.
L3.?#1	Acunia	Lūsītānus nauarchus, circā 1460–1540.
L3.?#1	Fartacum	Gēns Arabiæ (hodiē Mahra).
L3.?#1	Nonnium	Lūsītānus, posteā Indiæ Lūsītānicæ gubernātor 1529–1538, circā 1487–1539.
L3.?#1	Zeifadinus	Armuziæ rēx, obiit 1512.
L3.?#1	Sophi	Persārum rēx 1501–1524.
```
(*Lūsītānicæ*, *posteā*, *dux* not separately looked up here: *Lūsītānic-* is book 1's; *posteā* and *dux* to be
checked before any Apply.)

**No note proposed** (book 1's reasons, `L1-notes.md` item 16). *Maffei explains them:* Mengus Musafus (*gener*),
Mocondes, Solimanus, Idalcanes, Antonius Fernandus/Abdala, Emmanuel Passanius, Abrahemus (Socotra; Hormuz),
Alphonsus Noronia, Antonius Laurerius, Laurentius Brittus, Thomas Fernandus, Guadalajara, Atar, the ships *Prīnceps*
and *Merim*. *No dates found:* Joannes Homo, Alphonsus Lupius Costa, Antonius Campensis, Georgius Barretus Castrius.
*Not identified:* Maurus (the monk), Laurentius Sylvius, Amis. *Known or biblical:* St Catherine, Candace and the
eunuch, Constantine, Thomas. *First in book 2:* Albuquerque, Trimumpara, Cabral, Pacheco.

**Place footnote held back:** *Siagrum* 62.15 (item 4b): a draft *Syagrus veterum hodiē Ras Fartak, in Arabiā.*
is **not** recommended until a page placing Syagros is read (only search excerpts were seen).

---

## 4. What Maffei confuses or misnames (with the evidence seen)

**a. The pope in 1504 (50.35, 51.3): Alexander VI for Julius II. Footnote proposed (3, no. 3).** Maffei has the
Sultan's threat sent *ad Alexandrum eō nōmine sextum*, and Alexander answering (51.3). The Mamluk war page dates the
Sultan's envoy, "the Grand Prior of the Saint Catherine's Monastery", to 1504 (it names no pope); Alexander VI's
pontificate ended 1503 (book 1's note: 1492–1503); Julius II's ran 1 Nov. 1503 – 21 Feb. 1513
(https://en.wikipedia.org/wiki/Pope_Julius_II). Maffei's own chronology agrees with 1504: the embassy comes before
Almeida's sailing of March 1505 (51.36–38). The shape follows book 1's *Rēctē tertiī* (L1-notes item 5).

**b. *Siagrum promontorium quod Rosalgatum hodiē vocant* (62.15).** Rosalgate is Ras al Hadd (by the name; Kerr and
Wikipedia do not give it). The ancient Syagros is put at Ras Fartak, far to the south-west: Pleiades (Barrington
Atlas, "Ras Fartak YEM", marked doubtful) and an old Periplus commentary ("unquestionably Ras Fartak") as **search
excerpts only** (Pleiades refused the fetch). If confirmed, Maffei gives the cape a classical name that belonged
elsewhere, as with *Ganaria* (L1.11). The Mahra page's "Cape Fartak" is the cape the Fartaces are named for.

**c. *Ludovīcus Patritius Rōmānus* (54.18).** Varthema was born in Bologna (page: "born around 1470 in Bologna"; his
book "Itinerario de Ludouico de Varthema Bolognese", Rome 1510). Maffei's name is the Latin translation's title,
"Ludouici Patritii Romani Nouum itinerarium" (in the page's bibliography): he took *Patritius Romanus* for a name. A
reader cannot find him under it; hence note 10.

**d. Memphis and Cairo (50.24) against row *memphis*.** Here Maffei distinguishes them: *ā Cairō seu Babylōne, quæ
interfluō Nīlō Mempheos objacet antīquæ ruīnīs* (Cairo faces Memphis's ruins across the Nile). Row *memphis* in
`places.tsv` (inferred, L1.47–50) maps Maffei's book-1 *Memphis* to Cairo. Not an error in book 3; but it weakens
the book-1 inference (did Maffei in book 1 mean Cairo, or did he use *Memphis* loosely?). For the row's note.

**e. *Lara Carmaniæ urbs* (68.40).** Lar is in Fars province (https://en.wikipedia.org/wiki/Lar,_Iran); the page
says nothing of Kerman/Carmania. A loose classical usage more than a confusion; no footnote; for the index entry.

**f. The Christians of Socotra as Jacobites (57.3).** The Battle of Socotra page: "a community of Nestorian
Christians"; the Socotra page: the Socotrans "joined the Assyrian church". Maffei: *ex Jacobitārum hæresī, propter
vīcīnitātem Æthiopiæ*. The author's, for Nathan's later pass; no footnote (like book 1's item 16 list).

**g. Who killed Izufus (53.49–54.1).** Maffei: Gnaia himself, by night. The Sofala expedition page: "Manuel
Fernandes beheaded him in his palace during a night raid in early 1506". Author's; no note.

**h. Trimumpara's abdication (52.28–31).** Maffei puts it in Almeida's time (1505), and Kerr (Castanheda) agrees
(Almeida crowned the nephew because Triumpara "had abdicated"); the Wikipedia list ends Unni Goda Varma's reign in
1503 and starts his successor's then. The sources disagree, not Maffei with all of them; hence note 7 is optional.

**i. Malacca on the *Sincapurānum fretum* (49.9).** Malacca lies on the Strait of Malacca; whether the Portuguese
of Maffei's time called the whole passage the strait of Singapore was **not checked**. Open, no note.

**j. Smaller points, no action:** *Zeifaidinus* 65.26 (a misprint beside *Zeifadinus*; doubt n0075 l. 29);
*Merim*/*Merin* (63.44, 65.8), one ship, two forms; *Laurerius* (Antwerp 1605 *Laurentius*: Florence is right by
the name). Agreements checked: Almeida's sailing date and 22 ships; the 15,000 *serafini* of tribute (page:
15,000 ashrafi); the Fartaces' 26 years on Socotra (Mahri settled c. 1480); the lobsters on the Assumption at
Cannanore (page: Castanheda's "tidal wave of lobsters" on 15 August); Cunha's relief of Cannanore (page: 27 Aug.
1507; Maffei: four months' siege, page: 27 Apr. – 27 Aug.).

**Uncertain identifications, in one list:** Maimames (= Mayimama Marakkar, by name and embassy); Maurus (name or
"Moor"?, not identified); Naubeadora (= Unniraman Koyikal II, by succession only); Joannes Homo (= João Homem, Kerr
only); Nonnius Vascus (= Nuno Vaz Pereira, Kerr only); Idalcanes (= Ismail Adil Shah); Laurentius Sylvius and Amis
(not identified); Beninum (= Suq, by context); Oia (Oja, not located); Ogyris and Erythra (meaning open); Syagrus
(item 4b); Babylon fortress and Mount Sinai (coordinates only, pages not read); Pessanha's Genoese descent
(Maffei's, unverified).

## Added 2026-12-22: *Nonnius Vascus* (54.44)

Checked on the page (Florence image 65, row 48, at 2x): it prints *Nonnius Vaſcus*, clearly, so the read line stands. Books 4 and 5 are said to print
*Vasæus* for what may be the same man (*Nonnio Vasæo Pereriæ*, image 86, row 34; `L4-names-places-draft.md`, call 3). Whether they are one man,
and which form the reading text then takes, is a names question for Nathan at book 3's phase 2, not a misreading.
