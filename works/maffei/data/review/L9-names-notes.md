# Maffei book 9: people, places and names (proposals)

*Prepared 2026-12-24. Nothing here is applied.*

**Six decisions.** If you take every recommendation, book 9 gets **7 footnotes** and `places.tsv` gets **16 rows**. Names that books 8 and 9 share are in `L8-names-notes.md`.

**What was checked.** As for book 8: on a copy, `propose` and `check` passed with the notes alone and with the quantities, and only the words named changed. Every pair in the Apply block stands in the present draft. Pages read 2026-12-24.
**Order.** If *Tōrus* (`L8-names-notes.md` 8.1) and book 4's *Mamūdius* are applied first, the last note row reads *Tōrum*, *Rēctē Mamūdium: Tōrus jam obierat (L8.54).*

## 1. Five people

| Copy | Word | Note | Who | Source |
|---|---|---|---|---|
| L9.2#1 | *Vasæī* | *Lūsītānus, Indiæ prætor, nātus circā 1480, obiit 1534 vel 1538.* | Lopo Vaz de Sampaio, governor 1526–1529; the page leaves the year of his death open | https://pt.wikipedia.org/wiki/Lopo_Vaz_de_Sampaio |
| L9.10#1 | *Caprālium* | *Lūsītānus, posteā Indiæ prætor, nātus 1500.* | Jorge Cabral, governor 1549–1550; the page has him left as captain of Malacca by Mascarenhas | https://pt.wikipedia.org/wiki/Jorge_Cabral |
| L9.33#1 | *Carquiciānus* | *Hispānus nauarchus, obiit 1527.* | Martín Íñiguez de Carquizano | https://es.wikipedia.org/wiki/Mart%C3%ADn_%C3%8D%C3%B1iguez_de_Carquizano |
| L9.34#1 | *Menesius* | *Lūsītānus nauarchus, circā 1498–1537.* | Jorge de Menezes; a third Menesius, after Eduardus and Henricus | https://en.wikipedia.org/wiki/Jorge_de_Menezes |
| L9.50#1 | *Lupium* | *Lūsītānus historicus, circā 1500–1559.* | Fernão Lopes de Castanheda, the historian | https://en.wikipedia.org/wiki/Fern%C3%A3o_Lopes_de_Castanheda |

**Decision:**

## 2. One man under two names, and a dead king

| Copy | Word | Note | Who | Source |
|---|---|---|---|---|
| L9.52#1 | *Rafus* | *Īdem ac Xarafus (L8.30).* | Rais Sharaf, vizier of Hormuz | the text: 8.36, 8.54, 9.52 |
| L9.52#1 | *Torum* | *Rēctē Mamudium: Torus jam obierat (L8.54).* | the king of 1529 was Mamudius; Torus reigned 1514–1522 | https://en.wikipedia.org/wiki/Kingdom_of_Hormuz ; the text: 8.54–55 |

- *Rafus* is, I believe, the *Xarafus* of book 8 (Arabic *Sharaf*). Bardadinus is *Xarafī propinquus* at 8.36 and *Rafī cognātus* at 9.52, and holds Bahrain in both. No page read tells of the arrest. A respelling to *Xarafus* would also be possible; Maffei prints
  *Raf-* four times, so I recommend the note.
- *Torum*: at 8.54 Xarafus kills Torus and sets up Mamudius, who makes the peace of 8.55; at 9.52 and 9.53 Bardadinus is again at odds with Torus. Maffei's own slip.

Recommended: both.

**Apply (items 1–2):** append to `data/decisions/maffei.notes.tsv`:
```
L9.2#1	Vasæī	Lūsītānus, Indiæ prætor, nātus circā 1480, obiit 1534 vel 1538.
L9.10#1	Caprālium	Lūsītānus, posteā Indiæ prætor, nātus 1500.
L9.33#1	Carquiciānus	Hispānus nauarchus, obiit 1527.
L9.34#1	Menesius	Lūsītānus nauarchus, circā 1498–1537.
L9.50#1	Lupium	Lūsītānus historicus, circā 1500–1559.
L9.52#1	Rafus	Īdem ac Xarafus (L8.30).
L9.52#1	Torum	Rēctē Mamudium: Torus jam obierat (L8.54).
```

