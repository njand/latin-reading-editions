# Maffei book 1: the identifying notes (proposals)

**Revised 2026-12-22 after Nathan's decision (09:36):** place identifications come off the page. They go into one
places file, `works/maffei/data/places.tsv`, which feeds both the maps and an English index of places; the Latin
footnotes keep only people, rulers and peoples, and the few places where Maffei himself is confused or misnames the
place (*Prasō* L1.7, *Ganariam* L1.11). The earlier version's 45 place notes in items 2–3 are now rows of
`places.tsv` (item 17), and the place choices (items 8, 9, 14, 15) are now decisions on that file.

`HUMAN.md` decided 6 (M5): one-line Latin footnotes "only where a reader cannot follow without it, and only from a
source actually read", a person with his dates. One note per person, at his **first** mention in book 1. Notes go in
`works/maffei/data/decisions/maffei.notes.tsv` (`id word note`), and `propose` puts each one right after its word
(decided 10). Here: the scheme and formulas (item 1), 38 notes proposed in two blocks (items 2 and 3), the rewordings
and doubts one by one (items 4–15: 7 more footnotes if every recommendation is taken, so 45 in all), the record of
dropped notes and names left without one (item 16), and the places file (item 17, 64 rows). Each item has a Decision
line; those that change the notes have Apply lines.

**How the notes were made** (2026-12-22): three readers drafted 97 rows (sections L1.1–25, 26–50, 51–76), each
from a page they opened, recording its URL and what it says; a fact-checker then reopened the pages for every row
and gave a verdict (ok 83, fix 7, doubt 6, drop 1). The sources are English Wikipedia unless the row says otherwise:
a general reference, good enough for dates and modern names, not for the harder identifications, which are marked
**inferred** where they rest on Maffei's context and not on a page that names his form. The places file keeps every
source URL of the place notes, and adds the coordinates read from the Wikipedia/Wikidata APIs for the map mockup.

**What was checked here:**
- **Each row lands on its word.** A script counted the copies of each word in its section of the draft
  (`text/draft/L1.xml`, notes left out, copies counted as `propose` counts them, by `lexicon.key`: no marks, no
  capitals, j = i, v = u): every Apply row's id names a copy that exists, and the draft's word at that copy is the
  row's word exactly, macrons included; no two rows (across all Apply blocks, alternatives aside) share an id and word.
  Rerun after this revision: all rows pass.
- **First mention.** The same script listed, for each row, any word with the same stem earlier in book 1. None is
  an earlier mention of the same person: *Jōannēs* L1.9 and L1.12 (John I; João Gonçalves Zarco) before John II at
  L1.17, *Emmanuel* L1.24–26 (the baptized lord of Soyo) before the king at L1.51, *Alexander* L1.43 (the pope)
  before Eskender at L1.50. The names the readers left without a note because they were met earlier (e.g.
  *Henricus*, *Covillanius* after their first copy) were checked against the same list.
- **No collision with the misprint notes.** The eleven *Ed. 1588* rows (on *ēvehī*, *Cujus*, *Ōceanō*, *Cruce*,
  *quoad*, *jūre*, *intervallō*, *quotannīs*, *lūctuōsa*, *concentū*, *parvō*) name none of these copies.
- **Macrons.** Every Latin word of the notes was looked up with `python -m pipeline latin macron` (Gaffiot's
  quantities; Wiktionary where Gaffiot has no headword: *Angliæ*, *Castellæ*, *Aragoniæ*), and the names agree
  with the draft's own forms (*Lūsītāniæ*, *Āfricā*, *Ægyptō*, *Abassinōrum*, *Jalophōrum*, *Congī*, *Pontifex*).
  The modern names are unmarked. (Not rechecked in this revision: no Latin was added.)
- **Not checked here:** the facts themselves were not reopened a third time; the evidence is the readers' and the
  checker's, quoted as they recorded it. Gaffiot's text is not copied: only quantities.

## 1. The scheme and the formulas

**What gets a footnote** (Nathan, 2026-12-22): people, rulers and peoples, in Latin by the formulas below. A place
gets no footnote; it goes into `places.tsv` (item 17), from which the English index of places and the maps are
built. The one exception: a place Maffei himself confuses or misnames gets a footnote saying so (here *Prasō*,
item 4, and *Ganariam*, item 11).

The formulas (`HUMAN.md` decided 6 asks for "dates where known"):

- **A ruler:** `<realm> rēx <reign>.` (*Lūsītāniæ rēx 1481–1495.*); a pope: *Pontifex Maximus 1484–1492.*
- **Anyone else:** `<what he was>, <birth>–<death>.` (*Lūsītānus nauarchus, circā 1450–1500.*); where a date is
  unknown, *nātus circā 1460, obiit post 1526*, or *obiit 1489*, or no date; never a guess.
