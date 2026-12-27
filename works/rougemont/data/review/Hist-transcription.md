# *Historia Tartaro-Sinica nova*: the printed text (gate 1)

*Prepared 2026-12-27. Under the working order of 2026-12-26 ("Do everything on your own … use your best judgement, then record it and present it to me later") Claude passed this gate itself, so `text/orig/Ded.xml` and `Hist.xml` were passed provisionally by Claude, then **approved for now (Nathan, 2026-12-27: "Approve for now")**. One summary for both divisions: the dedication (`Ded`) and the history (`Hist`, sections 1–209).*

**What was read.** All 331 pages once, each typed from the image before the OCR was looked at, then compared with the OCR by script: the dedication's 4 pages and pp. 1–318 and 325–327 by eight reader runs (the first took the dedication and pp. 1–18), pp. 319–324 by me. 50,477 words. Pages as typed: `data/witnesses/read/<division>/`; every doubt and abbreviation: `<division>.doubts.tsv`.

## How good it is

- **The book's own errata** (p. [328]) quote 41 misprints by page and line. All 41 stand in our reading at that place, misprint included (p. 156 the list quotes loosely: *litteratum* for the page's *literarum*). The readers were not shown the list.
- **Sections** run 1–209 without a gap or a misnumbering; 84 and 108 are printed without a stop, 1 without a number.
- **Marginal notes:** every one compared by eye with the page. Two slips found and corrected: *exanimatur* (p. 209, silently corrected by the reader to *examinatur*) and a comma on p. 223.
- **Pages compared line by line by me:** the dedication, and pp. 11–12, 43–44, 101–102, 117–118, 171–172, 209–210, 273–274, 327. No slip in the body text.
- **Doubts:** about 130 in the body text, each looked at on an enlarged line. All stand as typed.
- **Long s and f:** every *sit/fit*, *sero/fero* and the like read in context; none wrong.
- **Sense check against the Portuguese *Relaçam*** (Lisbon 1672), all 209 sections: `Hist-relacam-1.md`, `-2.md`, `-3.md`. No misreading found; 57 further printer's slips listed. Only the suspicious lines were looked at on the page, not every line.

## Calls made, open to change

| Call | Why |
|---|---|
| Faint marks over a vowel left out: *conflare* (p. 21), *dignitate* (p. 31), *quod* (p. 156), *nono* (p. 197), *obmutescerent* (p. 224) | blots or print showing through; no accent belongs there |
| *victu* (p. 25), *eandem* (p. 42), *fit fuga* (p. 56), all marginal | the page shows *victu*; *eandem* and *fit* are blurred and taken by the sense |
| *Ché* (p. 67), printed with a small hooked mark | taken as the acute the word has elsewhere |
| No stop after *spectat* (p. 184), a comma after *fixum* (p. 121) | as the ink shows |
| *Má Fá* (p. 123) keeps the tag `zh-Latn` | the author calls it Tartar (Manchu); the tag is only for the typeface, and may be changed to `mnc-Latn` |
| The first and third of the four large characters on p. 320 not identified (□河□將) | the author himself says nobody could read the first |

## For phase 2

- **Misprints** stay in the printed text. The reading text weighs the errata, the readers' doubts (`Hist.doubts.tsv`) and the three *Relaçam* lists.
- **Two dates to note:** Schall's death (p. 305, "15 August 1665") and the emperor's accession (p. 308, "25 August 1666") clash with the author's own account, which wants 1666 and 1667 (`Hist-relacam-3.md`). The text keeps them.
- **Names vary** as printed: *Suncovamus/Sucovamus*, *Magalhanius/Magalhanes/Magathanius*, *Quatrumviri/Quatuorviri*, and the tones of the Chinese words.

## Not done

- No second copy or printing was compared: none was found (`editions.md`).
- The page of the *Relaçam* with Schall's death was not looked at (its OCR is damaged at the year).

**Decision:** approved for now (Nathan, 2026-12-27: "Approve for now").
