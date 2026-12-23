# Maffei book 2: people and places (draft, 2026-12-22)

**A draft proposal for book 2's phase 2. Nothing here is applied.** It follows book 1's method: `names.md` (one form
per person and place, quantities by `brief.md` Names), `L1-notes.md` and `HUMAN.md` decided 11 (Latin notes by
fixed formulas at a name's first mention; places go to `data/places.tsv`, a footnote only where Maffei confuses or
misnames one). No Apply lines yet: book 2's sections are not cut (a draft cut is in `L2-sections.tsv`, not
approved), so every place in the text is cited by **printed page and line** of the read lines
(`data/witnesses/read/L2/n0041.tsv` … `n0059.tsv`, Florence pp. 30–48), the line being the `line` column of the read
lines (the numbering `L1-transcription.md` uses, e.g. *p. 2.54*). Apply lines, with copy numbers, come when the
sections are fixed and the draft exists.

**How it was made.** Every line of book 2 was read for names (911 text lines). Each name was checked against the
register in `names.md` and the rows of `places.tsv`. Quantities: `python -m pipeline latin macron` (2026-12-22).
G means Gaffiot, W Wiktionary, M Macronizer. Only the quantities are used here; Gaffiot's text is not copied.
Identifications come from the pages named, read on 2026-12-22 with WebFetch (English Wikipedia unless the URL says otherwise).
Coordinates come from the Wikipedia API (`prop=coordinates`) or, where it gave none, from Wikidata's P625, as noted.
A page seen only as a search result is marked **unverified**.

**Spelling of the proposed forms:** the series' spelling as book 1 has it: u/v split (*Aluarus* → *Alvarus*),
consonantal i as j (*Ioannes* → *Jōannēs*, *Iacobus* → *Jācōbus*, *Coiesalles* → *Cojesalles*), ę → æ. The
printed forms are quoted as read.

## 1. People and peoples

### 1a. Already in book 1 (form decided in `names.md`; no new note)

