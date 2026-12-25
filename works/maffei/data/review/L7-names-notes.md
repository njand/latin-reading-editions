# Maffei book 7: people, places, notes and quantities of names (proposals)

*Drafted 2026-12-24. Nothing here is applied.* W = the English Wikipedia article named, "pt" the Portuguese one; the pages cited were read through the public API 2026-12-24 (mostly their
openings; coordinates from the same source). "The tool" is `python -m pipeline latin macron`. What no page read shows is marked *unverified*.

**Four decisions.** If you take every recommendation, book 7 gets **12 footnotes**, `places.tsv` gets **23 rows**, and **18 names and words** get marks.

**What was checked.** On a copy of the repository the places and notes were added first: `propose` and `check` passed and, with the notes taken out, the draft was the same.
With the quantities added (and the notes' words changed with them) only the copies of item 2 and *Gateīs* changed, and the tests passed.

**Order.** Apply the quantities (item 2) last, or change the words with them: a note's `word` must be the draft's. The words of item 1 that item 2 would change are *Selymō* → *Selȳmō*, *Paracates* → *Paracātēs*, *Crisnaraō* → *Crisnarāō*, *Corream* → *Corrēam*.

## 1. People

| Copy | Word | Note | Who | Source |
|---|---|---|---|---|
| L7.3#1 | *Solimānus* | *Vulgō Selman Reis, obiit 1528.* | Selman Reis of Lesbos, corsair and admiral, assassinated in September 1528 | https://en.wikipedia.org/wiki/Selman_Reis |
| L7.5#1 | *Selymō* | *Turcārum rēx 1512–1520.* | Selim I | https://en.wikipedia.org/wiki/Selim_I |
| L7.7#1 | *Paracates* | *Barakat II, Mecæ prīnceps, obiit 1525.* | Barakat II, sharif of Mecca, who went over to Selim in 1517 | https://en.wikipedia.org/wiki/Abu_Numayy_II ; https://en.wikipedia.org/wiki/Hashemites |
| L7.7#2 | *Solimānō* | *Turcārum rēx 1520–1566.* | Suleiman I, Selim's son | https://en.wikipedia.org/wiki/Suleiman_the_Magnificent |
| L7.19#1 | *Crisnaraō* | *Narsingæ rēx 1509–1529.* | Krishnadevaraya of Vijayanagara | https://en.wikipedia.org/wiki/Krishnadevaraya |
| L7.21#1 | *Perestrellius* | *Lūsītānus nauarchus, flōruit 1514–1517.* | Rafael Perestrello, who reached China in 1516 | https://en.wikipedia.org/wiki/Rafael_Perestrello |
| L7.26#1 | *Cœlius* | *Lūsītānus nauarchus, nātus circā 1485, obiit 1553 vel 1554.* | Duarte Coelho, "ambassador to Siam", later lord of Pernambuco | https://en.wikipedia.org/wiki/Duarte_Coelho ; https://pt.wikipedia.org/wiki/Duarte_Coelho |
| L7.36#1 | *Corream* | *Lūsītānus nauarchus, circā 1487–1566.* | António Correia, who took Bahrain in 1521 | https://en.wikipedia.org/wiki/Ant%C3%B3nio_Correia_(admiral) |
| L7.42#1 | *Sala* | *Garcia de Sá, posteā Indiæ gubernātor, circā 1486–1549.* | Garcia de Sá, at Malacca 1519–1520, governor of India 1548–1549 | https://pt.wikipedia.org/wiki/Garcia_de_S%C3%A1 |
| L7.57#1 | *Galvānī* | *Lūsītānus historicus et lēgātus, obiit 1517.* | Duarte Galvão, died on Kamaran, 9 June 1517 | https://en.wikipedia.org/wiki/Duarte_Galv%C3%A3o ; https://pt.wikipedia.org/wiki/Duarte_Galv%C3%A3o |
| L7.62#1 | *Alvarus* | *Lūsītānus sacerdōs, nātus circā 1465, obiit inter 1536 et 1541.* | Francisco Álvares, who wrote on Ethiopia | https://en.wikipedia.org/wiki/Francisco_%C3%81lvares |
| L7.69#1 | *Brittō* | *Lūsītānus nauarchus, obiit 1521: alius ab eō, quī L7.23 obiit.* | the Jorge de Brito killed at Aceh in 1521 (7.72), not the captain of Malacca who dies in 7.23 | https://en.wikipedia.org/wiki/Battle_of_Aceh_(1521) |

- *Solimānus* and *Solimānō*: two men stand under one name in 7.7, so both notes are useful.
- *Paracates*: Maffei's *Mecānæ præsul ædis*. W has Barakat ruling with his young son Abu Numayy and dying in 1525.
- *Perestrellius*: the page dates him "fl. 1514 – c. 1517".
- *Cœlius*: the pages differ on his death (about 1553; 7 August 1554). He is not the Nicolaus Cœlius of 1.55.
- *Corream*: the page does not mention his treaty in Pegu. That he is the same man rests on the name and the date. The later Antonius Correa of 8.29–35 should be this man and needs no second note.
- *Galvānī*: the birth is left out, because the pages disagree (1435/1440; 1446).
- *Brittō*: that the two are different is clear from Maffei himself. The page has the second leading the fleet and being killed.

**Apply:** append to `data/decisions/maffei.notes.tsv`:
```
L7.3#1	Solimānus	Vulgō Selman Reis, obiit 1528.
L7.5#1	Selymō	Turcārum rēx 1512–1520.
L7.7#1	Paracates	Barakat II, Mecæ prīnceps, obiit 1525.
L7.7#2	Solimānō	Turcārum rēx 1520–1566.
L7.19#1	Crisnaraō	Narsingæ rēx 1509–1529.
L7.21#1	Perestrellius	Lūsītānus nauarchus, flōruit 1514–1517.
L7.26#1	Cœlius	Lūsītānus nauarchus, nātus circā 1485, obiit 1553 vel 1554.
L7.36#1	Corream	Lūsītānus nauarchus, circā 1487–1566.
L7.42#1	Sala	Garcia de Sá, posteā Indiæ gubernātor, circā 1486–1549.
L7.57#1	Galvānī	Lūsītānus historicus et lēgātus, obiit 1517.
L7.62#1	Alvarus	Lūsītānus sacerdōs, nātus circā 1465, obiit inter 1536 et 1541.
L7.69#1	Brittō	Lūsītānus nauarchus, obiit 1521: alius ab eō, quī L7.23 obiit.
```

**Decision:** (open)

## 2. Quantities of names no source marks

The rule is root `HUMAN.md` decided 18: (1) the source language's own length; (2) Latin tendencies; (3) modern stress on the Latin penult; else unmarked. The tool knows none of these forms, except *Avalites* (Gaffiot *Avalĭtes*). "Later" counts
the copies in books 8–11. No row touches books 1–3. *Camarānum* and *Bintānum* are in book 5's list (`L5-names-notes.md`).

| Name | Copies in 7 | Later | Proposed | Step | Evidence | Confidence |
|---|---:|---:|---|---|---|---|
| *Selymus* | 5 | 0 | *Selȳmus* | 1 | Arabic *salīm* (Wiktionary سليم) | high |
| *Paracates* | 1 | 0 | *Paracātēs* | 1 | Arabic *barakāt* (Wiktionary بركات; W "Abu Numayy II": *Barakāt*); the ending as *Fartacēs* | high |
| *Zebitum* | 1 | 5 | *Zebītum* | 1 | W "Zabid": زَبِيد, *Zabīd* | high |
| *Ceilifum*, *Ceilifānī* | 2 | 0 | *Ceilīfum*, *Ceilīfānī* | 1 | W "As-Salif": *aṣ-Ṣalīf*, if that is the place (item 3) | medium |
| *Molana* | 3 | 0 | *Molāna* | 1 | W "Mawlānā" | high |
| *Crisnaraus* | 8 | 0 | *Crisnarāus* | 1 | Hindi *rāy*, Prakrit *rāya* "king" (Wiktionary राय) | high |
| *Raciolum* | 4 | 5 | *Rāciōlum* | 1 | W "Raichur": *Rāyachūru*, with *ū* as Maffei's *o* | medium |
| *Arquicum* | 5 | 1 | *Arquīcum* | 1, 3 | W "Hergigo": حرقيقو, written with the letter for a long *i*; Portuguese *Arquico*, by its spelling | medium |
| *Ancostan* | 11 | 0 | *Ancostān, -ānis* | 1 | if the end is *khān* (Wiktionary Khan: Persian *xān*), as in *Idalcān* | medium |
| *Avalites* | 1 | 0 | *Avalitēs* | — | Gaffiot's stem; the Greek nominative in *-ēs*, which Gaffiot leaves unmarked | medium |
| *Cambojanam* | 1 | 0 | *Cambojānam* | 2 | *-ānus*, as the accepted *Cambajānus* | high |
| *Martabanum* | 2 | 0 | *Martabānum* | 2, 3 | *-ānum*, as *Ceilānum*; Portuguese *Martabão*, by its spelling | medium |
| *Arvanō* | 2 | 0 (8 has *Arvān-*) | *Arvānō* | 2 | *-ānus*: "of Aru" (item 3). Book 8 already has *Arvānō, Arvānum* | medium |
| *Correa* | 7 | 11 | *Corrēa* | 3 | Portuguese *Correia*, by its spelling. Unmarked, the Latin stress would fall on the first syllable | medium |
| *Calacinum* | 1 | 0 | *Calacīnum* | 2 | *-īnum* | low |
| *Sudamicinus* | 3 | 0 | *Sudamicīnus* | 2 | *-īnus*, as *Zufolarīnus*, *Jacaparīnus* | low |
| *Samibeleganus* | 3 | 0 | *Samibelegānus* | 2 | *-ānus* | low |
| *caravela* | 1 | 0 | *caravēla* | 3 | Portuguese *caravela*, by its spelling; a common noun, as *mandiōca* | medium |

One slip against settled book 1: *Gateīs* (7.66) should be *Gāteīs*, as *Gātis, Gātem* (1.64) and the row *Gātæ* in `places.tsv`.

**Left unmarked.** Short in the source, or no evidence: *Gidda*, *Elach*, *Zeila*, *Ponda*, *Hudia*, *Patanīs*, *Panis*, *Muaris*, *Pegu*, *Triglypton*, *Ciribiges*, *Lacsamana*, *Ninacunapanī*, *Geinal*, *Cides Mercar*, *Comus*, *Appa*,
*Ginī*, *Concanum*, *Matuam*, *Meten*, *Mazua*, *Barnagazius*, *Amirasen*, *Acenus* (question 1), *Tengam*, *Narlemve*. Penult closed, a diphthong, or before a vowel: *Calderia*, *Silveria*, *Saldania*, *Andradius*, *Menesius*, *Azevedius*, *Gometius*,
*Perestrellius*, *Mellus*, *Carvallius*, *Gramaxius*, *Jusartes*, *Sequeria*. *Hocenus*, *Mammalucī*, *Machiadus*, *Mamudius* and *Dabulum* are in book 4's list. *Mīranda* and *Līma* have their marks from Latin words spelled alike (*mīrandus*, *līma*), not from the
surnames; Portuguese stress agrees for *Līma*, so I would leave both.

**Apply:** append to `data/rules/macrons.tsv`:
```
selym	selȳm	approved	names rule, accepted for book 7 (L7-names-notes.md)
paracat	paracāt	approved	names rule, accepted for book 7 (L7-names-notes.md)
zebit	zebīt	approved	names rule, accepted for book 7 (L7-names-notes.md)
ceilif	ceilīf	approved	names rule, accepted for book 7 (L7-names-notes.md)
molan	molān	approved	names rule, accepted for book 7 (L7-names-notes.md)
crisnara	crisnarā	approved	names rule, accepted for book 7 (L7-names-notes.md)
raciol	rāciōl	approved	names rule, accepted for book 7 (L7-names-notes.md)
arquic	arquīc	approved	names rule, accepted for book 7 (L7-names-notes.md)
ancostan	ancostān	approved	names rule, accepted for book 7 (L7-names-notes.md)
camboian	cambojān	approved	names rule, accepted for book 7 (L7-names-notes.md)
martaban	martabān	approved	names rule, accepted for book 7 (L7-names-notes.md)
arvan	arvān	approved	names rule, accepted for book 7 (L7-names-notes.md)
correa	corrēa	approved	names rule, accepted for book 7 (L7-names-notes.md)
correæ	corrēæ	approved	the row correa does not catch Correæ (L7-names-notes.md)
calacin	calacīn	approved	names rule, accepted for book 7 (L7-names-notes.md)
sudamicin	sudamicīn	approved	names rule, accepted for book 7 (L7-names-notes.md)
samibelegan	samibelegān	approved	names rule, accepted for book 7 (L7-names-notes.md)
caravel	caravēl	approved	names rule, accepted for book 7 (L7-names-notes.md)
```
and append or set in `data/decisions/maffei.forms.tsv`: `L7.7#1 paracates Paracātēs`; `L7.12#1 avalites Avalitēs`; `L7.66#1 gateis Gāteīs`.

**Decision:** (open)

## 3. The places

Index only; no footnotes (`works/maffei/HUMAN.md` decided 11). "Inferred" is my identification, not the source's; "uncertain" is a guess or nothing. The forms are given as item 2 would mark them.

| Latin | First | Today | Status |
|---|---|---|---|
| *Gidda* | L7.1 | Jeddah | stated |
| *Mitylēnæ* | L7.3 | Mytilene (Lesbos) | stated |
| *Elach* | L7.4 | Lahej? | inferred |
| *Zebītum* | L7.5 | Zabid | stated |
| *Ceilīfum* | L7.11 | As-Salif, facing Kamaran | inferred |
| *Avalitēs seu Zeila* | L7.12 | Zeila | stated |
| *Ponda* | L7.14 | Ponda | stated |
| *Hudia* | L7.26 | Ayutthaya | inferred |
| *Patanī* | L7.27 | Patani (Pattani) | stated |
| *Pāgus seu Pagodes* | L7.29 | Pago, on the Muar river (Pagoh?) | inferred |
| *Columbānum* | L7.30 | Colombo | inferred |
| *Martabānum* | L7.36 | Mottama (Martaban) | stated |
| *Triglypton* | L7.36 | ancient city of Burma; site not settled | uncertain |
| *Jacaparīnum flūmen* | L7.43 | unidentified river near Pasai | uncertain |
| *Calacīnum* | L7.51 | Kelshi? | inferred |
| *Matua* | L7.53 | unidentified village near Kilwa | uncertain |
| *Meten* | L7.55 | Maydh (Mette)? | inferred |
| *Āra seu Dīvī Antōniī saxa* | L7.56 | unidentified reef near Aden | uncertain |
| *Mazua* | L7.58 | Massawa | stated |
| *Arquīcum* | L7.58 | Hergigo (Arkiko) | stated |
| *Vīsiōnis ædēs* | L7.59 | Debre Bizen monastery? | inferred |
| *Rāciōlum* | L7.63 | Raichur | stated |
| *Acenum* | L7.42 | Aceh (Banda Aceh) | stated |

- Named first in books 4–5, so their rows belong there: *Camarānum* (5.40), *Muar* (5.28), *Pan* (Pahang, 5.13), *Bintānum* (5.15), *Pacēnum* (5.3), *Benestarīnum* (5.18). *Camboja* is in `L6-names-notes.md`.
- Rows that exist and could take a form from here: `pegusia` (*Pegu*, the kingdom and its city, 7.36), `concanium` (*Concanum*, 7.66), `gatae` (*Gāteīs*, 7.66), `maldivae` (*Māldīva*, the chief island, 7.50: Malé by the sense, unverified).
- *Arvānus* (7.71) names a king, whose country is Aru by the story (W "Acehnese conquest of Pasai" has the king of Aru as the Portuguese ally); a row can wait for book 8.

**Apply:** append to `data/places.tsv`:
```
gidda	Gidda	Gidda Giddæ Giddam Giddā	L7.1	Jeddah	Saudi Arabia	21.5433	39.1728	town	stated	https://en.wikipedia.org/wiki/Jeddah	
mitylenae	Mitylēnæ	Mitylēnæus	L7.3	Mytilene (Lesbos)	Greece	39.1036	26.5547	town	stated	https://en.wikipedia.org/wiki/Mytilene ; https://en.wikipedia.org/wiki/Selman_Reis	Named only in the adjective; the article on the man has the island, Lesbos.
elach	Elach	Elach	L7.4	Lahej?	Yemen	13.05	44.8833	town	inferred	https://en.wikipedia.org/wiki/Lahej	By the name and the nearness to Aden. Maffei makes it the capital of the king of Aden, which the article does not say.
zebitum	Zebītum	Zebītum Zebītō Zebītānō Zebītānīs	L7.5	Zabid	Yemen	14.2	43.3167	town	stated	https://en.wikipedia.org/wiki/Zabid	
ceilifum	Ceilīfum	Ceilīfō Ceilīfānōrum	L7.11	As-Salif	Yemen	15.3108	42.6731	town	inferred	https://en.wikipedia.org/wiki/As-Salif	By the name and the place: a village on the coast facing Kamaran.
avalites	Avalitēs seu Zeila	Avalitēs Zeila Zeilānā Zeilānī Zeilānō Zeilānum Zeilānus	L7.12	Zeila	Somalia (Somaliland)	11.3539	43.4731	town	stated	https://en.wikipedia.org/wiki/Zeila	Maffei gives both names; most modern scholars also identify Avalites with Zeila.
ponda	Ponda	Ponda Pondam	L7.14	Ponda	India	15.4028	74.0078	town	stated	https://en.wikipedia.org/wiki/Ponda,_Goa	
hudia	Hudia	Hudiam Hudiā	L7.26	Ayutthaya	Thailand	14.3478	100.5606	town	inferred	https://en.wikipedia.org/wiki/Phra_Nakhon_Si_Ayutthaya_(city)	Maffei: the capital of the kingdom of Siam.
patani	Patanī	Patanīs	L7.27	Patani (Pattani)	Thailand	6.8678	101.25	region	stated	https://en.wikipedia.org/wiki/Patani_Kingdom ; https://en.wikipedia.org/wiki/Pattani_province	Named by the people. The coordinates are the modern province's.
pagus	Pāgus seu Pagodes	Pāgum Pāgō Pagodem	L7.29	Pago, on the Muar river (Pagoh?)	Malaysia	2.15	102.7667	town	inferred	https://en.wikipedia.org/wiki/Battle_of_Pago ; https://en.wikipedia.org/wiki/Pagoh	The article on the battle has Pago; that it is modern Pagoh is by the name and the river.
columbanum	Columbānum	Columbānī Columbānam Columbānus Columbānum	L7.30	Colombo	Sri Lanka	6.9344	79.8428	town	inferred	https://en.wikipedia.org/wiki/Colombo	Named only by its king and coast.
martabanum	Martabānum	Martabānum	L7.36	Mottama (Martaban)	Myanmar	16.53	97.6022	town	stated	https://en.wikipedia.org/wiki/Mottama	
triglypton	Triglypton	Triglypton	L7.36	ancient city beyond the Ganges; site not settled	Myanmar?			town	uncertain		Maffei: thought by some to have been the old capital of Pegu.
jacaparinum	Jacaparīnum fl.	Jacaparīnī	L7.43	unidentified river near Pasai	Indonesia			river	uncertain		Four miles from the port of Pasai.
calacinum	Calacīnum	Calacīnum	L7.51	Kelshi?	India			town	inferred	https://en.wikipedia.org/wiki/Kelashi	By the name: a seaside village in the same district as Dabhol. The article read gives no coordinates.
matua	Matua	Matuam	L7.53	unidentified village near Kilwa and Mombasa	Tanzania or Kenya			town	uncertain		Nominative not printed.
meten	Meten	Meten	L7.55	Maydh (Mette)?	Somalia (Somaliland)	11.005	47.11	town	inferred	https://en.wikipedia.org/wiki/Maydh	By the name (the article has the spelling Mette) and the course from Cape Guardafui to the strait.
ara	Āra seu Dīvī Antōniī saxa	Āram	L7.56	unidentified reef near Aden	Yemen			coast	uncertain		Where Sequeira's flagship, the Sanctus Antonius, was wrecked in 1520.
mazua	Mazua	Mazua	L7.58	Massawa	Eritrea	15.6092	39.4453	isles	stated	https://en.wikipedia.org/wiki/Massawa ; https://pt.wikipedia.org/wiki/Ma%C3%A7u%C3%A1	Maffei makes it the ancient Ptolemāis ferārum, whose site is unidentified (https://en.wikipedia.org/wiki/Ptolemais_Theron).
arquicum	Arquīcum	Arquīcō Arquīcī Arquīcānō Arquīcum	L7.58	Hergigo (Arkiko)	Eritrea			town	stated	https://en.wikipedia.org/wiki/Hergigo	The article read gives no coordinates; on the mainland across from Massawa.
visio	Vīsiōnis ædēs	Vīsiōnis	L7.59	Debre Bizen monastery?	Eritrea	15.3333	39.0833	town	inferred	https://en.wikipedia.org/wiki/Debre_Bizen	By the nearness to Massawa and the sound of Bizen, taken for "vision": a guess that no page read confirms.
raciolum	Rāciōlum	Rāciōlum Rāciōlānīs Rāciōlāna	L7.63	Raichur	India	16.2	77.37	town	stated	https://en.wikipedia.org/wiki/Raichur ; https://en.wikipedia.org/wiki/Battle_of_Raichur	
acenum	Acenum	Acenus Acenum Acena	L7.42	Aceh (Banda Aceh)	Indonesia	5.55	95.3175	town	stated	https://en.wikipedia.org/wiki/Battle_of_Aceh_(1521) ; https://en.wikipedia.org/wiki/Banda_Aceh	The king (Acenus) is named in 7.42, the town in 7.72. Whether the Acenī of 4.37 are the same is open (L4-names-notes.md).
```

**Decision:** (open)

## 4. No note

- *Named in an earlier book, so any note belongs there:* Campson, Lupus Soarius, Georgius Albuquercius (5.48), Hocenus and Sequeria (4), Mamudius, Machiadus, Zufolarinus, Paulus Jovius (4), Amirianus, Alodinus, Fernandus Andradius, Patalinus, Lacsamana, Abdala (5).
  Also David, Helena and Matthæus (5.26): David is Lebna Dengel, emperor of Ethiopia 1508–1540 (https://en.wikipedia.org/wiki/Lebna_Dengel), with a note proposed in book 5's list.
- *No page with dates found, or only pages on another man of the name:* Alexius Menesius, Rhotericus Lima, Antonius Saldania and Joannes Silveria (pages without dates), Georgius Brittus of Malacca (7.22), Antonius Miranda Azevedius.
- *Not looked up:* the lesser men (Calderia, Joannes Gometius, Nonnius Vasæus Pereria, Antonius and Verissimus Patiecus, Christophorus Sosa, Eduardus and Rhotericus Mellus, Antonius Passanius, Melchior Carvallius, the five in the boat of 7.43, Petrus Vasæus, Rhotericus Jusartes).
- *Maffei explains them:* the *Baduīnī*, *Barnagazius*, *Raulinus*, *Samibeleganus*, *Molana*, Cides Mercar, *cocum*, *cairum*, *caravela*. Strabo (7.48) is known.

**Decision:** (open)

## 5. Questions

1. ***Acenus* or *Acēnus*.** You accepted *Pacēnus* on the suffix *-ēnus*, and book 4's list proposes *Miracēnus* on the same ground but leaves *Acenōrum* unmarked. The names are parallel. Recommended: mark it, with one row `acen acēn` in `macrons.tsv`
   (7.42 twice, 7.72 twice, 4.37, 8.67), and the forms of the `acenum` row above with it.
2. **What became of Solimanus (7.7).** Maffei has him reconciled with Selim and made governor of Cairo by Suleiman. W "Selman Reis" has him sent to Istanbul and imprisoned until 1520, then an Ottoman admiral, killed in 1528, and no governorship.
   Maffei may have mixed him with Hadım Suleiman Pasha, governor of Egypt (*unverified*). Recommended: no note beyond the one in item 1.
3. **The king of Aceh (7.72, 8.67).** Maffei's tyrant is Abrahemus. W "Battle of Aceh (1521)" and "Ali Mughayat Syah" have the sultan Ali Mughayat Syah (about 1514–1530); an Ibrahim commands against Pasai in W "Acehnese conquest of Pasai".
   Recommended: no note until a chronicle is read.
4. **Whose war at Pago (7.29–41).** Maffei gives it to Alodinus, his father Mamudius having died in 5.15. W "Battle of Pago" and "Attack on Bintan (1521)" give it to Mahmud Shah himself, who died in 1528. Books 4 and 5 deal with it (`L5-names-notes.md` 5). Recommended: nothing here.
5. **The king of Colombo (7.30–33).** By the date he is a king of Kotte, but the pages disagree on which: W "Parakramabahu VIII" has him reign to 1518, W "Vijayabahu VI" has this one crowned in 1513. Recommended: no note.
6. **Massawa as Ptolemais of the Hunts (7.58).** The site is unidentified; one opinion puts it at Arkiko, opposite Massawa (W "Ptolemais Theron"). Maffei gives an opinion, not a slip. Recommended: no footnote, only the remark in the row.
7. **Mahomet's relics at Mecca (7.1).** The error of 2.21 again (the tomb is at Medina); the `meca` row has it. Recommended: nothing more.
8. **_assāmenta_ (7.49).** No dictionary has it; by the sense, planks. A gloss would help: `L7.49#1 assāmenta  Tabulæ.` Recommended: add it, once the word is looked for in a medieval dictionary (*unverified*).
9. **Two men or one:** Antonius Passanius, sent to the king of Pegu (7.36), and Antonius Passanius *Alanqueriānus* (7.43). Recommended: leave open.
10. **Names in two forms:** *Pegu* and *Pegusia*; *Concanum* (7.66) and *Concanium* (2.14); *Pāgus* and *Pagodes*, *Avalites* and *Zeila*, *Hocenus* and *Amirasen*, the last three given by Maffei as alternatives. Recommended: keep all. *Gidda*, *Raciolum* and the rest have one form.
11. **Cides Mercar (7.64)** is Seyed Maraikar in W "Battle of Raichur", which tells the same story. **Geinal (7.62, 7.71)** is Zainal Abidin in W "Acehnese conquest of Pasai". Neither page has dates. Recommended: no notes.
12. **Open:** the *Ginī* and their princes Comus and Appa (7.66); Ciribiges; Sudamicinus; Ninacunapan; Arvanus's own name; the places marked "uncertain" in item 3.

**Decision:** (open)
