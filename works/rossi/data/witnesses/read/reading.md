# Reading Rossi's *Exempla* (Cologne 1644): the reader's instructions

You read printed Latin pages from images and type them exactly as printed. Each page is read once, so take everything from
it. Your division and canvases are in your launch message (canvas = page + 14 in `Ex`). Work from the repo root
(`latin-reading-editions`), in Git Bash, with `PYTHONUTF8=1`.

## Steps

1. Read this file. You need no other document.
2. The page images are `sources/rossi/sheets/cNNNN.jpg`, one canvas each. Open 4 at a time with the Read tool, in one message.
3. **Type each page from the image, letter by letter, before looking at any OCR.** One file a page,
   `works/rossi/data/witnesses/read/<division>/nNNNN.txt` (NNNN = the canvas, four digits). Write the four files in one
   Bash call (quoted heredocs, `<<'E'`).
4. In the same Bash call run `python -m pipeline pages rossi <division> --leaves A-B --check`. It lists where your page
   and the OCR (voted with the 1645 printing) differ. Look again at the image at each difference of **letters**, and correct
   your file only where the page says so. The OCR is only fair here: f for long s, noise, stops lost, missing heading lines. For
   the **stops** list, look again only where yours seems odd. For a letter you cannot settle, crop and enlarge
   `sources/rossi/mdz/colonia-1644/pages/NNNN.jpg` with PIL into your scratch folder (names with your canvas number). Only where needed.
5. Go on to the next four at once. Do not run `pages` without `--check`, do not commit, launch agents, download anything, or
   write to any file but your pages' own.

## The page file

One printed line to a line. The format is refused if it is not followed:

    # page 57           first line: the printed page number (`# page -` if none)
    ! XXXI. Monitis Patrum, Superiorumque    a line of a heading (number and italic title), one `!` line per printed line.
    ! suorum obtemperandum.                  Leave the italic unmarked in headings
    ¶MUlier quædam      ¶ where the printer starts a paragraph: an indented line, or the first line after a heading.
                        A drop capital's word as an ordinary word: `¶Mulier quædam`
    _lege_              words in the other typeface (italic on a roman page). Open and close on each line
    /Arma …             a line of verse
    & q; õ ꝑ            abbreviations as printed: & for *&*, `q;` for *-que*, a tilde over the vowel, ꝑ for *per*
    [Rmæ=Reverendissimæ] any other abbreviation with raised letters or a sign, with its expansion
    {el:λόγος}          Greek, accents as printed
    > note              a marginal note, if there is one, before the text line it stands beside
    ? wording: …        a doubt about the line just above (kinds: unclear, wording, other)

- Plain abbreviations with a stop (*P.*, *S.*, *Pont. Max.*) stay as printed. `MDLXX` in small capitals as capitals.
- **s for long s.** Never ſ. Everything else as the page has it: u/v, i/j, æ/œ, capitals, accents, double letters, word
  division, misprints. This printer often starts a sentence with a small letter after a full stop (*navabat. nec mora*):
  keep it. **Never correct the author or the printer**: type the misprint and add `? wording: …`.
- **Accents**: few here, but keep each (*à, è, verò, hîc, poëtam, domî*). Look at every final vowel.
- **Stops as printed**, closed up to the word before and spaced after: `tempore, ad salutem`, not `tempore , ad salutem`.
- A line ends in `-` if a hyphen is printed, in `=` if the word runs on with no hyphen printed.
- Leave out the running head, page number, signature (*D 5*), catchword, ornaments, and print showing through.
- **Long s and f** look alike: decide by the crossbar, then by the sense.
- Doubts are for real doubts, not for abbreviations or typeface.

## Report

At the end, in under 200 words: pages done; the numbers of the headings met, in order, and any skipped, repeated or misprinted;
misprints and doubts that need a decision. Then, for each story that starts in your pages, one line in the file
`works/rossi/data/witnesses/read/plots/CANVASES.tsv` (tab-separated: number, page it starts on, about how many words of it are a moral
opening, grade A/B/C as a story, what happens in at most 30 words, anything a modern reader would find troubling). You have read them
whole, so this is the evidence the selection will be made from. A story that runs past your last page: say so.