| Printed (first in book 2) | Decided form | Who |
|---|---|---|
| *Emmanuel* 30.9 | *Emmanuel* | Manuel I (note at L1.51) |
| *MARIAE Virgini* 30.10 | *Mariæ* | the Virgin |
| *Henrico principe* 30.12 | *Henricus* | Henry the Navigator (note at L1.9) |
| *Gammæ* 30.20, *Vasco Gammæ* 30.34, *Vascus Gamma* 37.30 | *Gamma*, *Vascus* | Vasco da Gama (note at L1.55#2) |
| *Barptolemęus Diazius* 34.34 | *Barptolemæus*, *Diazius* | Bartolomeu Dias (note at L1.44). Printed *Barptolemęus* again here, and *Barptolemæo* (the saint) at 43.45: book 2 confirms Maffei's form (`names.md`, head; `L1-misprints.md` 12). |
| *Abrahemi* 35.4, *Abrahemum* 37.32, *Abrahemus* 40.44 | *Abrahem-* | the ruler of Quiloa (L1.59; no note there) |
| *Zamorinus* 35.12 | *Zamorinus* | the Zamorin |
| *Ioannes Barrius* 41.52, *Barrius* 41.54, 44.52 | *Jōannēs*, *Barrius* | João de Barros (note at L1.46) |
| *Societate IESV* 34.15 | *Jēsū* (stem of *Jēsum*, L1.35) | the Society of Jesus; no note |
| *Christi*, *Christo* passim | *Chrīst-* | |

Peoples already in book 1: *Lusitani*, *Indi*, *Aegyptijs* 35.17, *Saracenis* 35.17, *Mahometanorum* 35.21, *Nairum*
35.21, *Malabaricos* 36.5, *Malabaribus* 36.41, *Brachmanica* 36.42, *Arabas* 40.6, *Arabum* 41.40,
*Hesperiis Aethiopibus* 31.32 (here the peoples of West Africa across the Atlantic from Brazil), *Sinarum populi*
33.21, *Sinas* 37.53, *Europam* 31.52, *Europæi* 41.25 (*Eurōpæōs* L1), *Iogue* 36.10 (*Joguēs* L1.66),
*Calecutanam* etc.

### 1b. New people

Quantities: by `brief.md` Names. Where nothing marks a name, the stem is unmarked and only endings morphology fixes
are marked.

| # | Printed (page.line) | Proposed form | Quantities from | Who | Dates | Source read |
|---|---|---|---|---|---|---|
| 1 | *Petrus Aluarus Capra-lis* 30.27–28; *Capralis* 31.3 …; *Caprali* 35.12; *Caprale* 35.16 | *Petrus Alvarus Capralis* | *Petrus* as L1 (G *Pĕtrus*: unmarked); *Alvarus* as L1 *Alvarō* (forms line); *Capralis* none | Pedro Álvares Cabral, commander of the second India fleet (1500) | born 1467 or 1468 ("the former year being the more likely"), died most probably 1520 | https://en.wikipedia.org/wiki/Pedro_%C3%81lvares_Cabral |
| 2 | *Henricus Franciscanus* 30.37; *Henrico* 31.16; *Henricus antistes* 35.30; *Henrici* 36.10 | *Henricus Franciscānus* | *Henricus* as L1 (forms line, unmarked); *Franciscānus*: none knows it; stem of *Franciscus* (W unmarked) + the suffix *-ānus* (morphology, as *Dominicānus* W) | Henrique (Soares) de Coimbra, Franciscan friar; said the first Mass in Brazil, 26 April 1500; bishop of Ceuta from 1506 (Maffei: *qui postea Septæ urbis fuit Episcopus*) | c. 1465 – 14 Sept. 1532 | https://en.wikipedia.org/wiki/Henrique_de_Coimbra |
| 3 | *Ludouicus Piręus* 31.6 | *Lūdovīcus Pireus* | *Lūdovīcus* W (G silent); *Pireus* none | Luís Pires, captain of a privately owned ship, damaged by the storm at São Nicolau (Cape Verde) on 22 March 1500 and back to Lisbon | none found | https://en.wikipedia.org/wiki/2nd_Portuguese_India_Armada_(Cabral,_1500) |
| 4 | *Gaspare Lemio* 31.19 | *Gaspar Lemius* | none (nominative *Gaspar* doubtful: only the ablative is printed) | Gaspar de Lemos, captain of the supply ship, sent home with the news of Brazil (the armada page: "Gaspar de Lemos or André Gonçalves") | "15th century"; in India 1536–37 | https://en.wikipedia.org/wiki/Gaspar_de_Lemos |
| 5 | *Americus Vesputius Florentinus* 31.27 | *Americus Vesputius Flōrentīnus* | *Americus*: W marks *Amerī̆cus* (doubtful) → unmarked; *Vesputius* W unmarked; *Flōrentīnus* G | Amerigo Vespucci; sailed for Portugal 1501–02 under Gonçalo Coelho, reaching about 25° S on the Brazilian coast | 9 March 1454 – 22 Feb. 1512 | https://en.wikipedia.org/wiki/Amerigo_Vespucci |
| 6 | *Noe* 33.34 | *Nōē* | G | Noah (biblical) | — | — (no note: known) |
| 7 | *Petro Dia* 34.51 | *Petrus Dia* (Maffei's form) | *Petrus* as above; *Dia*: the lookup matches unrelated words (*dīa*, *Dia*); a surname → unmarked | Diogo Dias. The armada page: "Barros and Góis mistakenly list Diogo Dias as 'Pêro Dias'". Maffei follows them (item 4a) | none found | https://en.wikipedia.org/wiki/2nd_Portuguese_India_Armada_(Cabral,_1500) ; https://en.wikipedia.org/wiki/Pedro_%C3%81lvares_Cabral (Diogo Dias separated after a storm, found at Beseguiche 2 June 1501) |
| 8 | *Trimumparam* 35.49; *Trimumparæ* 40.8; *Trimumpara* 41.21 | *Trimumpara* | none | the king of Cochin, "the Trimumpara Raja (Unni Goda Varma)"; welcomed Cabral 24 Dec. 1500 | reign "(?-1503)" in the Kingdom of Cochin page's list, but the Battle of Cochin page has him grant Pacheco arms after 1504: **uncertain** | https://en.wikipedia.org/wiki/2nd_Portuguese_India_Armada_(Cabral,_1500) ; https://en.wikipedia.org/wiki/Kingdom_of_Cochin ; https://en.wikipedia.org/wiki/Battle_of_Cochin_(1504) |
| 9 | *Michael … Christianus è Iogue* 36.9–10 | *Michaēl* | G *Michăēl* | a jogue (yogi) baptized by Henrique's friars, Cabral's envoy to Trimumpara | — | none found (the armada page does not mention him) |
| 10 | *Ioannem Nouam Callæcum* 37.3; *Ioannes* 37.12, 37.18 | *Jōannēs Nova Callæcus* | *Jōannēs* as L1; *Nova*: Maffei declines it as the Latin adjective (*Nouam*), so *Nova*, with the morphology-fixed ending *-ā* where ablative; *Callæcus*: none knows it (G *Callăĭcus*, *Gallæcus*); Maffei's spelling kept, unmarked | João da Nova, "Galician-born minor noble", commander of the third India fleet (1501) | c. 1460 – 16 July 1509 | https://en.wikipedia.org/wiki/Jo%C3%A3o_da_Nova ; https://en.wikipedia.org/wiki/3rd_Portuguese_India_Armada_(Nova,_1501) |
| 11 | *Consaluus Coelius* 37.26 | *Consalvus Cœlius* | *Consalvus* as L1 (forms line); *Cœlius* as L1 *Cœliō* (Nicolau Coelho) | Gonçalo Coelho, commander of Portuguese voyages to Brazil 1501–02 and 1503–04 | none on the page | https://en.wikipedia.org/wiki/Gon%C3%A7alo_Coelho |
| 12 | *Apostolus Thomas* 37.46; *Thomæ* 38.26; *Diuus Thomas* 38.18 | *Thōmās* | G | Thomas the Apostle | tradition: killed 72 AD | https://en.wikipedia.org/wiki/Thomas_the_Apostle (no note: known) |
| 13 | *Saga-mo rege* 38.8–9; *Sagamus* 38.44; *Sagamo* 39.17 | *Sagamus* | none | the legendary king of Meliapor converted by Thomas. A 1927 church history names a king "Sa(n)gama" at Mylapore (seen only as a search excerpt, https://runeberg.org/kyrkohist/1927/0038.html: **unverified**); the Thomas page gives the king of the Acts as *Misdeus* | — | no note proposed |
| 14 | *Pirimal Ceilani rex* 39.14 | *Pirimal* (indeclinable) | none | one of the Magi in the legend Maffei reports (*sunt qui … ponitur*). Search results tie *Perumal* to a Kerala title, not to the Magi: **unverified** | — | no note (Maffei reports it as hearsay) |
| 15 | *tribus Magis* 39.12; *Sybillæ Indicæ* 39.13 | *Magīs*; *Sibyllæ* | *magīs* W/M; *Sibylla* G/M/W. *Sybillæ* is printed with y; the classical form is *Sibylla* (brief: the classical form where the author uses the name); a slip or Maffei's spelling to decide (item 4k) | the Magi; the "Indian Sibyl" | — | no note |
| 16 | *Vincentius Sodreus* 40.4; *Sodreus* 41.31, 41.45; *Sodreis fratribus* 41.51 | *Vincentius Sodreus* | *Vincentius* G (all short: unmarked); *Sodreus* none | Vicente Sodré, Vasco da Gama's uncle, captain of the patrol left in India in 1503 | c. 1465 – 30 April 1503 (Kuria Muria) | https://en.wikipedia.org/wiki/Vicente_Sodr%C3%A9 |
| 17 | *Naubea-darinus* 41.4–5; *Naubeadarino* 44.7; *Naubeadarini* 47.44 | *Naubeadarinus* | none | the Zamorin's nephew and heir (Maffei: *Zamorini sororis filius, et successor designatus*); the Battle of Cochin page: "Naubeadarim … the Zamorin's nephew and heir"; the Zamorin abdicated in his favour 24 June 1504 | — | https://en.wikipedia.org/wiki/Battle_of_Cochin_(1504) (no note: Maffei explains him) |
| 18 | *Blasio germano fratre* 41.45 | *Blasius* | as L1 *Blasiī* (forms line; L1's Blasius is the saint) | Brás Sodré, Vicente's brother; survived the wreck, died soon after | not stated | https://en.wikipedia.org/wiki/Vicente_Sodr%C3%A9 ; https://en.wikipedia.org/wiki/4th_Portuguese_India_Armada_(Gama,_1502) |
| 19 | *Petro … Ataidio* 42.5; *Petro Ataidio* 43.24 | *Petrus Ataidius* | none | Pêro de Ataíde, captain in Cabral's fleet and in Sodré's patrol; chosen captain-major after the wreck; wintered at Anjediva | c. 1450 – Feb. or March 1504 | https://en.wikipedia.org/wiki/P%C3%AAro_de_Ata%C3%ADde |
| 20 | *Nara-muinum* 42.21–22; *Naramuini* 42.36; *Naramuinus* 42.41 | *Naramuinus* | none | Narayan, the Cochin prince killed at the Edapalli ford (1503). Maffei: *sororis filium … hæredem regni*; the 4th armada page: "The Raja's son" (item 4f) | — | https://en.wikipedia.org/wiki/4th_Portuguese_India_Armada_(Gama,_1502) (no note: Maffei explains him) |
| 21 | *Lau-rentius Morenus* 42.23–24 | *Laurentius Morenus* | *Laurentius* as L1 *Laurentiī* (G short: unmarked); *Morenus* none | Lourenço Moreno, the Portuguese factor of Cochin, "a key figure in the city's military defence" in 1503 | born c. 1463 (Moura); last mentioned 1557 | https://eve.fcsh.unl.pt/en/node/4926 |
| 22 | *Franciscus Albuquercius* 43.23; *Franciscum* 44.47; *Francisco* 45.10 | *Franciscus Albuquercius* | *Franciscus* W (G silent on the name: unmarked); *Albuquercius* none | Francisco de Albuquerque, commander of the second squadron of the fifth fleet (1503); restored Trimumpara; lost at sea on the way home, 1504 | — died 1504 (never heard of again) | https://en.wikipedia.org/wiki/5th_Portuguese_India_Armada_(Albuquerque,_1503) |
| 23 | *Alphonsus Albu-quercius* 43.42–43; *Alphonsus* 45.21 | *Alphonsus Albuquercius* | *Alphonsus* as L1 (forms line) | Afonso de Albuquerque, Francisco's cousin (Maffei: *patruelis*); later called "the Great" (Maffei: *Magni cognomen*) | c. 1453 – 16 Dec. 1515 | https://en.wikipedia.org/wiki/Afonso_de_Albuquerque |
| 24 | *Rhotericus Dominicanus* 44.26 | *Rhotericus Dominicānus* | *Rhotericus* as L1 (another man: L1.18, L1.23); *Dominicānus* W, as L1 *Dominicānō* | a Dominican friar left at Quilon (1503). Only a search excerpt of a Taylor & Francis chapter names "Father Fr. Rodrigo" left at Coulão (https://www.taylorfrancis.com/books/9781315614861/chapters/10.4324/9781315614861-6): **unverified** | — | no note (no source read) |
| 25 | *Damianum Goesium* 44.51 | *Damianus Goesius* | *Damianus* none; *Goesius* W unmarked | Damião de Góis, author of the *Crónica do Felicíssimo Rei D. Manuel* (1566–67), keeper of the Torre do Tombo from 1548 | 2 Feb. 1502 – 30 Jan. 1574 | https://en.wikipedia.org/wiki/Dami%C3%A3o_de_G%C3%B3is |
| 26 | *Hieronymum Osorium* 44.51 | *Hierōnymus Osorius* | *Hierōnymus* G; *Osorius* none | Jerónimo Osório, bishop of Silves (1564–80), author of *De rebus Emmanuelis … gestis* (1571) | 1506 (Lisbon and Coimbra universities: 1515) – 20 Aug. 1580 | https://en.wikipedia.org/wiki/Jer%C3%B3nimo_Os%C3%B3rio |
| 27 | *Eduardo Patieco* 45.16; *Eduardus* 45.36; *Patiecus* 45.47 | *Eduardus Patiecus* | *Eduardus* as L1; *Patiecus* none | Duarte Pacheco Pereira, captain at Cochin, held it against the Zamorin March–July 1504 | c. 1460 – 1533 | https://en.wikipedia.org/wiki/Duarte_Pacheco_Pereira ; https://en.wikipedia.org/wiki/Battle_of_Cochin_(1504) |
| 28 | *Coiesalles* 46.16 | *Cojesalles* (nominative doubtful: a declension nothing fixes) | none | the engineer of the floating castles; the Battle of Cochin page: "a certain 'Cogeale', an 'Arab of Edapalli'" | — | https://en.wikipedia.org/wiki/Battle_of_Cochin_(1504) (no note: Maffei explains him) |
| 29 | *Lupum Soarium Aluarengam* 47.33; *Aluarengam* 48.4; *Aluarenga* 48.10 | *Lupus Soarius Alvarenga* | *Lupus* G (short: unmarked); *Soarius*, *Alvarenga* none | Lopo Soares de Albergaria, "also Lopo Soares de Alvarenga", commander of the sixth fleet (1504); governor of India 1515–18 | c. 1460 – 1520 | https://en.wikipedia.org/wiki/Lopo_Soares_de_Albergaria ; https://en.wikipedia.org/wiki/6th_Portuguese_India_Armada_(Albergaria,_1504) |
| 30 | *Emmanuele Vasconcellio* 48.10 | *Emmanuel Vasconcellius* | *Emmanuel* as L1; *Vasconcellius* none | Manuel Telles de Vasconcelos ("also called Manuel Telles Barreto"), left as captain of Fort Manuel, Cochin, 1505 | — | https://en.wikipedia.org/wiki/6th_Portuguese_India_Armada_(Albergaria,_1504) |
| 31 | *Iacobus Ortizius Visensis Episcopus* 48.17 | *Jācōbus Ortizius* | *Jācōbus* as L1 (G *Iācōbus*); *Ortizius* none | Diogo Ortiz de Vilhegas, bishop of Tangier 1491–1500, Ceuta 1500–04, Viseu 1505–19 | c. 1457 (Calzadilla) – 1519 | https://en.wikipedia.org/wiki/Diogo_Ortiz_de_Vilhegas |
| 32 | *Diui Ioannis Baptistæ* 47.7 | *Jōannēs Baptista* | as L1 | John the Baptist (his feast, 24 June) | — | no note |
| 33 | *Diuo Barptolemæo* 43.45 | *Barptolemæus* | as L1 (Maffei's form) | St Bartholomew (the church in the fort) | — | no note |

**Peoples and groups new in book 2:**

| Printed | Proposed | Quantities | What | Source | Note? |
|---|---|---|---|---|---|
| *è Hieronymiana familia* 30.17 | *Hieronymiānus* | none knows it: *Hieronymiāna*, the stem left unmarked (G's *Hierōnymus* is not this word) and *-ān-* marked as the suffix, as L1 *Dominicānō*; **doubtful**: does the stem take *Hierōnym-*? | the Order of Saint Jerome, given the new monastery by Manuel I | https://en.wikipedia.org/wiki/Jer%C3%B3nimos_Monastery | none (Maffei says *monachi*) |
| *Brasilicis* 34.3 | *Brasilicus* | none (stem *Brasīl-* W, item 2) → *Brasīlicīs* | the peoples of the Brazilian coast; the armada page has the Mass of 26 April 1500 said "in front of about 200 Tupiniquim" | https://en.wikipedia.org/wiki/2nd_Portuguese_India_Armada_(Cabral,_1500) | none (Maffei describes them at length, 32.3–34.18) |
| *Cocinenses* 40.49; *Cocinensi* 41.24 | *Cocinēnsēs* | none; *-ēnsis* by morphology, as L1 *Conimbricēnsem* | the people of Cochin | — | none |
| *Illyricos* 41.25 | *Illyricōs* | G (short) + ending | the two European gunfounders (*quos alii Illyricos, alii Insubres fuisse perhibent*): "João Maria (Gianmaria) and Pêro António (Pierantonio)", "probably Venetian agents … a later account identifies them as Milanese" | https://en.wikipedia.org/wiki/4th_Portuguese_India_Armada_(Gama,_1502) | none proposed; optional *Hodiē Mediolānēnsēs* on *Insubres* if Nathan wants the humanist name glossed |
| *Insubres* 41.26 | *Īnsubrēs* | G | Maffei's humanist name for the Milanese | as above | as above |
| *Vaipinensis dynasta* 43.11; *Repelinensis ager* 44.4, *dynastæ* 45.46; *Melindensi Regi* 44.33 | *Vaipinēnsis*, *Repelinēnsis*, *Melindēnsis* | none; *-ēnsis* by morphology | adjectives of places (item 2) | — | none |

## 2. Places

### 2a. Already in `places.tsv` (by id)

`olisipo` (*portus Olisiponensis* 30.13, *Olisiponem* 31.8), `septa` (*Septę vrbis* 30.37), `hesperides` (*Hesperidas*
31.5: Cabral's storm "circum eas insulas"; the armada page has it at São Nicolau, Cape Verde, which fits the row),
`bonaespei` (*Bonæ spei promontorium* 31.10), `sofala` (*Sofalæ oram* 34.51), `mosambicum` (*Mosam-bicum* 34.53–54),
`quiloa` (*Quiloam* 35.3), `melinde` (*Me-lindem* 35.4–5), `anchediva` (*Anchedi-uam* 35.6–7), `calecutum`
(*Calecutanum* 30.31, *Calecutum* 35.11), `cocinum` (*Cocini* 35.49), `cananor` (*Cananoris* 36.22), `mombaza`
(*Mombazæ* 36.50), `ceilanum` (*Ceilani rex* 39.14), `panane` (*Pananem* 41.11: *cuius ante meminimus*), `guardafu`
(*Aromata promontorio* 41.42), `zanzibar` (*Zanzibaris* 44.31). 17 rows.

Known names with no row (as in book 1): *Hispaniæ* 30.19, *Lusitaniam* 30.21, *Guineæ* 31.10, *Aequatore* 31.28,
*Europam* 31.52, *India* passim, *Africam* 36.52, *Arabici, Persici, et Indici maris* 37.31 (*Arabicum*, *Persicum*
L1), *Mesopotamiæ* 39.18 (classical; G *Mĕsŏpŏtămĭa*: unmarked).

### 2b. New places: draft rows

Columns as `places.tsv`; `first` as page.line. The rows are not appended to `places.tsv`. Latin labels: quantities
as in section 1 (*Brasīlia* W; *Peruāna* W *peruānus*; *Sēcūrus* and *Argenteus* are Latin words, marked as such;
*Gangēticus* by the Greek Γαγγητικός, η, as the Bay of Bengal page quotes it; *Erythrææ* G, short;
*Helenæ* G *Hĕlĕna*; *Edessa* G, short; the rest unmarked, no source).

```
id	latin	forms	first	modern	region	lat	lon	kind	status	source	note
bethleem	Bethleem	Bethleem Bethleemitici Bethleemitica	30.19	Jerónimos Monastery, Belém	Portugal (Lisbon)	38.6978	-9.2061	town	stated	https://en.wikipedia.org/wiki/Jer%C3%B3nimos_Monastery	The monastery (begun 6 January 1501) on the site of the Hermitage of Restelo, "dedicated to Santa Maria de Belém"; the page does not credit Henry with the hermitage (Maffei: ab Henrico principe, 30.12; item 4l). G Bethlĕĕm: unmarked. Map point: the monastery.
securus	Sēcūrus portus	Securo	31.14	Porto Seguro	Brazil (Bahia)	-16.4333	-39.0833	bay	stated	https://en.wikipedia.org/wiki/Pedro_%C3%81lvares_Cabral	Cabral "named the landing site Porto Seguro". The coordinates are the modern town's (API); whether Cabral's anchorage was at the modern town is not on the page read (unverified). Maffei: Securo nomen impositum (dative).
brasilia	Brasīlia	Brasilię Brasilia Brasiliam Brasilicis	31.24	Brazil	South America	-10	-52	region	stated	https://en.wikipedia.org/wiki/Brazil	Maffei also gives the first name, regio sanctæ Crucis (31.23); Cabral's page has "Ilha de Vera Cruz". Coordinates: the API's country point.
peruana	Peruāna prōvincia	Peruana	31.33	Peru	South America	-10	-76	region	stated	https://en.wikipedia.org/wiki/Peru	Maffei names it only as the land beyond the mountains that close Brazil to the west. Coordinates: the API's country point.
argenteus	Argenteus fl.	Argenteum	31.40	Río de la Plata	Argentina and Uruguay	-35.1	-55.7	river	inferred	https://en.wikipedia.org/wiki/R%C3%ADo_de_la_Plata	Inferred by the name: the page has Spanish "River of Silver" and a mouth "about 220 kilometres" wide; Maffei's leucarum quadraginta ostio fits (40 leagues ≈ 220 km at about 5.5 km a league: our arithmetic). No page gives Argenteus.
primae	Prīmæ īnsulæ	Primas	34.50	Primeiras Islands (Primeiras and Segundas Archipelago)	Mozambique	-17.0896	39.1209	isles	stated	https://en.wikipedia.org/wiki/Primeiras_and_Segundas_Archipelago ; https://en.wikipedia.org/wiki/2nd_Portuguese_India_Armada_(Cabral,_1500)	Maffei: Primas quas hodie vocant. Cabral's squadron reached "the islands north of Sofala" on 16 June 1500. Coordinates: Wikidata Q7243391 (the whole archipelago; the API gave none).
concanium	Concanium lītus	Concanio Canarino	35.7	Konkan and Kanara coast (the coast off Anjediva)	India	15.6	73.8	coast	stated	https://en.wikipedia.org/wiki/Konkan ; https://en.wikipedia.org/wiki/Kanara	Maffei: Concanio seu Canarino Indiæ littori (two names for one coast). The Kanara page: Uttara Kannada (Karwar) is "the southernmost part of the Konkan coast". Point: Konkan (API); Kanara is 14.8833 74.5833 (Wikidata Q3010684). Nominatives doubtful (adjectives Concanius, Canarinus?).
mangas	Mangas fl.	Mangatis	35.51	unidentified river at Cochin (the Periyar outlet?)	India			river	inferred	—	Maffei: Cochin ad ostium Mangatis fluminis. No page read names a river Mangate. A search excerpt (https://alangadpanchayat.lsgkerala.gov.in/en/node/20, unverified) has a chieftain "Mangattu Kaimal" at Alangad on the Periyar. Nominative doubtful (Mangas, Mangates?). No coordinates.
colanum	Colanum	Colani Colanum Colano	36.22	Kollam (Quilon)	India (Kerala)	8.8851	76.5914	town	stated	https://en.wikipedia.org/wiki/Kollam	Portuguese Coulão; the page dates the Portuguese trading post at Tangasseri to 1502.
conceptio	Conceptiōnis īnsula	Conceptione	37.5	Ascension Island	South Atlantic	-7.9333	-14.3667	isles	stated	https://en.wikipedia.org/wiki/Jo%C3%A3o_da_Nova ; https://en.wikipedia.org/wiki/3rd_Portuguese_India_Armada_(Nova,_1501)	Two chronicles call Nova's island "Conception Island", which the pages think an error; the Cantino map has "ilha achada e chamada Ascenssam". A footnote (item 3, item 4b).
helena	Sānctæ Helenæ īnsula	He-lenæ	37.21	Saint Helena	South Atlantic	-15.965	-5.715	isles	stated	https://en.wikipedia.org/wiki/Saint_Helena ; https://en.wikipedia.org/wiki/Jo%C3%A3o_da_Nova	Map only (no note: Maffei explains the name). Nova's discovery "commonly credited … 21 May 1502", questioned by a 2022 paper (the Nova page).
meca	Meca	Mecam	37.38	Mecca	Saudi Arabia	21.4225	39.8233	town	stated	https://en.wikipedia.org/wiki/Mecca	Map only (no note: Maffei explains it, the prophet's tomb, wrongly placed: see item 4m).
cranganor	Cranganor	Cranganorem Cranganoris Cranganore	37.45	Kodungallur (Cranganore)	India (Kerala)	10.2338	76.1946	town	stated	https://en.wikipedia.org/wiki/Kodungallur	Portuguese "Cranganor"; St Thomas tradition; burned by a Portuguese-Cochin force October 1504, the Christian quarters spared in some records (Maffei 47.44–46 agrees).
socotora	Socotora	Socotoram	37.48	Socotra	Yemen	12.51	53.92	isles	stated	https://en.wikipedia.org/wiki/Socotra	The page (first 100,000 characters) does not mention the Thomas tradition Maffei reports.
coromandel	Coromandel	Coromandelis Coromandelem Coromandelio	37.52	Coromandel Coast	India (Tamil Nadu and Andhra Pradesh)	13.3667	80.3333	coast	stated	https://en.wikipedia.org/wiki/Coromandel_Coast	Maffei: Coromandelis regnum, and Coromandelius tractus Gangetici sinus (39.21). Nominative doubtful.
meliapor	Meliapor	Meliapor Meliapore	38.5	Mylapore (Chennai)	India (Tamil Nadu)	13.0368	80.2676	town	stated	https://en.wikipedia.org/wiki/Mylapore	Portuguese "São Tomé de Meliapor" (Maffei: ab sancto Thoma denominarunt); the page dates the Portuguese occupation to 1523.
calamina	Calamina	Calamina	39.16	Calamina (St Thomas's place of martyrdom in tradition; Mylapore or St Thomas Mount?)	India			town	inferred	https://www.newadvent.org/cathen/13382b.htm	The Catholic Encyclopedia: no trace survives; identified with Mylapur or St Thomas's Mount, the author finally "an ancient town at the foot of the hill at St. Thomas's Mount". Maffei reports it as others' view (sunt qui … contendant). No coordinates. W calamīna is the mineral, not this: unmarked.
edessa	Edessa	Edessam	39.18	Edessa (Şanlıurfa)	Turkey	37.15	38.7825	town	stated	https://en.wikipedia.org/wiki/Edessa ; https://en.wikipedia.org/wiki/Mylapore	The Mylapore page: Thomas's relics "later moved to Edessa in the third century". Maffei adds Mesopotamiæ. Map only.
gangeticus	Gangēticus sinus	Gangetici	39.22	Bay of Bengal	Indian Ocean	15	88	sea	stated	https://en.wikipedia.org/wiki/Bay_of_Bengal	The page: the Romans called it "Sinus Gangeticus or Gangeticus Sinus". Map only.
erythraeae	Erythrææ faucēs	Erythræas	41.40	Bab al-Mandab Strait (the mouth of the Red Sea)	Yemen and Djibouti/Eritrea	12.5833	43.3333	strait	inferred	https://en.wikipedia.org/wiki/Bab_al-Mandab_Strait	Inferred from the sense (ad fauces Erythræas obsidendas: the patrol against Arab shipping; Sodré then sails on to the Kuria Muria). The page does not give Maffei's name.
curiamuria	Curia muria īnsula	Curiam muriam	41.41	Khuriya Muriya (Kuria Muria) Islands; the wreck at Al-Hallaniyah	Oman (Dhofar)	17.5	56.0	isles	stated	https://en.wikipedia.org/wiki/Khuriya_Muriya_Islands ; https://en.wikipedia.org/wiki/Vicente_Sodr%C3%A9	Maffei puts it haud longe ab Aromata promontorio, on the side facing north: the islands are "40 km off the southeastern coast of Oman", far from Cape Guardafui (item 4c; a footnote, item 3). Al-Hallaniyah: 17.5144 56.0247 (API). Printed as two words; one name or two?
repelinum	Repelinum	Repelini Repelinum Repelinensis	42.19	Edappally (Edapalli)	India (Kochi)	10.0254	76.3096	town	stated	https://en.wikipedia.org/wiki/5th_Portuguese_India_Armada_(Albuquerque,_1503) ; https://en.wikipedia.org/wiki/Edappally	The armada page: "Edapalli (Repelim)". Maffei's Repelini vada are the fords where Narayan fell (the 4th armada page: "the Edapalli ford"). Nominative doubtful (Repelinum or Repelinus).
vaipinum	Vaipinum	Vaipinum Vaipinensis	43.5	Vypin (Vypeen) Island	India (Kochi)	10.1024	76.2044	isles	stated	https://en.wikipedia.org/wiki/Kingdom_of_Cochin ; https://franpritchett.com/00generallinks/kerr/vol02chap06sect07.html	The raja and the Portuguese withdrew "to Vypin Island" (Kochi page); Kerr's Castanheda: "the island of Vaipi". Coordinates: Wikidata Q3139226 (the API gave none).
chirivaipinum	Chirivaipinum	Chiriuaipinum	43.31	unidentified island town near Cochin (Castanheda's Charanaipin; perhaps Cherai on Vypin?)	India (Kochi)			town	inferred	https://franpritchett.com/00generallinks/kerr/vol02chap06sect07.html	Kerr's Castanheda: an island "named Charanaipin", next to one over against Cochin, belonging to a Caymal who had gone over to the Zamorin; Kerr's footnote suggests "Chirapipil". The Cherai guess is ours: unverified. No coordinates.
cambalanum	Cambalanum	Cambalanum	43.32	Kumbalam	India (Kochi)	9.90	76.31	town	stated	https://en.wikipedia.org/wiki/5th_Portuguese_India_Armada_(Albuquerque,_1503) ; https://en.wikipedia.org/wiki/Kumbalam,_Ernakulam	The armada page: "Kumbalam (Cambalão)". Coordinates: the Kumbalam page's infobox (9°54′N 76°19′E).
brava	Brava	Brauæ	44.32	Barawa	Somalia	1.1133	44.0303	town	stated	https://en.wikipedia.org/wiki/Barawa ; https://en.wikipedia.org/wiki/5th_Portuguese_India_Armada_(Albuquerque,_1503)	The armada page: "Barawa (Brava)" nobles ransomed by Ravasco (1503); Maffei: a yearly tribute on the free city.
tanor	Tanor	Tanoris	47.47	Kingdom of Tanur (Vettathunadu)	India (Kerala)	10.97	75.87	region	stated	https://en.wikipedia.org/wiki/Kingdom_of_Tanur	Barbosa and Correa call it "Tanor"; in 1504 its ruler offered Portuguese suzerainty for help against the Zamorin. Coordinates: the page's infobox.
pandarana	Pandarana	Pandaranæ	48.5	Koyilandy (Panthalayani Kollam)	India (Kerala)	11.439	75.695	town	stated	https://en.wikipedia.org/wiki/Koyilandy ; https://en.wikipedia.org/wiki/6th_Portuguese_India_Armada_(Albergaria,_1504)	"Formerly known as Panthalayani Kollam"; the Portuguese "called it Pandarani". The battle: about 17 Arab ships (Maffei: septendecim). Coordinates: the page's infobox. Nominative doubtful (Pandarana or Pandarane).
visensis	Visēnsis	Visensis	48.17	Viseu	Portugal	40.6667	-7.9167	town	stated	https://en.wikipedia.org/wiki/Viseu ; https://en.wikipedia.org/wiki/Diogo_Ortiz_de_Vilhegas	Named only in the bishop's title. Map only, if at all.
```

## 3. Draft notes (Latin, book 1's formulas)

At the first mention, on the word that ends the name (as in book 1). Macrons: every word looked up with
`python -m pipeline latin macron` (*nauarchus* kept as book 1 has it; *theologus*, *episcopus* G short; *prōcūrātor*,
*arcī*, *annō*, *nātus* G; *præfectus* G); the modern names are unmarked. Each needs Nathan's yes. None is applied.

| Where (word) | Note | Source |
|---|---|---|
| 30.28 *Capralis* | *Lūsītānus nauarchus, circā 1467–1520.* | Cabral page: born 1467 or 1468, died "most probably" 1520 |
| 30.37 *Franciscanus* | *Lūsītānus theologus, circā 1465–1532.* | Henrique de Coimbra page |
| 31.6 *Piręus* | *Lūsītānus nauarchus.* | armada page (no dates; as *Annius* L1.12) |
| 31.19 *Lemio* | *Lūsītānus nauarchus.* | Gaspar de Lemos page (no dates) |
| 31.27 *Florentinus* | *Cosmographus, 1454–1512.* (*Cosmographus* as L1 *Bohemō*) | Vespucci page |
| 34.51 *Dia* | *Rēctē Diogo Dias: Lūsītānus nauarchus.* (the shape of L1's *Rēctē tertiī*; or *Rēctē Jācōbus*, Maffei's Latin for Diogo at 48.17: Nathan's choice) | armada page: Barros and Góis "mistakenly list Diogo Dias as 'Pêro Dias'" |
| 35.49 *Trimumparam* | *Unni Goda Varma, Cocinī rēx.* (no reign dates: the pages disagree, item 4j) | Kingdom of Cochin page; Cabral armada page |
| 37.3 *Callæcum* | *Nauarchus, circā 1460–1509.* (Maffei already gives *Callæcum*) | João da Nova page |
| 37.26 *Coelius* | *Lūsītānus nauarchus.* | Gonçalo Coelho page (no dates) |
| 40.4 *Sodreus* | *Lūsītānus nauarchus, circā 1465–1503.* | Vicente Sodré page |
| 41.45 *Blasio* | *Lūsītānus nauarchus, obiit 1503.* (the year inferred: he died "soon after" the wreck of 30 April 1503) | Vicente Sodré page; 4th armada page |
| 42.5 *Ataidio* | *Lūsītānus nauarchus, circā 1450–1504.* | Pêro de Ataíde page |
| 42.24 *Morenus* | *Lūsītānōrum prōcūrātor Cocinī, nātus circā 1463, obiit post 1557.* (*prōcūrātor* is Maffei's own word for the factors, 36.19) | eve.fcsh.unl.pt entry |
| 43.23 *Albuquercius* | *Lūsītānus nauarchus, obiit 1504.* | 5th armada page |
| 43.43 *Albuquercius* | *Lūsītānus nauarchus, circā 1453–1515.* | Afonso de Albuquerque page |
| 44.51 *Goesium* | *Lūsītānus historicus, 1502–1574.* | Damião de Góis page |
| 44.51 *Osorium* | *Lūsītānus historicus, nātus 1506 vel 1515, obiit 1580.* | Jerónimo Osório page |
| 45.16 *Patieco* | *Lūsītānus nauarchus, circā 1460–1533.* | Duarte Pacheco Pereira page |
| 47.33 *Aluarengam* | *Lūsītānus nauarchus, circā 1460–1520.* | Lopo Soares de Albergaria page |
| 48.10 *Vasconcellio* | *Lūsītānus, arcī Cocinī præfectus annō 1505.* | 6th armada page |
| 48.17 *Ortizius* (or after *Episcopus*) | *Nātus in Hispāniā circā 1457, obiit 1519.* (Maffei gives his see; only the dates are new) | Diogo Ortiz de Vilhegas page |

Two place footnotes (Maffei misnames or misplaces; `HUMAN.md` decided 11):

| Where (word) | Note | Evidence |
|---|---|---|
| 37.5 *Conceptione* | *Hodiē Ascension Island, in Ōceanō Atlanticō.* | item 4b |
| 41.41 *muriam* | *Hodiē Khuriya Muriya, ad ōram Arabiæ.* | item 4c |

**No note proposed** (book 1's reasons, `L1-notes.md` 16): *Noe*, *Thōmās*, the Magi, the Sibyl, John the Baptist,
St Bartholomew (known); *Michaēl*, *Naubeadarinus*, *Naramuinus*, *Cojesalles* (Maffei explains them);
*Sagamus*, *Pirimal*, *Rhotericus* (no source read); the peoples of 1b.

## 4. What Maffei confuses or misnames, and other discrepancies

- **a. *Petro Dia* (34.51).** The captain who came home alone was Diogo Dias. The Cabral armada page: "Barros and Góis mistakenly list Diogo Dias as 'Pêro Dias'". Maffei takes the
  chroniclers' name. A note (item 3) or Nathan's later pass.
- **b. *Conceptione* (37.5).** Maffei's island just south of the Equator, found by João da Nova, is Ascension: two
  chronicles name it Conception Island, "likely an error" (João da Nova page), the Cantino map has "Ascenssam".
  Maffei follows the chronicles. A footnote (item 3).
- **c. *Curiam muriam … haud longe ab Aromata promontorio* (41.41–42).** The Kuria Muria islands are off Oman
  (Dhofar), "40 km off the southeastern coast of Oman" (17.5° N, 56° E); Cape Guardafui (Maffei's *Aromata*,
  `places.tsv` *guardafu*) is at 11.82° N, 51.28° E, on the African side. By those coordinates the two are some
  800 km apart (our arithmetic). Maffei sets the wreck near the wrong cape. A footnote (item 3).
- **d. *ex Armenii Patriarchæ Nestoriani placitis* (39.25).** The Saint Thomas Christians page has their bishops
  sent from Persia by the patriarch of the Church of the East (Timothy I; in 1490–1504 Shemon IV sent Mar Thoma,
  Mar Yohannan, then Mar Yahballaha, Mar Dinkha, Mar Yaqov); it does not mention Armenian bishops (first 100,000
  characters read). "Armenian" looks like Maffei's (or his source's) confusion, **unverified**: no page read says
  the Portuguese called them Armenians. No note proposed until a better source is read.
- **e. *Consaluus Coelius … cum sex nauibus … amissis … quattuor* (37.26–28).** Maffei puts this at the time of
  Nova's voyage (1501–02). The Coelho page: in 1501 three caravels, of which one came home (7 Sept. 1502); in 1503
  six ships, the flagship wrecked (10 Aug.). Maffei's six ships are the 1503 voyage's; the four lost are on neither
  page. Possibly two voyages run together; **unverified**.
- **f. *Naramuinum sororis filium* (42.21–22).** The 4th armada page calls Narayan "The Raja's son". Maffei's
  nephew-heir fits Kerala's succession through the sister, but no page read says so: a discrepancy, not a
  correction. Nothing proposed.
- **g. *Henricus antistes cum sodalibus quattuor … ad classem vix euasere* (35.30–32).** The Henrique de Coimbra
  page: "five of the eight religious men with him were killed". So three came back with him, not four. Small;
  for Nathan's later pass.
- **h. Afonso de Albuquerque's return *circa finem Iulii* (45.22).** His page: "returned home in July 1504"; the
  5th armada page: Lisbon on 16 September 1504. The pages disagree; Maffei agrees with one. Nothing proposed.
- **i. Pandarani (48.8–9).** Maffei: 2,000 Muslims dead, 25 Portuguese dead, about 130 wounded. The 6th armada
  page: "some 2,000", 23 dead, about 170 wounded. Within the sources' range; nothing proposed.
- **j. Trimumpara's reign.** The Kingdom of Cochin page lists Unni Goda Varma "(?-1503)", while the 5th armada page
  has him become "ruler in his own right" in 1503 and the Battle of Cochin page has him grant Pacheco arms after
  1504. Maffei has him reign through 1505 (48.12). The note leaves the dates out.
- **k. *Sybillæ* (39.13).** Printed with y; the classical name is *Sibylla* (G). A misprint or Maffei's spelling:
  to check against the voters (Cologne, Venice, Antwerp) with the misprints, not decided here.
- **l. *ab Henrico principe ędiculam* (30.12).** The Jerónimos page names the Hermitage of Restelo, served by the
  Order of Christ (of which Henry was governor: not on the page; unverified), and does not say Henry built it.
  Not shown to be an error; nothing proposed.
- **m. *Mecam ad pseudoprophetæ sepulcrum* (37.38).** The Prophet's tomb is in Medina, not Mecca (not checked on a
  page this session: **unverified**). The Miri's pilgrims were bound for Mecca (4th armada page), so the trip is
  right and the tomb is the error, if it is one. A note only if Nathan wants one.
- **Not a name, but met on the way: 48.17.** Settled 2026-12-22 on the page: it prints *ornauitq. Regis*, the point
  the abbreviation's, so the read row is now *ornauitque Regis* (`read/L2/n0059.doubts.tsv`, line 17): the bishop is
  the subject of *exposuit ornauitque*.

## 5. Left for the words list, not here

The Brazilian plants and animals Maffei names with native words (31.53–33.22): *Copaibas*, *Zabucales*, *Caiusia
pyra*, *Ananazes*, *Antę*, *Cotias*, *Pacas*, *Tatusiæ*, *Cerigonibus* / *Cerigonum*, *Pigritiam* (Portuguese
*preguiça*, Latin word), *Tamendoas*, *Genipapi*, *mandiocam*; and *miticalium* (37.34, a weight of gold). They are
words, not people or places (`brief.md`, Words no dictionary marks).

## Counts

- **People:** 33 new (section 1b; with the saints, Noah, the Sibyl and the Magi); 10 already decided in book 1.
- **Peoples and groups:** 6 new (Hieronymites, *Brasilici*, *Cocinēnsēs*, *Illyricī*, *Īnsubrēs*, the Magi as a
  group counted once above) plus 3 place adjectives; the rest already in book 1.
- **Places:** 29 new draft rows (24 stated, 5 inferred: *argenteus*, *mangas*, *calamina*, *erythraeae*,
  *chirivaipinum*; 3 without coordinates: *mangas*, *calamina*, *chirivaipinum*); 17 already in `places.tsv`.
- **Notes drafted:** 21 for people, 2 for places (Ascension, Kuria Muria).

**Decision:** (open)