**Decision:**

## 3. No note

- **Petrus Mascareniās, the chief figure of the book: no safe dates.** A Petrus Mascarenia is named at 5.38 (if that is the same man); book 5's list left the question to this one. The English page "Pedro Mascarenhas" (1480–1555, https://en.wikipedia.org/wiki/Pedro_Mascarenhas) is about the viceroy of 1554–1555
  and says nothing of Malacca, Bintan or this quarrel; the Portuguese list of the name gives that viceroy circa 1484–1555 and no other man of the time. Whether they are one man was not settled.
- **No page with dates found:** Mexiās (Afonso Mexia; Maffei gives his office), Vascus and João Dēza, Eduardus Cœlius, Franciscus Serrānus Eborēnsis (not the Serrão of the Moluccas), Franciscus Sala, Garziās Hēnrīcus, Vascus Laurentius,
  Dīdacus Mesquita, Simōn Menesius, Simōn Acunia, Hector Silveria, António de Miranda, Fernandus *Turriānus* (Hernando de la Torre, chosen after Carquizano in 1527: `es` "Expedición de García Jofre de Loaísa"; the Spanish page of that name is another man).
- **Maffei explains them, or they are titles:** *Halī* (Ali Shah), *Laqueximena*, *Sanaia*, *Tanadar*, *Arel*, *Cutiales*, *Chinacutiales*. **Named earlier:** Nuno da Cunha (3.36), Magellan (8.1), Almansor (5.34), Aroezius (8.60).

Recommended: no note on any.

**Decision:**

## 4. The places

Index only. The forms carry the marks of item 5.

| Latin | First | Today | Status |
|---|---|---|---|
| *Bacanor* | L9.3 | Barkur | inferred |
| *Pulopuar īnsula* | L9.10 | unidentified island on the way from Malacca to India | uncertain |
| *Ugentāna* | L9.19 | Johor | inferred |
| *Sunda* | L9.21 | Sunda Kelapa (Jakarta) | inferred |
| *Tolocum* | L9.41 | Toluko (Fort Tolukko), Ternate | inferred |
| *Longum* | L9.43 | unidentified town near Malacca | uncertain |
| *Catua* | L9.45 | Chettuva | stated |
| *Termapatanum* | L9.45 | Dharmadom (Dharmapattanam) | stated |
| *Porca* | L9.46 | Purakkad | inferred |
| *Bombaīnum* | L9.48 | Mumbai (Bombay harbour) | stated |
| *Maīnus fl.* | L9.48 | Mahim Creek | inferred |
| *Nagotane* | L9.49 | Nagothane | stated |
| *Tānaha* | L9.49 | Thane | stated |
| *Bazaīnum* | L9.49 | Vasai (Bassein) | stated |
| *Ciāles fl.* | L9.59 | Chaliyar (at Chaliyam, Portuguese Chale) | inferred |
| *Fōrmōsus mōns* | L9.59 | not identified (Mount Deli?) | uncertain |

