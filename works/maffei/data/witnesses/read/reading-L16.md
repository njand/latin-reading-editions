# Reading book 16 on the page: the readers' brief

Book 15's brief (`reading-L15.md`, which carries the lessons of books 1–5) adapted to book 16, 2026-12-22: the
leaf range and file names changed, and book 16's own pages described under "Book 16's pages" below. The rules
are book 15's, unchanged. The readers of books 6–15 had not begun when this brief was written: their
lessons, when they come, belong here too.

Every line of Florence 1588's book 16 (archive.org `bub_gb_zOibVyJgfdoC`, images 321–342, pp. 312–333; no page
missing: see below) is read once on the page
image, and everything on the page is taken in that pass: the words, the paragraphs, the margin letters, the margin
notes, any non-Latin words. Readers work one leaf (page image) at a time, one reader after another, never two at
once (`CLAUDE.md`).

## What a reader is given, for leaf N

- The page image, cut for reading: `crop.ps1 -Leaf N -Out <dir>` (a helper outside the repo; on 2026-12-22 in
  the session scratchpad, `<scratchpad>\crop.ps1`,
  run as `powershell -NoProfile -ExecutionPolicy Bypass -File <that path> -Leaf N -Out <dir>`; it fetches the image
  from archive.org itself) writes fixed file names, so each reader crops into its own
  per-leaf folder (`<dir>` = a new folder for leaf N); it writes the page (`nN.jpg`, 1600 px wide), its halves (`h0`, `h1`) and eight strips at 2x (`z0`–`z7`: left and right halves of
  each quarter of the page, top to bottom).
- The voted lines of the leaf, the starting draft: `data/witnesses/voted/L16.voted.tsv`, rows with `leaf` = N
  (columns `ocr` and `voted`; book 1's vote was about 91% right, `data/calibration/vote-L1.md`; books 2–16's are not
  scored).
- The doubts of the leaf: `data/witnesses/voted/L16.doubts.tsv`, rows with `leaf` = N: the words the voters read
  otherwise than Florence's OCR, with each voter's reading.

The draft only saves typing: **the page decides every word**. Words the vote changed or inserted are the likeliest
to be wrong. What the pilot (leaf 26, p. 15) found the draft gets wrong besides words:
- **its line breaks**: the OCR sometimes groups the page's lines otherwise (on p. 15 four lines were cut at the
  wrong words); the page decides where each line ends;
- **accents and tildes**: the OCR and the vote drop them (*quòd*, *contrà*, *è*, *à*; *Ioãnes*, *vterẽtur*); look
  for them on the 2x strips in every line, a tilde above all, since it changes the word (*vterentur*, plural);
- **stray marks**: insertions, doubled words (*relictoq relictoque.*), voter punctuation;
- **dropped words**: on pp. 3–4 the draft left out whole printed words and phrases (*littori*, *illi dies*,
  *singulari Dei beneficio*, *cui a materia*); read every line of the page through, not only the draft's doubts.

## What a reader writes, for leaf N

