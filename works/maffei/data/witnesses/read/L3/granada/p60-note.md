# Florence 1588 p. 60 from the Granada copy (2026-12-22)

Source: University of Granada copy, digibug 10481/3979, `sources/maffei/granada-1588/A-006-165.pdf`
(CC BY-NC-ND 3.0). PDF p. 34 = pp. 60–61 (p. 60 left half, header "60 HISTORIARVM INDICARVM").
PDF p. 33 = pp. 58–59 (p. 59 is its right half, not the left as the brief guessed).
Rendered with pdftoppm at 150/400/600 ppi into `granada/p60/`. Rome copy images 70 and 71 fetched with
crop.ps1 into `granada/r70/`, `granada/r71/`.

## Same setting: yes

- **p. 59** (Granada PDF 33 right / archive.org image 70): head "LIBER TERTIVS. 59" in both; 50 text lines in
  both with identical line ends throughout (ma-/nu, strage, neque, vt, claudere, commea-, admodum, detri-, Gua-,
  nactus, stationes, tor-, … anteuertendũ, con, subin-, quin-, erant, ornauerat:, ter-, com-, ad-); margin
  letters A, B, C beside the same lines (Malabares / pecorum / xisque); catchword "ducerent." in both.
  Distinctive forms agree: "quòd non terra", "è suis", "multò maxima", "cùm diuinitus", "à Lusitanis",
  "quò facilius", "anteuertendũ", "militũ", "Hæc omnia".
- **p. 61** (Granada PDF 34 right / image 71): head "LIBEP. TERTIVS. 67" in both (same misprinted R and page
  number); first line "gressi, de gentis more coniurant, se non nisi victores è prælio redituros. Si secus" in
  both; every line end the same (commu, Lauren-, nauigia, mediam, iuue, vtrumque, milites, tormenta, …
  interim); letters A, B, C at the same lines, F and catchword "Alphonsus" at the foot; "quòd ea nauigia",
  "è sulphureo", "militibus verò", "eo prȩlio sauciorũ", "à præda". No difference found.
- The Granada images are 1-bit and heavier in places (p. 61 blotchy), but p. 60 is clean and legible.

## p. 60

- 50 text lines, margin letters D (line 1), E (line 18), F (line 34), all at the right; no paragraph indent;
  catchword "gressi," (= p. 61's first word); no signature.
- Read into `granada/p60.tsv` (54 rows: page, 3 letters, 50 text) and `granada/p60.doubts.tsv` (19 doubts), leaf
  id **60070 as a placeholder** (no archive.org leaf exists).
- Continuity: p. 59 ends "ad-" + catchword "ducerent."; p. 60 begins "ducerent." and ends "fanum in-" +
  catchword "gressi,"; image 71 begins "gressi,". Nothing missing at either join.

## Against Cologne 1589 (hOCR canvases 67–68, normalized word compare)

The word sequence agrees throughout: no word of Florence missing in Cologne or added there. All other
mismatches are Cologne OCR noise (f for ſ, joined or split words, catchword doubled). Differences worth noting
(Cologne from OCR only; its images not checked):
- "exspectationem" (Florence, in full) / "exspectatione" (Cologne OCR; a tilde perhaps lost) — `wording` doubt.
- "in co præsidio" (l. 47): Florence prints what looks like c (sense: eo); Cologne's OCR also "co" — `wording` doubt.
- "voluntate" / "volūtate"; "fore vt" / "fore, vt"; "venturam. Sed" / "venturam Sed"; "ęque" / "æquè".
- Cologne adds accents Florence lacks: opportunè, tumultuosissimè, longè, primò, vidêre, planè, maximè, tulêre,
  adeò, cùm, præclarè, posuêre; Florence -q. and ii where Cologne has -que and ij.

## Doubts to look at

`p60.doubts.tsv`: two `wording` (exspectationem; co/eo), one `unclear` (a small dot after "accessu", left
out), stray mark before the period in "excitatis.", ę in "ęque" and "prę-", the no-hyphen line ends (instru=,
aggre=, co=), abbreviations (&, -q., tilde), and the accent list against Cologne.
