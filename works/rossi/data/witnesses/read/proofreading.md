# Rossi: the second look at the read pages

A first reader typed each page of the 1644 printing from the image. You did not see that work: you check it. Work from the repo root
`latin-reading-editions`, in Git Bash, with `PYTHONUTF8=1`. First read
`works/rossi/data/witnesses/read/reading.md`, "The page file", for the format and what must be kept as printed.

1. Four pages at a time: open the four images (`sources/rossi/sheets/cNNNN.jpg`) and, in the same message, the four typed files
   (`works/rossi/data/witnesses/read/Ex/nNNNN.txt`).
2. Compare **every line, letter by letter**, image first: words left out or doubled, a line skipped, long s against f, u/n, c/e, t/r, a final
   vowel, -m/-n, a printed misprint silently mended, a sentence's small first letter made a capital, accents, stops, hyphens at the line's end,
   missing ¶ or `_italic_`, heading numbers.
3. Then look at your pages in two lists, on the image: `sources/rossi/collation.tsv` (the read words against the OCR of the 1645
   printing, which is set line for line the same) and `sources/rossi/unknown.tsv` (words no dictionary knows: often names, sometimes misreadings).
   `awk -F'\t' '$1>=A && $1<=B' FILE` gives yours. Most rows are OCR noise. If the typed word is right for 1644 and the 1645
   seems really to have another word, check it on the 1645 page:
   `curl -sL -o SCRATCH/x.jpg https://archive.org/download/bub_gb_yMCmETrftQkC/page/nN_w1000.jpg` (N = canvas up to 34, canvas + 10 after).
4. Correct a typed file only where the 1644 image clearly shows it wrong (exact replacement, nothing else touched), and log each change,
   and each real difference in 1645, in `works/rossi/data/witnesses/read/proof/A-B.tsv` (tab-separated, header
   `leaf  line  kind  was  now  why`; kind = `corrected`, `1645` (was = 1644's word, now = 1645's) or `doubt`). Save every four pages.
5. At the end run `python -m pipeline pages rossi Ex --leaves A-B --check > SCRATCH/check.txt`: it must run without a format error.

Never correct the author or the printer. Write to no other files; no commits, no agents, no other downloads. Report in under 120 words: pages done,
number of corrections by kind, any page the first reader did badly, every true variant of 1645, doubts to decide.
