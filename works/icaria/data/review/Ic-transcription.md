# *Icaria*: the printed text, for approval (gate 1)

*Prepared 2026-12-25; all four items accepted and applied the same day: `text/orig/Ded.xml`, `Lect.xml` and `Ic.xml` are the approved text. One summary for all three divisions: the dedication (`Ded`), Lectori (`Lect`) and the 184 sections (`Ic`). The trial texts `data/review/Ded-orig.xml`, `Lect-orig.xml` and `Ic-orig.xml` are built with items 1–3 as recommended, and pass the TEI check.*

**Four decisions.** Item 1 is three accents, item 2 one name, item 3 the sections of the two front pieces, item 4 the text itself. "Accept as recommended" covers all four.

**What was read.** All 363 pages, once, by 15 readers and (p. 2) by me: the dedication (11 pages, 795 words), Lectori (9 pages, 615 words), the main text (pp. 1–343, 30,716 words). Each page was typed from an image that sets the base copy (Munich) beside archive.org's
sharper copy of the same edition, before the OCR was looked at; then each page was compared with the OCR by script and the differences looked at again. Pages as typed, abbreviations unexpanded: `data/witnesses/read/<division>/`; written out: `<division>.read.tsv`; every doubt and
expansion: `<division>.doubts.tsv`.

**How good it is.** The five gold pages (1, 28, 88, 160, 300), read separately beforehand and not shown to the readers, agree with this reading **in every one of 496 words**, accents and stops included. Page numbers run 1–343 and sections 1–184 without a gap.

## For your decision

### 1. Three accents where the copies differ

**Recommended: the accent the word has elsewhere, as archive.org's sharper copy shows it.** In each place the base copy shows an extra stroke, which I take for ink, not type. *cùm* (p. 308), *domo* (p. 64) and *lævam* (p. 217) were already read this way.

| Place | Base copy | archive.org's copy | Recommended |
|---|---|---|---|
| p. 23 | *ìllico* (by the reader's report; I looked only at the other copy) | *illico* | *illico* |
| p. 196 | *Iâmque*, a roof | *Iámque*, a clear acute | *Iámque* |
| p. 209 | *quâm*, a roof | *quàm*, a clear grave | *quàm* |

*Alternative:* follow the base copy in all three, as the readers did.

**Apply** (`data/witnesses/read/Ic/`):
- `n0055.txt`: `non ìllico gallinis` → `non illico gallinis`
- `n0228.txt`: `Iâmque, deletâ` → `Iámque, deletâ`
- `n0241.txt`: `sermonis, quâm` → `sermonis, quàm`

**Decision:** 2026-12-25, Nathan: "Accept all four". Applied the same day.

### 2. *Mimo-Venẽtias*, p. 256

Both copies have a flat stroke, set high, over the second *e*. As an abbreviation it would give *Venentias*, which is no word; the name is Venice. **Recommended: *Mimo-Venetias***, the stroke recorded as a misprint in the doubts file. *Alternative:* *Venentias*, to the letter.

**Apply:**
- `n0288.txt`: `Mimo-Venẽ-` → `Mimo-Vene-`

**Decision:** 2026-12-25, Nathan: "Accept all four". Applied the same day.

### 3. Sections in the dedication and Lectori

The main text keeps its printed numbers. The two front pieces have none. **Recommended: one section for each printed paragraph**, which gives the dedication 10 (23 to 203 words) and Lectori 13 (the short key to seven names, set as a list on the last two pages, counts as one, and the farewell as one).
*Alternative:* join the short paragraphs into about five sections each.

**Apply:** `§` before the first word of each `¶` line in `Ded/` and `Lect/`, except the six entries of the key after *Annibal Aquilonaris*.

**Decision:** 2026-12-25, Nathan: "Accept all four". Applied the same day.

### 4. The printed text

**Recommended: approve it, with items 1–3 as decided** (*approved for now*). Then `python -m pipeline orig icaria Ded` (`Lect`, `Ic`) writes `text/orig/`.

**Decision:** 2026-12-25, Nathan: "Accept all four". Applied the same day.

## Settled without you

**The survey's 182 sections are 184.** The text prints 184 and the index lists 184; corrected in the documents.

**Checked.** The readers left 100 notes. I looked at about 35 doubtful places myself on enlarged crops of both copies, and all but those of items 1 and 2 stand as read. A script then listed every word that the dictionaries do not know, or that both OCRs read otherwise; it turned up no misread word among those I looked at on
the page (*vulsura*, *pareo*, *demonente*), but several abbreviations written out wrongly by the script, now corrected (*experimen-*, *fulmen*, *foramen*, *circumcisam*, *quantumvis*, *mnemosynon*).

**Misprints kept as printed**, for the reading text to correct with a note in phase 2:

| Page | Printed | For |
|---|---|---|
| 45 | *cpportunitatem* | *opportunitatem* |
| 83 | *parent abít* | *parentabit* |
| 103 | *fiammîs*, *cclonîs* | *flammîs*, *colonîs* |
| 129 | *QuOD* | *QVOD* |
| 149 | *urtimque* | *utrimque* |
| 173 | *atten-tentissimi* | *attentissimi* |
| 193 | *fiagitiosus* | *flagitiosus* |
| 211 | *ætatèm* | *ætatem* |
| 231 | *Anni-nibal* | *Annibal* |
| 234 | *insidiarur* | *insidiatur* |
| 237 | *boná* | *bonâ* |
| 262 | *alie-enas* | *alienas* |
| 271 | *disjunctus â* | *à* |
| 306 | *TiberIque* | *Tiberíque* |
| 310 | *Napthophylácium* | *Naphtho-* (so p. 309) |
| 316 | *tæniá* | *tæniâ* |
| 331 | *utiqne* | *utique* |
| 333 | *Superúm* | *Superûm* |

Also a stop missing or odd against the sense at pp. 9, 20, 29, 57, 63, 135, and *immo* (printed with a tilde) for *imo*, p. 131. p. 138 *QVIS CONDERA VOBIS* is an inscription, apparently misspelt on purpose.

**To know for phase 2.**
- **Bissel's accents are full and mostly regular**: circumflex on long ablatives, now and then on a genitive singular (*collîs* p. 161, *netricîs*, *Palæstinî* p. 165) or a nominative plural (*Virginês* p. 292). Useful evidence for macrons.
- **Verse:** 447 lines on 49 pages, marked in the read files; the turned-over ends of verses are marked too. The TEI of the printed text does not yet use the mark.
- **The other typeface** (italic names, roman words in the italic pages) is recorded in the doubts files, not in the text: `brief.md` does not ask for it.
- ***ILIBESSVM*** at the end of the dedication has the letters of *BISSELIVM*: he names himself. The first use of the name, worth a note.
- **Lectori ends with a key to seven names** (*Annibal Aquilonaris. Quid si, Rex Svecus?*), which goes with the *Velum* (decided 4).

## Not done

- The readers' other notes (about 65, mostly clear misprints and layout) I read but did not look up on the page again.
- *(Done 2026-12-26: `collation-1667.md`.)* No full comparison with 1667 for wording. A script run was too noisy with that scan's running heads and facing pages to show an omission; what speaks against one is that the lines on each page were counted and compared with the base's OCR. 1667's own list of corrections has not been
  weighed yet (decided 1): it belongs to phase 2.
- The map and the *Velum* (at full size) are not read yet. The index was read after the gate, 2026-12-25 (`data/index-icariae.tsv`).