`data/witnesses/read/L16/nNNNN.tsv` (N with four digits), UTF-8, tab-separated, with the header
`leaf	line	kind	text	mark`, one row per printed line in page order (format: `pipeline/orig.py`'s docstring):

| kind | text |
|---|---|
| `page` | the printed page number (first row of every leaf; empty text if the page prints none) |
| `title` | a line of the book's heading (*HISTORIARVM / INDICARVM / LIB. SEXTVSDECIMVS.*, first page only) |
| `letter` | a margin letter (A, B, C …), as a row just before the text line it stands beside |
| `note` | a marginal note, as a row just before the text line it stands beside, its words as printed |
| `text` | a line of the text, as printed |

`line` numbers the rows 1, 2, 3 … on the leaf. Running heads, catchwords and signatures are left out, without a row (the catchword and signature at a
page's foot included).

**A text line** holds the words exactly as the page prints them (`brief.md`, The printed text):
- spelling, u/v and i/j, æ and œ, capitals, accents (*verò*, *quòd*, *è*), punctuation and word division as
  printed, misprints included: never normalized, never corrected to the sense (*Barptolemæus* stays, with a
  `wording` doubt);
- word division: a clear space or a clear join is kept as printed (*Hercules ve*, *cùm que*); a space squeezed by
  the compositor's justification is not a join (*in cœlestium*, *quàm pridem* written as words even when the
  letters nearly touch);
- a gap inside one word is not a word division (*præ potentem* → *præpotentem*); a join with no space visible even
  at 3x is kept (*nullidum*, with a doubt);
- in a tightly set line (other gaps in it squeezed too) a missing gap counts as a squeeze, and the words are
  written apart (*sibi interim*), unless the pair is one the period also writes as one word (*nequid*, *quippequi*,
  *siquis*, *quamprimum*): those follow the page; one `other` doubt per leaf lists the squeezes;
- Florence's tilde often looks like an acute accent at 2x: over a vowel before a lost *m* or *n* (*orã*, *quidẽ*,
  *cõ-*) it is a tilde, written out; a hook-like speck under a letter where no *ę* belongs (under *s*, *t*, or the e
  of *neutro*) is a speck, left out with an `other` doubt (a hook joined to the e and shaped like the page's other ę is ę; a
  loose dot or stroke is a speck); letters of the facing page at the image's edge are not this page;
- marks added by hand in this copy (ink corrections, carets, underlining) are not the printed text: the type is
  read, and the hand's change is a `wording` doubt (p. 11: *quod*, with *a* added in ink above to make *quoad*,
  the other printings' reading);
- an accent is kept where the period's printers put one (*è*, *à*, *quòd*, *verò*, *contrà*, *partà*); a mark where
  none belongs (over *res*, over an i) is a stray mark, left out with an `unclear` doubt;
- *ę* (e with a hook, for æ) kept as printed (*prę= / clare*), also where no æ belongs (*iurę*, *Crucę*: a misprint,
  with a `wording` doubt); a mark that makes no letter or abbreviation (a hook
  under the c of *ac*, a dot over Z) is left out, with an `other` doubt; a broken or damaged sort is read as the
  letter it is (a B that looks like ß, a t like τ), with an `other` doubt; a letter that did not ink is read from
  its space and the sense, with an `unclear` doubt; show-through from the other side is not print;
- other abbreviations written out like the tilde, each noted once as `abbrev` (*qm̃* → *quoniam*; a p with a stroke
  through its descender → *per*; ꝓ, a p with a loop → *pro*; a q with a stroke through its descender → *qui*, or what the sense needs, with an
  `abbrev` doubt);
- punctuation: a mark whose shape is clear is kept even against the sense (*deuenere. quo*); a mark whose shape the
  image does not settle (a dot set tight against the next word: period or comma?) is read by the sense, with an
  `unclear` doubt;
- spacing set the usual way, whatever the compositor's spaces: one space between words, none before `, ; : . ?`
  or inside parentheses (*reiecerit ,arceatur .* → *reiecerit, arceatur.*);
- s for ſ (and every f checked on the page: f and ſ differ only by the crossbar);
- abbreviations written out: *&* → *et*, *-q.* / *-q;* → *-que*, a tilde → *m* or *n* (*tamē* → *tamen*,
  *orā* → *oram*); each kind of abbreviation met noted once in the doubts file (kind `abbrev`);
- a word broken at the line's end: the line ends in `-` if a hyphen is printed, `=` if none is printed (a hyphen
  blurred at the right edge into a comma-like shape is still a hyphen; one doubt per leaf lists them);
- a word or phrase in another language and not inflected as Latin: `{code:…}` (`works/maffei/HUMAN.md`
  decided 4; *lingua {ar:Mir}*; `und` when the language is not named); native terms with Latin endings are plain
  text; book 1's first case is p. 27, *Malabaricum {ml:betele}, seu {ar:Tambul} Arabicum*, the code taken from the
  language Maffei names beside the word (record a doubt when it is unclear whether a word is inflected as Latin);