- **A people:** `Gēns <where> (hodiē <modern name>).` or `Incolæ <place> (hodiē …).`
- **A place Maffei confuses:** a cross-reference to his own correct statement (`Vidē L1.45.`, item 4) or
  `Hodiē <modern name>, in <region>.` (item 11), the modern name unmarked, the region in Latin.
- The name is never repeated in its note (the note follows it).

**Apply:** none (the rule governs the rows below). If accepted, it is recorded in `HUMAN.md` (M5) as the notes'
scheme and formulas for the whole work, with the places file and the English index of places.

**Decision:** Accepted (Nathan, 2026-12-22: "Accept as recommended"). Recorded in `HUMAN.md`.

## 2. The notes the checker found right (37)

People, rulers and peoples only (the 38 place rows of the earlier version are in `places.tsv`, item 17). Each checked
against its page by the fact-checker (verdict *ok*). Two carry a small change:
- *Bohemō*: word order made *Cosmographus Germānus*, to match *Astronomus Germānus* (*Monteregiī*).
- *Paivam*: *nātus circā 1443, obiit circā 1490* (the reader had *circā 1443 – circā 1490*), the same shape as
  *Covillanium*.

Remarks, no change proposed: *Alexander VI* L1.43 (the note is put on *VI*, so it follows the whole name and comes
before the stop); *Tingitānīs*, *Isundōs*, *Beniēnsium* name peoples by their place and keep their footnotes; the
places themselves (Tangier, Nsundi, Benin) are in `places.tsv` only where the map has them (Tangier). Maffei's own
errors, left for the author, not the notes: Denis is Henry's *abavus*, not *tritavus* (L1.9); Djenné is on the
Niger, not the *Zanaga* (L1.14); Gama only passed Mogadishu (L1.75); Ponnani is about 68 km from Calicut (*haud ita
longē*, L1.71).

