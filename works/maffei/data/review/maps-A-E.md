# The five regional maps: second drafts (proposals)

*Prepared 2026-12-24*, after `maps-plan.md` (accepted). All five in one file: `build/preview/maffei-maps-A-E-draft.pdf`, two pages each. Scripts `maps/map_A.py` … `map_E.py`, places `maps/places-A.tsv` … `places-E.tsv`. In the edition since `maffei-v0.11.1`; `maps/maps.tsv` says before which book each stands.

| Map | For books | Places | Close-ups |
|---|---|---|---|
| A. India Occidentālis | IV, VII–XVI | 87 | Malabar; Goa; the strait to Ceylon; Diu; Goga to Surat; Bassein to Chaul |
| B. Malāca et Molūcæ | IV, V, VII–XII, XV, XVI | 60 | the strait of Malacca; the Moluccas; Ternate; Ambon |
| C. Arabia et Abassia | IV, V, VII, VIII, XI, XIV, XVI | 42 | the coast at Massawa; Kamaran to Aden; the strait of Hormuz |
| D. Magaliānis nāvigātiō | VIII | 12 | his strait; Cebu to the Moluccas; Cebu; the way home |
| E. Sīnæ et Japonia | V, VI, VIII, XII, XIV–XVI | 23 | Kyushu and Shikoku; the Pearl River |

**Redrawn after your comments** of 2026-12-25 (decision 61): `build/preview/maffei-maps-review.pdf`, 16 numbered pages. In map A, *Gogala* is marked 0.05° north of its true place in close-up IV, so that its dot and that of *Dīum*, a kilometre off, can both be seen.

**The new look** (decision 60): plain white, no waterlines, one page box for all. To fit it, B shows about a degree and a half less and D has its title and voyages above the map; the others change by a degree or so, and book 2's shows more on both sides. All the maps, books 1–3 and A–E, are in `build/preview/maffei-maps-all.pdf` (16 pages).

**The finer coast** (Natural Earth 1:10m; downloaded 2026-12-24, Nathan: "Download the finer coastline for the maps") is in the close-ups, and in map A throughout; `maps/natural_earth.py` prepares it. It has no island at Diu, Goa, Massawa or Elephanta (see next).

**The missing islands** (Nathan asked for a source, then: "Yes, download them", 2026-12-24). Goa, its neighbours Chorão, Divar, Cumbarjua, Capão and Calvim, Diu and Elephanta are now islands in map A's close-ups II, IV and VI, from OpenStreetMap (`sources/osm/islands.json`, 235 KB, fetched 2026-12-24 from overpass-api.de; `maps/osm_islands.py` prepares it). The licence, ODbL, asks for "© OpenStreetMap contributors": it stands under the close-ups, and belongs in the colophon when map A goes into the edition. The shores are today's, and the narrow channels are drawn a little wider than they are, so that they show. Close-up II is larger than before. At Elephanta the mark covers the island at this scale. Massawa is still missing: no outline of the town's island was found by the query.

## 1. The five maps

Titles, extents and close-ups as drawn. In map D the only date is Maffei's own, *Septembrī 1519*.

**Decision:** accepted for now 2026-12-25 (Nathan: "Accept them for now, and publish. I will send notes later.")

## 2. Positions for 39 places, and seven corrections

`places-coordinates.md`: 39 of the 47 places without a position now have one, each with the page it was read on. Corrected rows: *Gōa* had Panjim's position; *Macazar* moves to the town; *Bazaīnum* to Fort Vasai (19.3303, 72.815; its point was Virar's); *Molūcæ*, *Pedir*; the forms *Acēnum* and *Columbum*. The maps already use them. My answers to the open questions:
- *Siriagum* has no point; *Pimilarānus*, *Siligānum* and *Cetigānum* get rows, as "inferred";
- *Columbum* for the town, *Columbān-* for the king and coast;
- approximate points are accepted, marked "inferred" (hollow dots); *Tamum* likewise;
- ancient Capua for 4.27; *Hesperidēs* "stated", as maps 2 and D draw it.

**Apply:** the tables of `places-coordinates.md` to `data/places.tsv`, with these answers. Applied 2026-12-25.

**Decision:** accepted for now 2026-12-25 (Nathan: "Accept them for now, and publish. I will send notes later.")

## 3. The maps of books 2 and 3

First drafts since 2026-12-23 (`maps-2026-12-23.md`): `build/preview/maffei-L2-map-draft.pdf` and `maffei-L3-map-draft.pdf`.

**Decision:** accepted for now 2026-12-25 (Nathan: "Accept them for now, and publish. I will send notes later.")