- no `§`: sections are cut later, from the whole book (root `HUMAN.md` decided 6).

**mark** (text lines only, space-separated): `par` where the line starts a printed paragraph (indented, or the
first line after a short last line); `quote` where the margin carries the printer's „.

`data/witnesses/read/L16/nNNNN.doubts.tsv`, header `leaf	line	kind	note`, for anything the next step should
know (`line` is the row's number in `nNNNN.tsv`, counting the page, letter and note rows; the note quotes the word
as printed):
- `wording`: Florence and a voter differ in more than spelling (a word, a number, a name), or Florence looks
  misprinted against the sense: both readings (the printed text keeps Florence's);
- `unclear`: a word the image does not settle (stain, show-through, a broken letter), with what it most likely is;
- `abbrev`: a kind of abbreviation written out (first time on the leaf);
- `fs`: a word with f or s that would be a word the other way too (*fit*/*sit*, *fama*/*sama*), as read;
- `other`: anything else the page shows that the plan did not expect.

## Checks before a leaf is done

- The rows run from the first text line to the last with none missing or doubled (count the printed lines).
- Every word changed from the voted draft has been looked at on a 2x strip.
- Each margin letter and note sits before the line it stands beside (one that stands between two lines goes before
  the nearer, the upper if neither is nearer, with an `other` doubt). On the book's first page (leaf 321) a letter
  beside the headpiece goes before the first title row, as on books 1–15's first pages (orig places it at the first
  text line); one beside the ornament under the title is placed by the rule above, as the page shows it. Letters
  of the facing page that show at the image's edge are not this page's.
- A large woodcut initial is part of its word (*INTER*, leaf 321), written whole, with an `other` doubt;
  headpieces, ornaments and tail-pieces are left out without a row.
- The format builds: the pilot's check (orig.build on the leaf's rows plus a closing row, then the TEI check)
  reports only "no section starts in the first paragraph", which is expected before the sections are cut.

## Book 16's pages, and what books 1–15 taught

- **Leaves 321–342** (pp. 312–333; `data/witnesses/leaves.tsv`): 22 images for 22 pages, none missing or misnumbered.
  Page = image − 9 throughout; the page number was seen on every image (leaf 321's *312* is blurred). No map or plate.
  If a page number is not the one due, keep it as printed with a `wording` doubt.
- **Leaf 321 opens the book** (p. 312, a verso; image seen): page number at the top left; a headpiece with margin
  letter *D* beside it at the right; the title *HISTORIARVM / INDICARVM / LIB. SEXTVSDECIMVS.* (three `title` rows; the
  third is printed *LIB.*, not *LIBER*); an ornament with *E* beside it at the right; then a woodcut *I* beside the
  first nine text lines, the first word printed *I* + *NTER*: write *INTER*, with an `other` doubt. Margin letter *F*,
  blurred, stands at the right beside *meritisque tractari se …*. The page has 30 text lines, the last *sidium petunt.
  Ille sine mora instruit classem: impositisq. Lusitanorum millibus*, then the catchword *admodum* (no row). The draft
  has the title as two `head` rows (1–2) and a `text` row (5), scraps (3–4), and the 30 lines as rows 8–37; row 20 loses
  *exortæ*, and row 37 is garbled (*Ille mora infirmi cladem*).
- **Leaf 342 ends the book and the Histories** (p. 333; image seen): 46 text lines at full width (no tapering), from
  *claritatem Regi Mahometano …* to *formam speciemq. benefici, & mitis, ac vere Christiani Regis expresserit.*, then
  *Historiarum Indicarum Finis.* (no row, an `other` doubt: it closes the whole work, where the other books have *Libri …
  Finis.*); no tail-piece, signature or catchword seen. Margin letters at the left: *A* beside line 1; *B* beside about
  *Cruces adorari à popularibus iussit …*; *C* beside about *delegerat munus …*. The draft's rows 1–46 are the lines, row
  47 the Finis line; row 38 breaks early, and rows 14, 16, 30, 33 and 42 lose or double words. Leaf 343 is blank and 344
  is the title page of the *Selectae epistolae*, not part of this edition. The voters' last pages (Cologne 337, Venice
  626, Antwerp 550) hold nothing else. Their first, Cologne 315 and Antwerp 518, have the end of book 15 above book 16's
  title: none of that belongs on leaf 321.
