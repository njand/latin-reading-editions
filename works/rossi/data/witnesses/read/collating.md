# Rossi: 1645 against 1644, page by page

The second edition (1645) is set page for page and nearly line for line like the first. The typed text of 1644 has been read twice. Find every
place where **1645 prints another word**. Work from the repo root `latin-reading-editions`, `PYTHONUTF8=1`.

1. Five pages at a time, in one message: the five 1645 images `sources/rossi/archive/colonia-1645/pages/cNNNN_1645.jpg` (NNNN = the 1644
   canvas) and one `cat` of the five typed files `works/rossi/data/witnesses/read/Ex/nNNNN.txt`.
2. Read each 1645 line against the typed line. Log words added, left out, changed or moved; another ending; a misprint mended or made; a changed
   word division that changes the sense; a stop only where it changes the sense. Do not log plain spelling (*emt-/empt-*, *-nd-/-md-*, u/v, i/j, æ/e),
   accents or capitals.
3. Where a real difference shows, look at the 1644 page too (`sources/rossi/sheets/cNNNN.jpg`) to be sure the typed text is right. If it is wrong,
   correct the typed file (that word only) and log it as `corrected`.
4. After every five pages add to `works/rossi/data/witnesses/read/collation/A-B.tsv` (tab-separated, header `leaf  line  1644  1645  kind  note`;
   kind = `wording`, `mended` (1644's misprint), `misprint` (1645's own), `corrected`).

Write to nothing else; no commits, agents or downloads. Work briskly, do not deliberate. Report in under 100 words: pages done, and every `wording` row.