**Apply:** append to `data/places.tsv`:
```
bacanor	Bacanor	Bacanōris	L9.3	Barkur	India (Karnataka)	13.4668	74.7498	river	inferred	https://en.wikipedia.org/wiki/Barkur	A river and a town of one name. The page does not give the Portuguese name Bacanor: the identification is from general knowledge.
pulopuar	Pulopuar īnsula	Pulopuarem	L9.10	unidentified island on the way from Malacca to India	Malaysia or Indonesia			isles	uncertain		Malay pulau is island (unverified). No page read names it.
ugentana	Ugentāna	Ugentānam	L9.19	Johor	Malaysia	1.4794	103.7264	region	inferred	https://en.wikipedia.org/wiki/Johor_Sultanate	Malay Ujong Tanah for Johor is from general knowledge; the page does not have it. The coordinates are the page's for the sultanate.
sunda	Sunda	Sunda Sundam Sundæ	L9.21	Sunda Kelapa (Jakarta)	Indonesia (Java)	-6.1239	106.8086	town	inferred	https://en.wikipedia.org/wiki/Sunda_Kelapa	The page: the main port of the Sunda Kingdom. Maffei calls Sunda a town.
tolocum	Tolocum	Tolocum	L9.41	Toluko (Fort Tolukko), Ternate	Indonesia	0.8139	127.3881	town	inferred	https://en.wikipedia.org/wiki/Fort_Tolukko	Inferred by the name; Maffei has a village four miles from the town.
longum	Longum	Longum	L9.43	unidentified town near Malacca	Malaysia or Indonesia			town	uncertain		
catua	Catua	Catuæ Catuam	L9.45	Chettuva	India (Kerala)	10.5583	76.0347	river	stated	https://en.wikipedia.org/wiki/Chettuva	The page: Portuguese Chatuá. A river (9.45) and a village (9.46).
termapatanum	Termapatanum	Termapatanum	L9.45	Dharmadom (Dharmapattanam)	India (Kerala)	11.7935	75.4709	town	stated	https://en.wikipedia.org/wiki/Dharmadom	Maffei has the battle in sight of Cananor, which fits.
porca	Porca	Porcam	L9.46	Purakkad	India (Kerala)			town	inferred	https://en.wikipedia.org/wiki/Purakkad	The page does not give the Portuguese name Porca. No coordinates read.
bombainum	Bombaīnum	Bombaīnum	L9.48	Mumbai (Bombay harbour)	India (Maharashtra)	19.0761	72.8775	bay	stated	https://en.wikipedia.org/wiki/Mumbai ; https://en.wikipedia.org/wiki/Gujarati%E2%80%93Portuguese_conflicts	The coordinates are the city's.
mainus	Maīnus fl.	Maīnī Maīnum Maīnō	L9.48	Mahim Creek	India (Mumbai)	19.035	72.84	river	inferred	https://en.wikipedia.org/wiki/Mahim ; https://en.wikipedia.org/wiki/Mahim_Bay	Inferred by the name. The page on the conflicts puts the defeat in the Nagothana river.
nagotane	Nagotane	Nagotanem	L9.49	Nagothane	India (Maharashtra)	18.53	73.13	river	stated	https://en.wikipedia.org/wiki/Nagothane	A river at 9.56.
tanaha	Tānaha	Tānaham	L9.49	Thane	India (Maharashtra)	19.1972	72.9722	town	stated	https://en.wikipedia.org/wiki/Thane	
bazainum	Bazaīnum	Bazaīnum	L9.49	Vasai (Bassein)	India (Maharashtra)	19.47	72.8	town	stated	https://en.wikipedia.org/wiki/Vasai	
ciales	Ciāles fl.	Ciāles	L9.59	Chaliyar (at Chaliyam, Portuguese Chale)	India (Kerala)	11.16	75.8	river	inferred	https://en.wikipedia.org/wiki/Chaliyar ; https://en.wikipedia.org/wiki/Chaliyam	Nominative doubtful. Book 11 has the town, Cialis (11.10).
formosus	Fōrmōsus mōns	Fōrmōsō	L9.59	not identified (Mount Deli?)	India (Kerala)			mountains	uncertain		Mount Deli is a guess.
```

*Maquiēnum*, *Baciānum* and *Celebes* are in book 8's list; *Mombāza*, *Melinde*, *Colānum*, *Cananor* and *Banda* have rows. The kingdom of Pahang (*Panēnsis*) comes first at 5.5. Java has its row in book 4's list.

**Decision:**

## 5. Quantities no source marks

As `L8-names-notes.md` 6, which has the names shared with book 8 (*Magalianes*, *Bardadinus*, *Maquienum*, *Bacianum*, *Torus*) and says which are in other books' lists.