- **The printer's „** in the left margin (seen at 1x to 1.5x). The marks sit level with their lines or a little below:
  - leaf 329: the first four lines, *Andream paucosque superstites, voce suprema: Vos quidem …* to *nuntiate quo loci mea
    me maritumque delicta …*;
  - leaf 331: three lines, *Vos quidem arbitratu vestro, carnifices …*, *animas certe non prohibebitis …* and *dant. Per
    hunc modum mactati plerique …*;
  - leaves 333–336, Ignatius's letter to King Claudius: leaf 333 from its eleventh line, *ditatione ad Claudium Regem
    scripsit litteras …*, to the foot; all of leaves 334 and 335; leaf 336 from the first line to *ac vires pro sua
    infinita bonitate suppeditet. Romæ vij. Kalen. Martias* (the next line, *M. D. LV. Hæ litteræ …*, has none).
  - Mark all those rows `quote`. In the draft the marks stand inside the text (*„*, *,,*, *”*, *’’*, *»*), sometimes in
    mid-line or at a line's end (333 rows 21, 29, 37, 41; 335 rows 8, 26, 41): none belongs to the text. The pale
    reversed “ at the right of leaf 337 are leaf 336's, showing through: not print. Look in both margins of every leaf.
- **Margin letters give way to the „.** On leaf 334 no *A*, *B* or *C* was seen, and on leaf 336 only *C* (beside
  *quamliberaliter instruebat …*). Write only the letters the page shows, with an `other` doubt on each of the two.
- **Hard pages**: leaves 324, 325, 330 and 331 are brown over the whole text block, and 322–323 and 332–333 are stained
  in the inner margins; the parts looked at closely were legible. Read them at 3x.
- **Non-Latin words** to look for, coded by the brief's rule, with a doubt wherever the ending or the language is not
  clear: *Abuna (sic enim Aegyptios Antistites vocant)* (leaf 337 row 31: not inflected where the case can be told; the
  language is not named, *Aegyptios* is the people); *lenunculos, quos vocant cialatones* (324 row 39: a Latin ending,
  plain text). *gubernatorem maximum appellant* (338 row 20) is Latin. *IESV* and *IESVS* are set in spaced capitals
  (leaves 333–335; *IE- / SV* is broken across lines on 333): as printed, without the spaces.
