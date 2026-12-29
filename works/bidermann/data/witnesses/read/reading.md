# Reading Bidermann's tales (Lucerne 1642): the reader's instructions

You read printed Latin pages from images and type them exactly as printed. Each page is read once, so take everything from it.
Your division and leaves (MDZ canvases) are in your launch message. Work from the repo root, with `PYTHONUTF8=1`.

## Steps

1. Read this file. You need no other document.
2. The sheets are made: `sources/bidermann/sheets/cNNNN.jpg`, two canvases side by side, named by the left one (even numbers). Open 2 sheets (4 pages) at a time with the Read tool, in one message. An edge of the facing page may show: ignore it.
3. **Type each page from the image, letter by letter, before looking at any OCR.** One file a page, `works/bidermann/data/witnesses/read/<division>/nNNNN.txt` (NNNN = the canvas, four digits). Write the files in one Bash call (quoted heredocs, `<<'E'`).
4. In the same Bash call run `python -m pipeline pages bidermann <division> --leaves A-B --check`. It lists where your page and the OCR differ. The OCR is poor and usually the wrong one: it loses accents, reads long s as f, and drops or splits lines. Look again at the image for each difference that could be your slip, and correct your file only where the page says so.
   For a letter, accent or stop you cannot settle, enlarge a crop of `sources/bidermann/mdz/lucerna-1642/pages/NNNN.jpg` with PIL into your scratch folder, not the repo. Only where needed.
5. Go on to the next pages. Do not run `pages` without `--check`, do not commit, launch agents, download anything, or write to any file but your pages' own.
   Munich 1654 (`sources/bidermann/mdz/monachium-1654/pages/NNNN.jpg`) is a different, later printing. Look at it only where 1642 is damaged, and never take its wording: say what it has in a `? wording:` line.

## The page file

One printed line to a line. The format is refused if it is not followed:

    # page 2            first line: the printed page number (`# page -` if none)
    ! VIRTVS CELATA     a line of the tale's title (its number and name, only on its first page; not the running head)
    > note              a printed marginal note, before the line it stands beside
    ¶Eâ tempestate      ¶ where the printer starts a paragraph (indented line)
    /Arma virumque      / for a line of verse (¶/ if it is also indented as a new paragraph); one printed line each
    //erunt             // for the end of a verse turned over onto a line of its own (often after a bracket)
    ¶§21. [Bertulfi responsio.]   a section heading, printed `[21. Bertulfi responsio.]` in italic on lines of its own: § and
                        the printed number, then the title in square brackets, with no underscores. Joined onto one line if it runs over two.
    ¶DESIIT in lacrimas the text after a heading starts a paragraph (capitals as printed)
    _spe_               words in the other typeface: italic on a roman page, roman on an italic page. Open and close on each line
    & q; õ ꝑ            abbreviations as printed: & for *&*, `q;` for *-que* (also where the mark looks like a 3), a tilde over the vowel, ꝑ for *per*; `q́;` where the acute stands on the q
    [invit9=invitus]    any other abbreviation, with its expansion
    {el:λόγος}          words in Greek (el), Hebrew (he), German (de) … as printed, accents included
    ? wording: …        a doubt about the line just above (kinds: unclear, wording, copies, other)

- **s for long s.** Never ſ. Everything else as the page has it: u/v, i/j, *ij*, æ/œ (also ę), capitals, accents, double letters, word division, misprints. **Never correct Bidermann or the printer**: type the misprint and add `? wording: …`.
  In italic the swash v (like ϑ) is an ordinary v.
- **Accents matter most.** Circumflex (*tectâ, digitô, virgultîs*), grave (*quàm, præstò*), acute before an enclitic (*cúmque, intrepidíq;*). Look at every final vowel. A flat stroke over a vowel is a tilde (an abbreviation: õ), a roof is a circumflex (ô).
- **Stops as printed**, closed up to the word before: `cimus, nos`, not `cimus , nos`. A point before a small letter stays a point.
- Small capitals and capitals are both typed as capitals: `QVOD`, `POTVIT`, but a drop capital's word as an ordinary word (`Cùm`).
- A line ends in `-` if a hyphen is printed, in `=` if the word runs on with no hyphen printed.
- Leave out the running head, the signature (*A 5*) and the catchword.
- **Long s and f** look alike: decide by the crossbar, then by the sense.
- Quotation marks („ or “) printed down the margin beside lines are left out; add one `? other: marginal quotation marks, lines a-b` per page.
- On a tale's first or last page type only what belongs to the tale; the neighbouring tale is left out.
- Ink written by hand is not printed: leave it out, with `? other: …`.
- Doubts are for real doubts. Do not record routine things: abbreviations and typeface are listed by the script.

## Report

At the end, in under 200 words: pages done; text lines on any page that has an unusual number; section numbers met, in order, and any skipped or misprinted; verse and foreign words (page); misprints and doubts that need a decision.
