# Reading Rougemont (Louvain 1673): the reader's instructions

You read printed Latin pages from images and type them exactly as printed. Each page is read once, so take everything from
it. Your division and leaves (MDZ canvases) are in your launch message. Work from the repo root, with `PYTHONUTF8=1`.

## Steps

1. Read this file. You need no other document.
2. The sheets are made already: `sources/rougemont/sheets/cNNNN.jpg`, two canvases side by side, named by the left one.
   Open 2 sheets (4 pages) at a time with the Read tool, in one message.
3. **Type each page from the image, letter by letter, before looking at any OCR.** One file a page,
   `works/rougemont/data/witnesses/read/<division>/nNNNN.txt` (NNNN = the canvas, four digits). Write the four files in one
   Bash call (quoted heredocs, `<<'E'`).
4. In the same Bash call run `python -m pipeline pages rougemont <division> --leaves A-B --check`. It lists where your page
   and the OCR differ. The OCR is good here, accents included, so each difference is a real question: look again at the
   image, and correct your file only where the page says so. The OCR's own habits: f for long s, lost lines, `. ‚` noise,
   the grave of *quàm* and the acute before *-que* (*opibusq́ue*) often dropped, a marginal word left in a line.
   For a letter, accent or stop you cannot settle, enlarge a crop of
   `sources/rougemont/mdz/lovanii-1673/pages/NNNN_w1044.jpg` with PIL into your scratch folder. Only where needed.
5. Go on to the next four. Do not run `pages` without `--check`, do not commit, launch agents, download anything, or write
   to any file but your pages' own.

## The page file

One printed line to a line. The format is refused if it is not followed:

    # page 2            first line: the printed page number (`# page -` if none)
    ! PARS SECVNDA.     a line of a title (HISTORIA / TARTARO-SINICA / PARS …), only on a page where a part begins
    > Tartari Orientales bello Sinas aggressi.
                        a marginal note, whole, on one line, its broken words joined, before the text line where it begins
    ¶que                ¶ where the printer starts a paragraph (indented line)
    ¶§2. Tartarorum     § before a printed section number; keep the number as printed
    _lege_              words in the other typeface (italic on a roman page). Open and close on each line. Not in > lines
    _{zh-Latn:Quám chéu fú}_   Chinese words in italic with tone accents: braces inside the underscores, every accent as
                        printed (´ ` ˆ ~ ¯ and dots, *ç*). Broken over a line: `_{zh-Latn:Xán}_` / `_{zh-Latn:túm}_`
    {zh:食}             Chinese characters
    & q; õ ꝑ            abbreviations as printed: & for *&*, `q;` for *-que*, a tilde over the vowel, ꝑ for *per*
    [Rmæ=Reverendissimæ] any other abbreviation with raised letters or a sign, with its expansion
    ? wording: …        a doubt about the line just above (kinds: unclear, wording, other)

- Chinese names in **roman** type (*Xun-chi*, *Lum-vu*, *Taiminga*) are typed as they stand, with no braces.
- Plain abbreviations with a stop (*P.*, *R. P.*, *SS.*) stay as printed.
- **s for long s.** Never ſ. Everything else as the page has it: u/v, i/j, æ/œ, capitals, accents, double letters, word
  division, misprints. **Never correct the author or the printer**: type the misprint and add `? wording: …`.
- **Accents matter most.** Circumflex (*operâ, nostrâ, hîc*), grave (*quàm, verò, simùl*), acute on the letter before an
  enclitic, often on the q itself (*familiáque*, *opibusq́ue*, *estq́ue*: type it where the page has it). Look at every final vowel.
- **Stops as printed**, closed up to the word before: `inciderunt; hic`, not `inciderunt ; hic`. Opening brackets closed up to
  the word after. *Tartaro-Sinica*, *Hum-quam* without spaces.
- Small capitals and capitals are both typed as capitals (`JESU`), but a drop capital's word as an ordinary word (`Hactenùs`).
- A line ends in `-` if a hyphen is printed, in `=` if the word runs on with no hyphen printed.
- Leave out the running head, the signature (*B 2*), the catchword, and print showing through from the other side.
- **Long s and f** look alike: decide by the crossbar, then by the sense.
- Doubts are for real doubts, not for abbreviations or typeface: the script lists those.

## Report

At the end, in under 200 words: pages done; pages with an unusual number of lines (a full page has 28 or 29); section
numbers met, in order, and any skipped or misprinted; Chinese words that were hard to read; misprints and doubts that need a decision.