- **The draft's traps, leaf by leaf** (from `L16.voted.tsv`, not checked on the images except as said):
  - **Catchwords and signatures as `text` rows**: 322 (row 53, *D d niuit-*), 326 (52, *D d Mcnfis*), 334 (50, *E e
    nere*), 336 (50, *Ec » 8i &-*: the page has the signature *Ee 2* and the catchword *& Lu-*), 337 (50, *a - Dei*).
    None gets a row; a voter word the vote put into a catchword row belongs to no line unless the page shows it in the
    last text line.
  - **Garbled, doubled or overfilled lines**: 324 row 47 (*tra traducere*), row 50 (*ca, ca*); 325 row 21 (*magis
    magisq.*, perhaps printed so); 326 row 21 (*Tre Tredecim*); 327 row 3 (*dein, dein*), row 49 (*exhau exhaustos*); 328
    row 4, row 10 (*fons fons*), row 35, row 39 (*fidei fidei*), row 45 (*obniti obniti*); 329 row 7 (*cumque, cumque*),
    row 8 (*cura cura*), row 47 (*immunitatibus unitatibus*), row 50; 330 row 48 (*nec necopinata*); 331 row 20 (*beat
    beatitudinis*), row 24; 332 row 19 (*Ecclesiæ Ecclesiæ*); 333 row 1, row 14 on (*galix*, *nns*), row 18 (overfilled,
    *IESV* doubled), row 21 (*tes tes*), row 29 (*que que*), rows 34–37, 40, 44 (overfilled), 46, 50; 334 row 14 (*IESVS
    IESVS Do*), row 15 (*Vicario Vicario*), row 32 (*extra q quam*), rows 41, 42 (*tanta tanta*); 335 rows 2–4 (row 4
    *Defini : Definimus*), row 8 (*lem lem*), row 12–13 (*nul- / nulla*), 24–26 (*fine fine*), 40; 336 row 5 (*tum tum*),
    row 27 (*tu tu*, *tem temporalia*); 337 row 22 (*dis disputandi*), row 45 (*ille ille*); 338 row 25 (*capitibus
    ibus*), row 28 (*veterum terum*), row 32 (*paratu paratum*), row 49 (*atque atque*); 339 row 9 (*Goano Goano*), row
    33 (*difficili cili*), row 40 (*quippe quippe*), row 50; 340 row 1 (*perpetua* lost: the page begins *perpetua serie*),
    row 6 (*que que*); 341 row 6 (*in In-*). Read each of these lines from the page.
  - **Margin letters inside text rows**: rows that start with *^*, *®*, *■* or *•* (322 row 2; 328 rows 8, 28; 330 rows
    45, 50; 332 row 18; 338 rows 1, 18; 342 row 18, *g*) may have garbled a margin letter there: place letters by the rule
    above.
  - **Voter marks and OCR junk in the text**: *&£*, *8£*, *86*, *®*, *•*, *!* and stray *** throughout: none is print.
- **Books 8 to 15's drafts, for comparison**: their traps were the same kinds; `reading-L8.md` to `reading-L15.md` list them.
- **Book 5's lessons** (from its readers' doubts, `read/L5/`, 2026-12-22):
  - The draft's accents are lost more often than not: *è*, *à*, *Porrò*, *quòd* restored from the page.
  - *ę* and *æ* are each kept as printed against the draft's choice (*curę*, *iniurię*, but *compulsæ*,
    *opportunæ*, *magnificæ* where the draft has *e*).
  - Commas, periods and capitals the draft loses or invents (*Iam, de*; *intercluderet. Igitur,*; *seu ficte,
    seu*), and stray voter marks (*£*, *&£*, a doubled scrap *ab rat Rege*): read the punctuation from the page.
  - A gap inside a word is not a division (*expedit ionibus*, *e xempta*; the draft doubled *exempta exempta*).
- **Book 4's lessons** (from the first reader, leaves 79–82, 2026-12-22; the other book 4 readers were still at
  work when book 5's reading started):
  - The draft dropped words on every page (*disiunctos*, *tamdiu*, *terræ spatio transuehi*, *potuisse*, *terga
    sibi*) and doubled or garbled others (*Regem Regem*, *natus nactus*, *S Sarmata*, OCR stars): read every line
    through against the image.
  - The draft broke lines wrongly on three of four pages: the page decides every line end.
  - Stray marks in this copy look like accents or tildes where none belongs (*Campsoném*, *futurúm*, *omeñ*,
    *nuñc*), and specks can make i look like j and e like ę: leave them out, each with a doubt.
  - Damaged sorts: an *a* printing like a colon, *m* like *ih*, *E* like *F*; read by shape and sense, with a doubt.
  - The printer's „ in the margin marks quoted speech (Almeida's on p. 72): mark those rows `quote`.
  - œ is printed in *mœnia*, *fœda*; *æ* where *œ* is due (*cæptum*) and *ę* (*Gręca*) are kept as printed.
  - A point where the sense wants a comma is kept as printed when the page clearly prints a point, with a doubt;
    a stop that cuts a sentence may be an abbreviation's point (*-q.*: book 2 p. 48 *ornauitq. Regis*).
  - A word in another language is coded by the brief's rule; where the language is uncertain (*lingua {ar:Mir}*,
    said of a Persian) say so in a doubt.