| Copy | Word | Note | Source |
|---|---|---|---|
| L1.9#1 | *Jōannēs* | *Lūsītāniæ rēx 1385–1433.* | https://en.wikipedia.org/wiki/John_I_of_Portugal |
| L1.9#1 | *Alencastriā* | *Jōannis I uxor, 1360–1415.* | https://en.wikipedia.org/wiki/Philippa_of_Lancaster |
| L1.9#1 | *Henricum* | *Jōannis I Lūsītāniæ rēgis fīlius, 1394–1460.* | https://en.wikipedia.org/wiki/Prince_Henry_the_Navigator |
| L1.9#1 | *Eduardum* | *Lūsītāniæ rēx 1433–1438.* | https://en.wikipedia.org/wiki/Edward,_King_of_Portugal |
| L1.9#1 | *Dionȳsius* | *Lūsītāniæ rēx 1279–1325.* | https://en.wikipedia.org/wiki/Denis_of_Portugal |
| L1.10#1 | *Tingitānīs* | *Incolæ Tingis (hodiē Tangier).* | https://en.wikipedia.org/wiki/Tangier |
| L1.12#1 | *Consalvus* | *Lūsītānus nauarchus, circā 1390–1471.* | https://en.wikipedia.org/wiki/Jo%C3%A3o_Gon%C3%A7alves_Zarco |
| L1.12#1 | *Vasæus* | *Lūsītānus nauarchus, circā 1395–1480.* | https://en.wikipedia.org/wiki/Trist%C3%A3o_Vaz_Teixeira |
| L1.13#1 | *Mārtīnō* | *Pontifex Maximus 1417–1431.* | https://en.wikipedia.org/wiki/Pope_Martin_V |
| L1.14#1 | *Alphonsus* | *Lūsītāniæ rēx 1438–1481.* | https://en.wikipedia.org/wiki/Afonso_V_of_Portugal |
| L1.17#1 | *Jōannēs* | *Lūsītāniæ rēx 1481–1495.* | https://en.wikipedia.org/wiki/John_II_of_Portugal |
| L1.18#1 | *Caramansā* | *Rēgulus ad Elmina, in Āfricā, annō 1482.* | https://en.wikipedia.org/wiki/History_of_Elmina |
| L1.18#1 | *Bohemō* | *Cosmographus Germānus, 1459–1507.* | https://en.wikipedia.org/wiki/Martin_Behaim |
| L1.18#1 | *Monteregiī* | *Astronomus Germānus, 1436–1476.* | https://en.wikipedia.org/wiki/Regiomontanus |
| L1.19#1 | *Canī* | *Lūsītānus nauarchus, circā 1452–1486.* | https://en.wikipedia.org/wiki/Diogo_C%C3%A3o |
| L1.27#1 | *Innocentius* | *Pontifex Maximus 1484–1492.* | https://en.wikipedia.org/wiki/Pope_Innocent_VIII |
| L1.29#1 | *Isundōs* | *Incolæ Nsundi, prōvinciæ Congī.* | https://en.wikipedia.org/wiki/Nsundi |
| L1.37#1 | *Beniēnsium* | *Incolæ rēgnī Benin, in Āfricā.* | https://en.wikipedia.org/wiki/Kingdom_of_Benin |
| L1.38#1 | *Jalophōs* | *Gēns Āfricæ (hodiē Wolof).* | https://en.wikipedia.org/wiki/Wolof_people |
| L1.38#1 | *Bemoinus* | *Jalophōrum prīnceps, obiit 1489.* | https://en.wikipedia.org/wiki/Bemoim |
| L1.41#1 | *Mandingæ* | *Gēns Āfricæ (hodiē Mandinka).* | https://en.wikipedia.org/wiki/Mandinka_people |
| L1.41#1 | *Fullōrum* | *Gēns Āfricæ (hodiē Fula).* | https://en.wikipedia.org/wiki/Fula_people |
| L1.42#1 | *Fernandum* | *Castellæ rēx 1475–1504, Aragoniæ 1479–1516.* | https://en.wikipedia.org/wiki/Ferdinand_II_of_Aragon |
| L1.43#1 | *Carolō* | *Galliæ rēx 1483–1498.* | https://en.wikipedia.org/wiki/Charles_VIII_of_France |
| L1.43#1 | *VI* (after *Alexander*) | *Pontifex Maximus 1492–1503.* | https://en.wikipedia.org/wiki/Pope_Alexander_VI |
| L1.43#1 | *Carolīque* | *Hispāniārum rēx 1516–1556, Rōmānōrum imperātor 1519–1556.* | https://en.wikipedia.org/wiki/Charles_V,_Holy_Roman_Emperor |
| L1.44#1 | *Diazius* | *Lūsītānus nauarchus, circā 1450–1500.* | https://en.wikipedia.org/wiki/Bartolomeu_Dias |
| L1.46#1 | *Barrius* | *Lūsītānus historicus, circā 1496–1570.* | https://en.wikipedia.org/wiki/Jo%C3%A3o_de_Barros |
| L1.48#1 | *Covillanium* | *Lūsītānus explōrātor, nātus circā 1460, obiit post 1526.* | https://en.wikipedia.org/wiki/Pero_da_Covilh%C3%A3 |
| L1.48#1 | *Paivam* | *Lūsītānus explōrātor, nātus circā 1443, obiit circā 1490.* | https://en.wikipedia.org/wiki/Afonso_de_Paiva |
| L1.50#1 | *Alexander* | *Abassinōrum rēx 1478–1494.* | https://en.wikipedia.org/wiki/Eskender |
| L1.50#1 | *Sersadeneghil* | *Abassinōrum rēx 1563–1597.* | https://en.wikipedia.org/wiki/Sarsa_Dengel |
| L1.50#1 | *Nahu* | *Abassinōrum rēx 1494–1507.* | https://en.wikipedia.org/wiki/Na%27od |
| L1.51#1 | *Emmanuelī* | *Lūsītāniæ rēx 1495–1521.* | https://en.wikipedia.org/wiki/Manuel_I_of_Portugal |
| L1.55#1 | *Gamma* | *Lūsītānus nauarchus, circā 1465–1499.* | https://en.wikipedia.org/wiki/Paulo_da_Gama |
| L1.55#1 | *Cœliō* | *Lūsītānus nauarchus, circā 1460–1504.* | https://en.wikipedia.org/wiki/Nicolau_Coelho |
| L1.55#2 | *Gamma* | *Lūsītānus nauarchus, circā 1460–1524.* | https://en.wikipedia.org/wiki/Vasco_da_Gama |

