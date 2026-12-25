# The five regional maps: first drafts (proposals)

*Prepared 2026-12-24*, after `maps-plan.md` (accepted). All five in one file: `build/preview/maffei-maps-A-E-draft.pdf`, two pages each (the map; its close-ups and index). Scripts `maps/map_A.py` … `map_E.py`, places `maps/places-A.tsv` … `places-E.tsv`. Drawn for looking at; nothing uses them yet.

| Map | Places | Close-ups | Still to do |
|---|---|---|---|
| A. India Occidentālis | 56 | Goa; Diu; Bassein to Chaul; Malabar | book 13's places; *Benestarīnum*, *Gogala*, *Betele* |
| B. Malāca et Molūcæ | 43 | the strait of Malacca; the Moluccas; Ternate | the places of books 12 and 15; Banda, Jailolo |
| C. Arabia et Abassia | 36 | the coast at Massawa; Kamaran to Aden | the places of books 14 and 16 |
| D. Magaliānis nāvigātiō | 12 | the strait; Cebu to the Moluccas; Cebu | the years other than 1519 are not Maffei's |
| E. Sīnæ et Japonia | 22 | Kyushu | names in `L12-L16-names-notes.md` first; four provinces placed by eye |

## 1. A finer coastline for the close-ups

The maps use Natural Earth's 1:50m land. In the close-ups it is a few straight lines: Goa has no rivers, and Diu, Massawa and Makian no islands. Natural Earth's 1:10m land and minor islands (public domain, naturalearthdata.com) should mend most of it; perhaps not Goa's rivers. This means a download of two files; their size was not looked up.

**Decision:**

## 2. Positions for 39 places, and six corrections

`places-coordinates.md`: 39 of the 47 places without a position now have one, each with the page it was read on. Six rows corrected: *Gōa* had Panjim's position; *Macazar* moves to the town; *Molūcæ*, *Pedir*; the forms *Acēnum* and *Columbum*. For the five questions in it I recommend:
- hold *Siriagum* without a point;
- give *Pimilarānus*, *Siligānum* and *Cetigānum* rows, as "inferred";
- *Columbum* for the town and *Columbān-* for the king and coast;
- accept the approximate points, marked "inferred" (hollow dots);
- ancient Capua for 4.27.

**Apply:** the tables of `places-coordinates.md` to `data/places.tsv`, with these five answers.

**Decision:**

## 3. The titles and the plan of each map

The Latin titles, the added close-ups (A: two, B: Ternate, C: Aden, D: Cebu to the Moluccas), and one index per map with the section where a place is first named.

**Decision:**