- **Book 3's lessons** (`read/L3/`):
  - **ii, not ij**: where the page prints *ii* the printed text keeps it (*iniuriis*, *prælii*, *iniiciunt*,
    *præmiis*, *sagittariis*); the draft often has the voters' *ij*. Read each from the page.
  - **æ where œ is due, ę where no æ is due**: *cæpta*, *cæptum* (for cœpta), *sinę*, *abundantę*, *nominę*,
    *cęcidit*: kept as printed, each with a `wording` doubt; and *ę* for æ throughout (*pręfecto*, *cęteri*).
  - **Turned and wrong sorts**: *Qnam* (n for u), *nou* (u for n), *cò* for *eò*, *respne-*, *ttaduceret*,
    *præteriro*, *duodecjm*: read as printed, checked at 3x or more, with a `wording` doubt.
  - **Words the draft drops or adds**: book 3's draft lost *aluei*, *prospere*, *Siagrum*, *studium* and doubled
    words (*tanto tantopere*, *dammodo modo*); a running head became a text line of the voters' words (leaf 71).
  - **Punctuation as printed**: periods against the sense whose shape is clear at 3x–4x are kept (*genere. et*,
    *animus. ac*); semicolons and question marks the draft lost are restored from the page.
  - **Letterspaced capitals** are written solid (*M A R I AE* → *MARIAE*, *V I I I.* → *VIII.*).
  - **A final tilde** is written out (*Turumbacũ* → *Turumbacum*; the draft drops it, *Turumbacu*).
  - **A clear space** between parts the voters join is kept (*ipsi met*, *iras ue*, *se se*).
- **Book 2's lessons**:
  - crop.ps1 writes fixed file names: each reader crops into its own per-leaf folder, never a shared one.
  - Helper scripts too go in the reader's own subfolder, under a name no other reader uses: in book 5, readers
    working at once overwrote each other's `mk.py` and `zoom.ps1` in the shared scratch folder.
  - The catchword and signature at a page's foot are left out without a row.
  - A margin letter standing between two lines goes before the nearer line, with an `other` doubt.
  - *ę* is kept as printed.
  - The facing page's margin letters show at the image's edge and are not this page's.
  - Misprints are read as printed, checked at 2x, with a `wording` doubt: book 2 found *integrara*, *præteruchi*,
    *namis*, *cò* for *eò*, *Barptolemæo*.
- **Book 1's lessons, kept**:
  - *Libri … Finis.* is a printer's mark: left out without a row, with an `other` doubt (as on p. 29).
  - The draft's line count is not the page's: it counts catchwords and signatures as lines at times, and breaks
    the last page's tapering lines otherwise. Count the printed lines and reconcile the count with the draft's,
    saying in a doubt where they differ.
  - Every rule above applies from the first leaf.
  - Misprints against the sense are read as printed, checked at 2x, with a `wording` doubt (book 1 found *Guius*,
    *iurę*, *Crucę*, *inueruallo*, *quotamnis*, *luoctuosa*, *parno*), and ink added by hand in this copy is not the
    printed text (p. 11's *quod* / *quoad*).
  - Gold files and the draft were both wrong in places the image settled (*vterẽtur*, *quæsijssent*, *exscen-*,
    *iisdem*): trust only the image.

Book 1's pilot, leaf 26, read by Claude on 2026-12-21: 50 text lines, 3 margin letters, 10 doubts. Against the gold file of
the same page (`calibration/gold/florence-1588-n0026.txt`, made for scoring, with *&* and *q.* kept) the words
differ in eight places, all checked on the image: four tildes written out, two accents the gold did not record, one
line-end without a hyphen, and *cùm que* for the gold's *cumque*. In one place the gold was wrong (*vterẽtur*: the
page prints *vterẽtur*).