**Apply:** append to `works/maffei/data/decisions/maffei.notes.tsv` these 37 rows (each checked to land on
its copy once, as above; then rerun `python -m pipeline propose maffei L1` and check that only notes are added):
```
L1.9#1	Jōannēs	Lūsītāniæ rēx 1385–1433.
L1.9#1	Alencastriā	Jōannis I uxor, 1360–1415.
L1.9#1	Henricum	Jōannis I Lūsītāniæ rēgis fīlius, 1394–1460.
L1.9#1	Eduardum	Lūsītāniæ rēx 1433–1438.
L1.9#1	Dionȳsius	Lūsītāniæ rēx 1279–1325.
L1.10#1	Tingitānīs	Incolæ Tingis (hodiē Tangier).
L1.12#1	Consalvus	Lūsītānus nauarchus, circā 1390–1471.
L1.12#1	Vasæus	Lūsītānus nauarchus, circā 1395–1480.
L1.13#1	Mārtīnō	Pontifex Maximus 1417–1431.
L1.14#1	Alphonsus	Lūsītāniæ rēx 1438–1481.
L1.17#1	Jōannēs	Lūsītāniæ rēx 1481–1495.
L1.18#1	Caramansā	Rēgulus ad Elmina, in Āfricā, annō 1482.
L1.18#1	Bohemō	Cosmographus Germānus, 1459–1507.
L1.18#1	Monteregiī	Astronomus Germānus, 1436–1476.
L1.19#1	Canī	Lūsītānus nauarchus, circā 1452–1486.
L1.27#1	Innocentius	Pontifex Maximus 1484–1492.
L1.29#1	Isundōs	Incolæ Nsundi, prōvinciæ Congī.
L1.37#1	Beniēnsium	Incolæ rēgnī Benin, in Āfricā.
L1.38#1	Jalophōs	Gēns Āfricæ (hodiē Wolof).
L1.38#1	Bemoinus	Jalophōrum prīnceps, obiit 1489.
L1.41#1	Mandingæ	Gēns Āfricæ (hodiē Mandinka).
L1.41#1	Fullōrum	Gēns Āfricæ (hodiē Fula).
L1.42#1	Fernandum	Castellæ rēx 1475–1504, Aragoniæ 1479–1516.
L1.43#1	Carolō	Galliæ rēx 1483–1498.
L1.43#1	VI	Pontifex Maximus 1492–1503.
L1.43#1	Carolīque	Hispāniārum rēx 1516–1556, Rōmānōrum imperātor 1519–1556.
L1.44#1	Diazius	Lūsītānus nauarchus, circā 1450–1500.
L1.46#1	Barrius	Lūsītānus historicus, circā 1496–1570.
L1.48#1	Covillanium	Lūsītānus explōrātor, nātus circā 1460, obiit post 1526.
L1.48#1	Paivam	Lūsītānus explōrātor, nātus circā 1443, obiit circā 1490.
L1.50#1	Alexander	Abassinōrum rēx 1478–1494.
L1.50#1	Sersadeneghil	Abassinōrum rēx 1563–1597.
L1.50#1	Nahu	Abassinōrum rēx 1494–1507.
L1.51#1	Emmanuelī	Lūsītāniæ rēx 1495–1521.
L1.55#1	Gamma	Lūsītānus nauarchus, circā 1465–1499.
L1.55#1	Cœliō	Lūsītānus nauarchus, circā 1460–1504.
L1.55#2	Gamma	Lūsītānus nauarchus, circā 1460–1524.
```

**Decision:** Accepted (Nathan, 2026-12-22: "Accept as recommended"). The rows appended to `maffei.notes.tsv`.

## 3. A people inferred from Maffei's context (1, **inferred**)

The page read confirms the people, but no page names Maffei's form; the identification rests on his context. (The
six inferred places of the earlier version, *Terzanabale*, *Ambasse*, *Memphīticum*, *Curucēnsis*, *Montem*,
*Fluenta*, are rows of `places.tsv` with status *inferred*, item 17.)

| Copy | Word | Note | Source | Why (inferred) |
|---|---|---|---|---|
| L1.41#1 | *Mosēs* | *Gēns Āfricæ (hodiē Mossi).* | https://books.openedition.org/iheal/2157 ; https://en.wikipedia.org/wiki/Mossi_people | OpenEdition par. 10: John II sent envoys "en pays mossi et en pays shongai" with those to Timbuktu (1486–87), as in Maffei's list. By the name and this parallel. |

**Apply:** append to `works/maffei/data/decisions/maffei.notes.tsv`:
```
L1.41#1	Mosēs	Gēns Āfricæ (hodiē Mossi).
```

**Decision:** Accepted (Nathan, 2026-12-22: "Accept as recommended"). Appended.

## 4. L1.7 *Prasō*: a footnote (Maffei's identification against the source)

The reader's note was *Hodiē Cape Delgado, in Āfricā.* (https://en.wikipedia.org/wiki/Cape_Delgado: Cape Delgado
"is sometimes identified with Prasum"; the page gives no other view). But Maffei says at L1.45 that of the two
headlands *Prasum et Arōmata*, *alterum hodiē Mosambicum* is Prasum: the source puts it elsewhere, so this is one of
the places where Maffei is confused, and it keeps a footnote under the revised scheme. A Cape Delgado note would
contradict the author in his own text; the cross-reference sends the reader to his statement, and `places.tsv`
(row *prasum*) gives the index both identifications.

**Choices:** (A) a cross-reference, *Vidē L1.45.*; (B) no note (the reader learns it at L1.45). **Recommended: A**,
since at L1.7 the reader meets the name without help.

**Apply** (if A): append to `works/maffei/data/decisions/maffei.notes.tsv`:
```
L1.7#1	Prasō	Vidē L1.45.
```