| Name | Copies | Proposed | Step | Evidence | Confidence |
|---|---:|---|---|---|---|
| *Tanaha*, *Tanahensis* | 2 | *Tānaha*, *Tānahēnsis* | 1 | W "Thane": Marathi [ˈʈʰaːɳeː] | high |
| *Mainus* | 3 | *Maīnus* | 1 | W "Mahim": [maːˈɦiːm] with a long *i* | medium |
| *Ciales* | 1 | *Ciāles* | 1 | W "Chaliyar": Malayalam [tʃaːlijaːr] | medium |
| *Bacanor* | 1 | *Bacanōris* | 2 | as the approved *Cananōris*, *Cranganōris* | medium |
| *Mexias* | 10 | *Mexīās*, *Mexīam* | 3 | Portuguese *Mexia*, stressed on the *i* by its spelling; as the approved *Cotīās* | high |
| *Deza* | 5 | *Dēza* | 3 | Portuguese *Deça* or *de Eça*, by its spelling; as the approved *Sōsa* | medium |
| *Bazainum* | 2 | *Bazaīnum* | 3 | W "Vasai": Portuguese *Baçaim*; as the approved *Copaīb-* | medium |
| *Bombainum* | 1 | *Bombaīnum* | 3 | Portuguese *Bombaim* (unverified), same ending | medium |

**Apply:** append to `data/rules/macrons.tsv` (`stem form approved`, note *names rule, accepted for book 9 (L9-names-notes.md 5)*): `tanah tānah`, `bacanor bacanōr`, `mexi mexī`, `dez dēz`, `bazain bazaīn`, `bombain bombaīn`;
in `data/decisions/maffei.forms.tsv`, set or append: `L9.48#1 maini Maīnī`; `L9.49#1 mainum Maīnum`; `L9.49#1 maino Maīnō`; `L9.59#1 ciales Ciāles`.

In books 10 and 11 these change *Bombainum*, *Tanahēns-*, *Bazain-* and *Deza* only. Book 10's list has the same two rows `bazain` and `bombain`: add them once.

**Left unmarked.** *Termapatanum* (Malayalam *paṭṭanam*, short; unverified), *Cutiales* (Arabic *ʿAlī*, short *a*; unverified), *Laqueximena* (Malay *laksamana*). Stress before the penult, or a closed penult: *Mascareniās*, *Sunda*, *Porca*, *Vasæus*.
No evidence read: *Sala* (Portuguese *Sá*), *Catua*, *Nagotane*, *Tolocum*, *Pulopuar*, *Sanaia*, *Arel*, *Tanadar*, *Mesquita*, *Botellius*. Common nouns: *catur*, *calaluz*, *balancum*, *caracora*.

**Decision:**

## 6. Questions

1. ***Gangēticus sinus* or *Gangeticus*?** 9.22 and 4.35 have *Gangēticum*, settled 2.26 *Gangeticī*. The tool gives *Gangēticus* from Macronizer; Wiktionary has it unmarked, and Gaffiot did not answer. Greek Γαγγητικός has the long vowel (unverified). Recommended: *Gangēticī* in 2.26, and in the row `gangeticus` of `places.tsv`.
   **Apply:** in `text/L2.xml`, `Gangeticī` → `Gangēticī`, and its forms row if it has one; in `places.tsv`, row `gangeticus`, `Gangeticus` → `Gangēticus`, `Gangeticī` → `Gangēticī`.
2. ***Bactiānō* and *Baciānō*** (9.31, 32): `L8-names-notes.md` 7.3.
3. **The Spanish fleet** (9.33). Maffei: five ships from Seville, led by survivors of Magellan's voyage. The pages: seven ships from La Coruña in July 1525, under García Jofre de Loaísa, with Elcano (https://en.wikipedia.org/wiki/Lo%C3%A1%C3%ADsa_expedition). Recommended: no note, as it is not a name; to mention in the front matter if Maffei's errors are listed there.
4. ***Alodīnus* dies at *Ugentāna*, "as his father Mamudius once did"** (9.19): `L8-names-notes.md` 8.2. The siege itself agrees with the page, which gives it to Mahmud.
5. ***Cutiales*** (9.45), admiral of Calicut, may be the Kutty Ahmed Ali whom https://en.wikipedia.org/wiki/Kunjali_Marakkar calls the first Kunjali Marakkar. Not secure. *Chinacutiales* (9.43) is another man. Recommended: no note.
6. **The river of the battle** (9.48–49). Maffei has the fight off Bombay with the *Mainus* blocked, and a few ships fleeing to *Nagotane*; https://en.wikipedia.org/wiki/Gujarati%E2%80%93Portuguese_conflicts has the defeat "within the Nagothana river". The row `mainus` rests on the name alone.

**Decision:**
