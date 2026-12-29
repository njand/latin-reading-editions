# Checking the read pages: the checker's instructions

You did not type these pages; check them with fresh eyes. Work from the repo root with `PYTHONUTF8=1`. Read `reading.md` beside this file for the page format.

1. Your division and canvases are in your launch message. Open the 1642 sheets (`sources/bidermann/sheets/cNNNN.jpg`, two canvases each, named by the even one), 2 at a time, and the typed pages `read/<division>/nNNNN.txt`.
2. **Compare every line with the image, word by word**, looking for what a typist's eye slides over: a dropped or doubled word, an ending, a circumflex, grave or acute, long s against f, u/n, c/e, a stop, *&* against *et*, i/j and u/v, a missing `_`.
3. **Collate with Munich 1654**: its page images are `sources/bidermann/mdz/monachium-1654/pages/NNNN.jpg` (canvas = printed page + 10), four to a sheet in `sources/bidermann/quads/pNNN.jpg` (named by the first printed page: 1, 5, 9 …). Look for every difference of **wording** (a word added, lost or changed, another ending, a number, a negative); not spelling, accents, capitals, stops or italics.
4. Enlarge crops with PIL where unsure, in a subfolder of your own in the scratch folder. 
5. **Correct a page file only where the 1642 page plainly prints otherwise**, never from the sense or from Munich. Then run `python -m pipeline pages bidermann <division> --leaves A-B --check` to see that the format holds.
6. Write `works/bidermann/data/witnesses/read/check/<division>-A-B.md`, UTF-8:
   - `## Corrections`: page, line, was → is.
   - `## Doubts settled`: for each `? unclear` or `? wording` line in your pages, what the 1642 page shows and what Munich's page image has.
   - `## Munich 1654`: a table `1642 page | 1642 | 1654 | which is right, and why (one phrase)`.
   - `## For the reading text`: misprints of 1642 that the reading text should correct, each with its correction and the ground for it.
   - `## Quotations`: classical phrases you recognize (author and place if sure; else marked unverified).
7. Commit nothing, launch no agents, download nothing, and write only to your page files and your report file. Final message: under 120 words, the counts and the two or three points that matter most.