**Decision:** Accepted as recommended (A) (Nathan, 2026-12-22). Appended.

## 5. L1.9 *Eduardī*: Maffei prints *sextī*

*Huic ē Philippā Alencastriā, Eduardī sextī Britanniæ rēgis nepte*: every printing has *sextī* (the reader's
check), but Philippa of Lancaster was the granddaughter of Edward III (https://en.wikipedia.org/wiki/Philippa_of_Lancaster),
who reigned 1327–1377 (https://en.wikipedia.org/wiki/Edward_III_of_England). The reader's note, *Eduardus III,
Angliæ rēx 1327–1377.*, repeats the name, against the formula, and corrects Maffei silently.

**Choices:** (A) say it: *Rēctē tertiī: Angliæ rēx 1327–1377.*; (B) the plain formula, *Angliæ rēx 1327–1377.*,
with the error recorded only here. **Recommended: A**: under B the note gives Edward III's dates beside *sextī*,
which a reader would take for a slip of ours. (*Rēctē* and *tertiī* checked: Gaffiot *rēctē*, *tertĭus*.)

**Apply** (if A): append to `works/maffei/data/decisions/maffei.notes.tsv`:
```
L1.9#1	Eduardī	Rēctē tertiī: Angliæ rēx 1327–1377.
```
**Apply** (if B):
```
L1.9#1	Eduardī	Angliæ rēx 1327–1377.
```

**Decision:** Accepted as recommended (A) (Nathan, 2026-12-22). Appended.

## 6. L1.12 *Annius* (Gil Eanes): no dates found

https://en.wikipedia.org/wiki/Gil_Eanes: Gil Eanes of Lagos rounded Cape Bojador in 1434; the page gives no birth
or death (he leaves the record after 1444). The reader's *sæculō quīntō decimō* is not one of the formulas; the
brief allows the date to be left out.

**Apply:** append to `works/maffei/data/decisions/maffei.notes.tsv`:
```
L1.12#1	Annius	Lūsītānus nauarchus.
```

**Decision:** Accepted (Nathan, 2026-12-22: "Accept as recommended"). Appended.

## 7. L1.28 *Jōannis*, L1.29 *Alphonsumque*: the Kongo kings' dates disagree

- https://en.wikipedia.org/wiki/List_of_rulers_of_Kongo: João I Nzinga a Nkuwu c. 1470–1509; Afonso I 1509–1542
  or 1543.
- https://en.wikipedia.org/wiki/Afonso_I_of_Kongo: infobox 1509–1542/43, but the text says his father died 1506.
- https://pt.wikipedia.org/wiki/Afonso_I_do_Congo: João I died 1506; Afonso reigned from 1506 (infobox 1506–1542/1543).

Two pages against one, and the English page contradicts itself. (Maffei's fifty-year reign for Afonso, L1.36, fits
neither: his, not the note's.)

**Choices:** (A) 1506: *Congī rēx circā 1470–1506.* and *Congī rēx 1506–1542 vel 1543.*; (B) 1509, the list:
*Congī rēx circā 1470–1509.* and *Congī rēx 1509–1542 vel 1543.*; (C) state the conflict:
*Congī rēx circā 1470–1506 vel 1509.* and *Congī rēx ab annō 1506 vel 1509 ad 1542 vel 1543.* **Recommended: C**,
since the sources read do not settle it.

**Apply** (if A): append to `works/maffei/data/decisions/maffei.notes.tsv`:
```
L1.28#1	Jōannis	Congī rēx circā 1470–1506.
L1.29#1	Alphonsumque	Congī rēx 1506–1542 vel 1543.
```
**Apply** (if B):
```
L1.28#1	Jōannis	Congī rēx circā 1470–1509.
L1.29#1	Alphonsumque	Congī rēx 1509–1542 vel 1543.
```
**Apply** (if C):
```
L1.28#1	Jōannis	Congī rēx circā 1470–1506 vel 1509.
L1.29#1	Alphonsumque	Congī rēx ab annō 1506 vel 1509 ad 1542 vel 1543.
```

**Decision:** Accepted as recommended (C) (Nathan, 2026-12-22). Appended.

## 8. L1.46 *Pegusia*, *Caucincinæ*: now `places.tsv` rows

No footnote under the revised scheme. The earlier rewordings stand as the rows' modern names:
- *Pegusia* (row *pegusia*): Bago (Pegu), Myanmar (https://en.wikipedia.org/wiki/Bago,_Myanmar: "Bago (formerly
  spelled Pegu)"). Maffei means the kingdom of Pegu; the map point is the town.
- *Caucincinæ* (row *caucincina*): Cochinchina (central Vietnam) (https://en.wikipedia.org/wiki/Cochinchina: the
  Portuguese, landing at Da Nang in 1516, called the area Cochin-China); beside *Ciampæ* (Champa), the whole of
  Vietnam is too wide.

**Apply:** none (decided with item 17).

**Decision:** Accepted as recommended (Nathan, 2026-12-22); the rows stand in `places.tsv`.

## 9. L1.4 *Bætica*: right in fact, misleading in context (`places.tsv`)

https://en.wikipedia.org/wiki/Hispania_Baetica: Baetica "approximately corresponds to modern Andalusia". But at L1.4
Maffei sets *Bætica* against *Lūsītānia* as the other claimant to the discoveries, its deeds those done *ā Bæticīs
ad sōlem occidentem* (Columbus, Castile): *Bætica* stands for the Spanish side. This is Maffei's humanist usage,
not a confusion, so no footnote.

**Choices** for row *baetica*: (A) keep it, the index entry saying "Baetica (Andalusia); at L1.4 for Castile, the
Spanish side"; (B) drop the row (not on the map; a reader of the index gains little). **Recommended: A.**

**Apply:** none (decided with item 17).

**Decision:** Accepted as recommended (A) (Nathan, 2026-12-22): the row kept.

## 10. L1.11 *Turdētānā*: Maffei's humanist name, not the ancient people (a people: footnote or none)

*lēctissimōs ē cōpiā Turdētānā magistrōs*: Henry's pilots from the south. https://en.wikipedia.org/wiki/Turdetani:
the Turdetani lived in the Guadalquivir valley (later Baetica); the reader's note *Gēns Bæticæ.* describes only
the ancient tribe. No source was found for Maffei's usage.

**Choices:** (A) no note; (B) *Gēns Bæticæ.* **Recommended: A.**

**Apply** (if B): append to `works/maffei/data/decisions/maffei.notes.tsv`:
```
L1.11#1	Turdētānā	Gēns Bæticæ.
```

**Decision:** Accepted as recommended (A) (Nathan, 2026-12-22): no note.

## 11. L1.11 *Ganariam* = Cape Bojador (**inferred**; a footnote: Maffei's misnaming)

https://en.wikipedia.org/wiki/Cape_Bojador: a headland of Western Sahara, rounded by Gil Eanes in 1434. No page
names *Ganaria* (searches for Ganaria/Gannaria with Bojador found nothing). One article, seen only as a search
result and not read (Mederos Martín and Escribano Cobo), puts Ptolemy's Gannaria at Cape Ghir, north of Cape Nun,
which cannot be Maffei's cape sixty leagues beyond Nun. Maffei's context fits Bojador: sixty leagues past Nun
(L1.11), and *Annius* (Gil Eanes) rounds it (L1.12).

Under the revised scheme this keeps a footnote: Maffei gives the cape an ancient name that, as far as the evidence
goes, belonged elsewhere. The place is also row *ganaria* of `places.tsv` (status *inferred*), whatever is decided
here.

**Choices:** (A) keep the footnote, as an inference; (B) no footnote (the index and map only). **Recommended: A**
(the reader cannot follow the voyages without it, and the name misleads).

**Apply** (if A): append to `works/maffei/data/decisions/maffei.notes.tsv`:
```
L1.11#1	Ganariam	Hodiē Cape Bojador, in Āfricā.
```

**Decision:** Accepted as recommended (A) (Nathan, 2026-12-22). Appended.

## 12. L1.18 *Bezeguicō*: a ruler named from his place (**inferred**)

*pācemque et societātem … fēcit cum Bezeguicō et Caramansā, Baiō Samanō aliīsque rēgulīs*.
https://en.wikipedia.org/wiki/Gor%C3%A9e: Gorée, "also known as Palma, or Bezeguiche in Portuguese"; the page names
no ruler Bezeguiche (only a later chief). The note *Rēgulus ad Gorée* takes the ruler from the place name.

**Choices:** (A) keep, as an inference; (B) no note. **Recommended: A.**

**Apply** (if A): append to `works/maffei/data/decisions/maffei.notes.tsv`:
```
L1.18#1	Bezeguicō	Rēgulus ad Gorée, in Āfricā.
```

**Decision:** Accepted as recommended (A) (Nathan, 2026-12-22). Appended.

## 13. L1.41 *Abassinōrum*: Maffei glosses it

*ad Chrīstiānōrum Æthiopum sub Ægyptō seu Abassinōrum Rēgem, quī Pretejannes dīcitur*: Maffei explains the name in
the sentence, which by the brief needs no note. https://en.wikipedia.org/wiki/Ethiopian_Empire: "historically known
as Abyssinia or simply Ethiopia". The reader's *Hodiē Ethiopia, in Āfricā.* uses the place formula for a people.

**Choices:** (A) no note; (B) the people formula, *Gēns Āfricæ (hodiē Ethiopia).* **Recommended: A**, but B
helps a reader who takes *Æthiopēs* for Africans in general, as Maffei uses the word.

**Apply** (if B): append to `works/maffei/data/decisions/maffei.notes.tsv`:
```
L1.41#1	Abassinōrum	Gēns Āfricæ (hodiē Ethiopia).
```

**Decision:** Accepted as recommended (A) (Nathan, 2026-12-22): no note.

## 14. L1.43 *Hesperidum*: the Cape Verde islands (`places.tsv`, **inferred**)

*ultrā Hesperidum īnsulās ad trecentēsimam ferē leucam et quadrāgēsimam*. https://en.wikipedia.org/wiki/Treaty_of_Tordesillas:
the line 370 leagues west of the Cape Verde islands; the page does not mention the Hesperides. The checker found a
search-result excerpt (the page not opened) of Babcock, *Legendary Islands of the Atlantic* (1922),
https://gutenberg.org/cache/epub/65103/pg65103-images.html : Hakluyt's 1587 map "shows the Cape Verde Islands as
Hesperides". Maffei's L1.75 (Gama's return: *Hesperidas prīmum, dein Tertiās*) fits too. Maffei's name is the
learned usage of his time, not a confusion: no footnote.

**Choices** for row *hesperides*: (A) Cape Verde Islands, *inferred* (as written; the Babcock excerpt unverified
until the page is opened); (B) drop the row. **Recommended: A.**

**Apply:** none (decided with item 17).

**Decision:** Accepted as recommended (A) (Nathan, 2026-12-22): the row kept.

## 15. L1.75 *Tertiās*: one island or the Azores? (`places.tsv`)

*Hesperidas prīmum, dein Tertiās, quās appellant*. https://en.wikipedia.org/wiki/Terceira_Island: an island of the
Azores, *Terceira* "third"; Gama put in at Angra in 1499 (Paulo da Gama died there, per his page). But Maffei's
plural (*Tertiās*, *quās*) may mean the Azores as a group; no page found gives a plural *Terceiras* for the
archipelago. If Maffei names the whole group after one island, that is at most a loose usage, not a confusion that
needs a footnote.

**Choices** for row *tertiae*: (A) Terceira, Portugal (Azores) (as written: the island Gama reached); (B) the Azores
(unverified for the plural); (C) drop the row. **Recommended: A.**

**Apply:** none (decided with item 17).

**Decision:** Accepted as recommended (A) (Nathan, 2026-12-22).

## 16. The record: dropped, and no note

**Dropped by the checker:** L1.42 *Prīncipēs* (*Hodiē Bahamas, Cuba et Hispaniola.*). Maffei explains the name
himself (the first islands met), no source uses *Principes*, and his garrison points to Hispaniola only
(https://en.wikipedia.org/wiki/Voyages_of_Christopher_Columbus: Guanahani in the Bahamas, Cuba, Hispaniola, 39 men
left at Navidad). The three islands would be our reconstruction.

**No note, by the readers' reasons** (Nathan may ask for any of them):
- *Known to every reader:* Rōma, Āfrica, Hispānia, Eurōpa, India, Nīlus, Ægyptus, Arabia, Syria, Lūsītānia
  (= Portugal), Columbus, the Canaries, Castella, Goa, Malacca, Sumatra, Borneo, the Moluccas, Japan, Cambodia,
  China, Bengal, Aden, Jerusalem, Alexandria, Turks, Tagus, Germany, Etruria, Greece, Zanzibar, Gabriel, Raphael.
- *Classical figures and places in passing:* the Argonauts, Bacchus, Hercules, Ptolemy, Procopius, Agrippa, Arrian,
  the Gymnosophists, Mauretania, Libya, Atlas, the *Hesperiī* (the western peoples), the Syrtes (shoals); the biblical
  Ophir and Tharsis; Caucasus.
- *Maffei explains them in the sentence:* Arsinarium (= *Viride caput*), Guinea, Madeira, the padrão capes (L1.20),
  Catharinæ prōmontōrium, Emmanuel and Antōnius at their baptism (L1.24–26), Eleonora, Pansus Aquitimus, Alvarus,
  Petrus Vasæus Bisacūtus (his role), *Stachirim*, *Daratum*, *Autololas*, *Ichthyophagōs*, *Agesymbam*, *Pagelungōs*,
  *Numidīs*, *Commāgēnem*, *Tāprobanam*, Pretejannes, and the names Maffei gives with their later form (Madagascar /
  *Dīvī Laurentiī īnsula*, Arōmata / Guardafui, Raptī / Sengi, Elana, Maddena, Suez); in L1.51–76 the younger
  Alphonsus, Fernandus (John II's uncle), Stephanus (Gama's father), Abrahemus, Monzaides, the Zamorin, Caimales,
  Brahmins, Nairs, Jogues, Abduti, Amoci, Catuales, *xeque*, Parabramma, Prasia, the Verberati islands, São Jorge,
  the Regum flumen, Aquatio a Bona pace, Chaunaria (under *Nōn*).
- *No source found, or no dates:* Rhotericus and Jōsēphus (L1.18), Zacuta, Consalvus Sosa and Rhotericus (L1.23),
  Baius Samanus, Mundequetus, Petrus Alanquerius, Petrus scholasticus (L1.55), Joannes Conimbricensis, Consalvus
  Nonnius, Fernandus Martinius, Lauranus ager (Lavre?), the Planæ islands, Zanguebaris, Capocate.
- *Too uncertain to place:* the *Lūnæ montēs*, the Obii and Cafres, Javās (which Java).

**For Nathan's later pass (author's errors, not for the notes):** Edward "VI" (item 5); Denis as *tritavus*
(L1.9); five sons of John I (the page has six legitimate sons); Djenné on the *Zanaga* (L1.14); Bemoin baptized
1491 (L1.39; the page has 3 November 1488); Columbus sailing from Seville (L1.42; he left from Palos); 340 leagues
for the treaty's 370 (L1.43); Afonso I's fifty years (L1.36); Gama bombarding Mogadishu (L1.75; the sources have him
pass it on 2 January 1499); *Petrō scholasticō* (L1.55) printed in lower case though a surname (Pêro Escolar or
Escobar).

**Apply:** none.

**Decision:** Accepted (Nathan, 2026-12-22): the record stands.

## 17. The places file

`works/maffei/data/places.tsv` (new, 64 rows): one row per place Maffei names in book 1 that the earlier notes or
the map mockup identify. Columns: `id`, `latin` (the map label, nominative, as the mockup has it; doubtful
nominatives marked in `note`), `forms` (as printed in `text/draft/L1.xml`), `first` (first section), `modern`
(English, for the index), `region`, `lat`, `lon`, `kind`, `status` (stated | inferred), `source`, `note`.

- **Where the rows come from:** the 38 place rows of the earlier item 2, the 6 of item 3, the place choices of items
  4 (*prasum*), 8, 9, 11, 14, 15, and the map mockup's 49 places (12 of them map only, plus Tangier, whose people keep their footnote: names Maffei glosses or every
  reader knows, e.g. *Canāriæ*, *Bonæ Speī prōm.*, *Madagascar*, *Goa*, *Aden*). No identification was added that
  is not in one of these. Every source URL of the place notes is kept; the map-only rows cite the Wikipedia page the
  coordinates were read from.
- **Inferred (9):** *terzanabale*, *ganaria*, *hesperides*, *ambasse*, *fluenta*, *prasum*, *memphis*, *montemor*,
  *curucensis*: the `note` says why.
- **Coordinates:** read from the Wikipedia/Wikidata APIs (the mockup's `coords.tsv`), except three the API did not
  return or that the mockup set by hand, marked unverified in `note`: *natale* (a point on the coast), *bonasigna*
  (Quelimane: none returned), *guardafu* (none returned). Nine rows have no coordinates yet (regions, and places with
  no point read: *congus*, *curucensis*, *chersonesus*, *banda*, *lequii*, *ciampa*, *caucincina*, *gatae*,
  *baetica*); *sonum*, *terzanabale*, *montemor*, *prasum*, *gaditanum*, *pegusia* have coordinates
  but are not on the mockup yet.
- **Open points in the rows:** which name heads the index for *non* (Cape Chaunar or Cape Nun) and *crucis* (St
  Croix Island or Ilhéu da Cruz); whether *lequii* (*Lequiōs*) is the islands or the people (if the people, a
  footnote *Gēns …* instead); doubtful nominatives (*zaire*, *congus*, *sonum*, *magadaxum*, *torum*, *panane*,
  *comorinum*, *banda*, *gatae*, *hierosolyma*, *terzanabale*). Memphis's first mention is *Memphīticum* L1.47 (the
  mockup has L1.48).
- **Not here:** the people-places that keep a footnote (*Tingitānī*, *Isundī*, *Beniēnsēs*), except Tangier, which
  the map has; Gorée and Elmina, named only through their rulers (*Bezeguicō*, *Caramansā*); the dropped *Prīncipēs*
  (item 16).

**Apply:** none: the file is new data. If accepted, it is accepted as written (or with the corrections written
here), the index of places and the maps are built from it, and the rows of items 8, 9, 14, 15 stand or fall with
their own decisions.

**Decision:** Accepted (Nathan, 2026-12-22: "Accept as recommended"): `places.tsv` stands as written; its open points (index headings for Nōn and Crucis, Lequiōs, doubtful nominatives, missing coordinates) are settled when the index and maps are built.
