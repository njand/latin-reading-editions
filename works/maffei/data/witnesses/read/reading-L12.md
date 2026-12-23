# Reading book 12 on the page: the readers' brief

Book 11's brief (`reading-L11.md`, which carries the lessons of books 1–5) adapted to book 12, 2026-12-22: the
leaf range and file names changed, and book 12's own pages described under "Book 12's pages" below. The rules
are book 11's, unchanged. The readers of books 6–11 had not begun when this brief was written: their
lessons, when they come, belong here too.

Every line of Florence 1588's book 12 (archive.org `bub_gb_zOibVyJgfdoC`, images 237–262, pp. 228–253; no page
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
- The voted lines of the leaf, the starting draft: `data/witnesses/voted/L12.voted.tsv`, rows with `leaf` = N
  (columns `ocr` and `voted`; book 1's vote was about 91% right, `data/calibration/vote-L1.md`; books 2–12's are not
  scored).
- The doubts of the leaf: `data/witnesses/voted/L12.doubts.tsv`, rows with `leaf` = N: the words the voters read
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

`data/witnesses/read/L12/nNNNN.tsv` (N with four digits), UTF-8, tab-separated, with the header
`leaf	line	kind	text	mark`, one row per printed line in page order (format: `pipeline/orig.py`'s docstring):

| kind | text |
|---|---|
| `page` | the printed page number (first row of every leaf; empty text if the page prints none) |
| `title` | a line of the book's heading (*HISTORIARVM / INDICARVM / LIBER DVODECIMVS.*, first page only) |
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

`data/witnesses/read/L12/nNNNN.doubts.tsv`, header `leaf	line	kind	note`, for anything the next step should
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
  the nearer, the upper if neither is nearer, with an `other` doubt). On the book's first page (leaf 237) a letter
  beside the headpiece goes before the first title row, as on books 1–11's first pages (orig places it at the first
  text line); one beside the ornament under the title is placed by the rule above, as the page shows it. Letters
  of the facing page that show at the image's edge are not this page's.
- A large woodcut initial is part of its word (*PLVRA*, leaf 237), written whole, with an `other` doubt;
  headpieces, ornaments and tail-pieces are left out without a row.
- The format builds: the pilot's check (orig.build on the leaf's rows plus a closing row, then the TEI check)
  reports only "no section starts in the first paragraph", which is expected before the sections are cut.

## Book 12's pages, and what books 1–11 taught

- **Leaves 237–262** (pp. 228–253; `data/witnesses/leaves.tsv`): 26 images for 26 pages, none missing or misnumbered.
  Page = image − 9 throughout; the page number was seen on every image. No map or plate. If a page number is not the
  one due, keep it as printed with a `wording` doubt.
- **Leaf 237 opens the book** (p. 228, a verso; image seen): page number at the top left; a headpiece with margin
  letter *D* beside it at the right; the title *HISTORIARVM / INDICARVM / LIBER DVODECIMVS.* (three `title` rows); an
  ornament with *E* beside it at the right; then a woodcut *P* beside the first nine text lines, the first word printed
  *P* + *L V R A*: write *PLVRA*, with an `other` doubt. Margin letter *F* stands at the right beside about *ditare
  poterant …*. The page has 28 text lines, the last *res ceperat. Parauæ sunt populi ad Comorini seu Cori promontorium,
  imbelles*, then the catchword *ac* (no row). The Finis line and tail-piece of p. 227 show through, reversed, across
  several lines (around *magna illustrandi nominis* and *Antonio Galuano … appellabant*): read those at 3x. The draft
  has the title as `head` rows (1, 3, 4), garbles and doubles the first line (8–9), and has the 28 lines as rows 9–36:
  row 10 loses *rectæ in*, row 14 loses *illustrandi*, row 21 doubles *uersionem* and drops *dubie*, row 28 has *dit
  instituerant*, row 34 *as assignati*.
- **Leaf 262 ends the book** (p. 253; image seen; its running head is printed *LIB. DVODECIMVS.*): 26 text lines, set
  tapering in two runs (to *ipse,*, then from *repertus Castrio …* to *addidit.*), then *Libri duodecimi Finis.* (no
  row, an `other` doubt), a cross-shaped tail-piece, what looks like the signature *T* and the catchword *HISTO-* (no
  rows). Tapering is not a paragraph. Margin letters at the left: *A* beside line 1; *B* beside about *misit. Cęterum*;
  *C* below the text, beside the tail-piece, with no text line beside it (say so in a doubt). The page is heavily
  stained brown. The draft's rows 1–26 are the lines, but it loses the page's first word (*est;*, before *vniuerso*) and
  moves words between lines (rows 13, 18–21); row 27 is the Finis line. The voters' last pages (Cologne 259, Venice
  488, Antwerp 434) end book 12; Cologne 259 goes on into book 13's title and first lines, and none of those words
  belong on leaf 262.
- **The printer's „** in the left margin (look in both: book 11 has some at the right). The marks sit a little below the line they belong to, so count them:
  - Leaf 242, upper half (seen at about 1.5x): two marks, by that measure for *opus ministro non est …* and *ea fore
    persona …*, then, after a gap of two lines, six, for *Xauerius inquit, dignitatis …* to *nomo vocem inclusit …*.
    Which lines the first two belong to is not certain: a doubt.
  - Leaves 259–261, King John's letter: all down leaf 259 and leaf 260 (seen at 1x, not counted line by line) and the
    first six lines of leaf 261, to *fidimus. Almerini. viij. Idus Martias MDXLVI. Epistolam igitur*. The letter's
    heading is at the foot of leaf 258 (*Ioannes Rex, Ioanni Castrio Indiæ Prætori,*), where no printed mark was seen.
    The pale reversed “ down the right edge of leaf 258 are leaf 259's, showing through: not print.
  - Mark all those rows `quote`.
- **Hard pages**: leaf 238 is stained and its line-ends fade at the lower right (the last four lines, *reliquarum
  artium* to *arbitrabatur …*: a word after *arbitrabatur* is barely visible); leaf 239 is stained at the foot; leaf
  244's first lines are smeared double (line 1 looks like *neligentia*: check, a `wording` doubt if so); 248–249 and 262
  are stained; 254–257 have stains mostly in the margins. Read them at 3x, and doubt what the page does not show.
- **Non-Latin words** to look for, coded by the brief's rule, with a doubt wherever the ending or the language is not
  clear: *puluere Chia* (leaf 253 row 11: not inflected; Japanese by the context, `{ja:Chia}`); *Fotoques vocant* and
  *Camis appellant* (256 rows 45 and 47: Japanese gods' names, not clearly Latin forms); *canacapoli vocantur* (245 row
  34: *patrio sermone*, not clearly inflected); *Tensam appellant* (258 row 19: a region's name; **the draft garbles it
  as *ine T armis* and drops *appellant***). Latin endings, plain text: *Patangatini patrio sermone dicuntur* (238 row
  14), *Becos* (248 row 15), *fanones* (250 row 5), *nanguinatam appellant* (253 row 48), *quimonem vocant* (254 row 5),
  *Tonos* (254 row 42), *Bonzii* (255 row 18), *Meacum, Ximum, Xicocum* (251), *Amidam, Xacam* (256). *quos vulgo
  physicos … chirurgos* (242 row 37) is Latin.
- **The draft's traps, leaf by leaf** (from `L12.voted.tsv`, not checked on the images except as said):
  - **Catchwords and signatures as `text` rows**: 238 (row 51), 240 (52, *batuti*), 243 (51, *sui*), 244 (50), 245 (51,
    *fama*), 248 (51), 250 (51, and *huma-* at the end of row 50), 252 (54, *coin-*), 255 (50, *tius*), 256 (52), 258
    (51, *amico*). None gets a row; a voter word the vote put into a catchword row belongs to no line unless the page
    shows it in the last text line.
  - **Leaf 259** (the letter): the vote moved words between lines from row 2 on (*Goanis pacto* and others); rows 2–6,
    10, 28, 39 (*labefactari labefactari*) and 42 are the worst. Read the leaf wholly from the page.
  - **Garbled, doubled or overfilled lines**: 238 row 8 (*Mahometanis tanis*), row 35; 239 rows 26, 30, 49; 240 row 32
    (*semet semet*); 241 row 7; 242 rows 11, 19; 243 rows 7, 14, 15 (*æstuque æstuque*), 34; 244 row 8 (overfilled),
    row 48 (*ter ter*), row 49 (*ille ille*); 246 row 50 (*in . in*); 247 row 19 (*luce luce*); 248 row 1 (*ui, vt*),
    row 43 (*magis magisque*, perhaps printed so), row 50 (*publicum publicum*); 249 row 1 (*palam palam*), row 31 (*G
    Goam*, *cupido cupido*), row 41 (*Cola Colanum*), row 47; 250 rows 2, 29, 45 (*fine fine*); 252 row 53 (*fit.
    fit.*); 253 row 5 (*pyramidem idem*); 254 row 1 (*iuuentutem* before *sumunt*: the page prints *tutem*), rows 23,
    45, 47 (*appareant appareant*); 255 row 17; 256 row 47; 257 row 30, row 47 (*pro potestate a a pro poter*); 258 rows
    37, 42; 260 row 8, row 27 (*Signi Significauit*), rows 49, 53; 261 row 27 (*adeo. adeo*), row 33 (*vbi vbi*). Read
    each of these lines from the page. *se se* (leaves 239–241, 244, 246, 252, 260) is printed so at times: the page
    decides.
  - **Voter marks and OCR junk in the text**: *&£*, *8£*, *86*, *®*, *•*, *!* and stray *** throughout: none is print.
- **Books 8, 9, 10 and 11's drafts, for comparison**: their traps were the same kinds; `reading-L8.md` to `reading-L11.md` list them.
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
