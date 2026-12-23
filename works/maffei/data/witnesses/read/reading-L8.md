# Reading book 8 on the page: the readers' brief

Book 7's brief (`reading-L7.md`, which carries the lessons of books 1–5) adapted to book 8, 2026-12-22: the
leaf range and file names changed, and book 8's own pages described under "Book 8's pages" below. The rules
are book 7's, unchanged. The readers of books 6 and 7 had not begun when this brief was written: their
lessons, when they come, belong here too.

Every line of Florence 1588's book 8 (archive.org `bub_gb_zOibVyJgfdoC`, images 154–178, pp. 144–168; no page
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
- The voted lines of the leaf, the starting draft: `data/witnesses/voted/L8.voted.tsv`, rows with `leaf` = N
  (columns `ocr` and `voted`; book 1's vote was about 91% right, `data/calibration/vote-L1.md`; books 2–8's are not
  scored).
- The doubts of the leaf: `data/witnesses/voted/L8.doubts.tsv`, rows with `leaf` = N: the words the voters read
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

`data/witnesses/read/L8/nNNNN.tsv` (N with four digits), UTF-8, tab-separated, with the header
`leaf	line	kind	text	mark`, one row per printed line in page order (format: `pipeline/orig.py`'s docstring):

| kind | text |
|---|---|
| `page` | the printed page number (first row of every leaf; empty text if the page prints none) |
| `title` | a line of the book's heading (*HISTORIARVM / INDICARVM / LIB. OCTAVVS.*, first page only) |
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

`data/witnesses/read/L8/nNNNN.doubts.tsv`, header `leaf	line	kind	note`, for anything the next step should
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
  the nearer, the upper if neither is nearer, with an `other` doubt). On the book's first page (leaf 154) a letter
  beside the headpiece goes before the first title row, as on books 1–7's first pages (orig places it at the first
  text line); one beside the ornament under the title is placed by the rule above, as the page shows it. Letters
  of the facing page that show at the image's edge are not this page's.
- A large woodcut initial is part of its word (*DVM*, leaf 154), written whole, with an `other` doubt;
  headpieces, ornaments and tail-pieces are left out without a row.
- The format builds: the pilot's check (orig.build on the leaf's rows plus a closing row, then the TEI check)
  reports only "no section starts in the first paragraph", which is expected before the sections are cut.

## Book 8's pages, and what books 1–7 taught

- **Leaves 154–178** (pp. 144–168; `data/witnesses/leaves.tsv`): 25 images for 25 pages, page = image − 10
  throughout. The page number was seen on every image (*153* on leaf 163 is faintly inked but read as due). The
  vote's text runs on across every page break, so no page is missing or repeated in this scan. Read the page number
  as printed, and if it is not the one due (image − 10), keep it as printed with a `wording` doubt.
- **Leaf 154 opens the book** (p. 144, a verso; image seen): page number *144* at the top left; a headpiece with
  margin letter *D* beside it at the right; the title *HISTORIARVM / INDICARVM / LIB. OCTAVVS.* (three `title`
  rows); an ornament with *E* beside it at the right; then a pictorial woodcut *D* beside the first nine text
  lines, the first word printed *D* + *VM* in spaced capitals: write *DVM*, with an `other` doubt. Margin letter
  *F* stands at the right beside *bus tantum argumentis è mathematica supputatione …*. The page has 30 text lines,
  the last *terram incolunt homines immani … statura, efferis*, then the catchword *moribus,* (no row). **The
  draft lacks the page's first nine lines** (from *VM hæc apud Indos* to *ctari se questus, ad opulentiorem
  Caroli Cæsaris Castel-*: the OCR lost the lines beside the woodcut) and starts at the tenth with the vote's
  *alia Regis aulam* (the page's *læ Regis aulam transiit*); it makes the title two `head` rows (2–3), puts the
  catchword in a `margin` row (27, *mor ibus.*) and row 25 (*LlB. efferis.*) is a scrap with a voter word in it:
  read leaf 154 wholly from the page, the draft only from its tenth line. Lines seen at 1x: *quod in India sub
  Albu / quercio*, *Profecto, si à fortibus*, *negotio è Peruana*, *exsurgũt.* (written out *exsurgunt*).
- **Leaf 178 ends the book** (p. 168; image seen): a full-width last page of 35 text lines, from *in Cambaiam,
  Diumq. meditatur; cũ non toto biennio …* to *gis ac studium, solenni cum adoratione, & pedum osculo detulit.*,
  then *Libri octaui Finis.* (no row, an `other` doubt, as for *Libri septimi Finis.*), a tail-piece and the
  catchword *HISTO-* (no rows). Margin letters *D*, *E*, *F* stand in the right margin (beside the first line,
  beside *spinis piscium pro ferramentis vtuntur …*, and beside *mo in terris Dei Vicario …*). Seen at 1x:
  *M.D.XXVI.*, *Arquicũ*, *redactę*, *Bononię*, *Cęsar*. The draft makes *Libri Octaui Finis* a `text` row (38,
  capitalized by the vote: the page prints *octaui*), and rows 39–46 (*Menesio v- / ita functo*, *MISTO.* and
  OCR junk) are show-through of p. 169 and the catchword, with voter words put into them: no rows. The voters'
  last pages (Cologne 175, Venice 343, Antwerp 313) end book 8; Cologne 175 and Antwerp 313 go on into book 9's
  title and first line, and Cologne 150 holds the end of book 7 above book 8's beginning: none of those words
  belong on leaves 154 or 178.
- **Non-Latin words** to look for: *vulgo terradas vocant* (leaf 161 row 36: Portuguese, not inflected as Latin);
  *quem Xebandaram vocant cum terradis* (165 row 1: *Xebandaram* has a Latin ending, *terradis* too: plain text,
  with a doubt); *Sanctum Iacobum appellant* (162 row 45: Latin); *Cingalas* (157 row 2), the names of the
  Patagonian and Moluccan episodes, and the inscription *prisca gentis lingua* (169 row 40: Maffei gives no
  words of it, as far as the draft shows). Code by the brief's rule.
- **The draft's traps, leaf by leaf** (from `L8.voted.tsv`, not checked on the images except as said):
  - **Catchwords and signatures as `text` rows**: the last row of leaves 157 (*c 9*), 158 (*1 sin,*: the vote put
    a voter word into it), 160 (*• ■ A* creto*), 161 (*buin*), 162 (*•iii ' cum■ cum, dclperatis*), 167 (*<>. . a O
    vanis*), 174 (*nauali*) and 155 (*\* N , euentus*), 156 (*' • bentibus*). On other leaves the catchword is
    marked `foot` or `margin`. None gets a row; a voter word the vote put into a catchword row belongs to no line
    unless the page shows it in the last text line.
  - **A catchword's words put into the last text line**: leaf 176 row 50 ends *proficisci iubet interea classi
    ornandæ operam dabat .*: the words after *iubet* look like the vote's filling from the catchword and p. 167;
    and leaf 177 row 2 (*ipse interea classi ornandæ* operam vt cum primum se aperuisset flet*) drops the OCR's
    *dabat* and doubles *flet*. Read both lines from the page.
  - **Garbled, doubled or overfilled lines**: 155 row 33 (*magis magisq.*: may be printed so), row 45 (*in in-*);
    156 row 7 (*maior maiorq.*: may be printed so), row 15 (*nau nauibus*), row 22 (*diffringitur.altera altera*);
    161 row 32 (*Corream Corream*); 162 row 16 (*cont continentur*), row 25 (*tendit, tendit.raptim*), row 33 (*ij
    ij*); 163 row 48 (*pa passuum circ circiter*); 164 row 26 (*iubet.cum. cum ad oram oramarccmq.*); 167 row 11
    (*deie deiecere*), row 15 (*Armuzia Armuzia.eo.*); 169 row 28 (*sacerdotibus ibus*); 170 row 39
    (*tranfilsetihuic huic*, *8c &*); 171 row 15 (*alios aliosq.*: may be printed so), row 34 (*de de*), row 50 (*S
    Somatra Somatra*); 172 row 17 (*circumucntosaduenas aduenas*); 174 row 40 (*Calecutano utano*); 175 row 30
    (*vbi vbihottis*); 176 row 40 (*reuin reuinctas*); 177 row 8 (*sublime sublime iacta acta*), row 9 (*eiusmodi
    eiusmodi*), row 16 (*fefelli fefelliflet*), row 23 (*fulphurcipulueris pulueris*); 178 row 15 (*simplicitate
    itate*). Read each of these lines from the page. *se se* (leaves 176, 177) is printed so at times: the page
    decides.
  - **Voter marks and OCR junk in the text**: *&£*, *8£*, *®*, *•*, *^* and stray *** throughout: none is print.
  - **Margin letters inside text rows**: rows that start with a stray capital or mark (*K desperatis*, 163 row 1;
    *£ xxt c nanali*, 167 row 1; *r'H bentibus*, 157 row 1; *•fi . ereto*, 161 row 1): a margin letter, a speck
    or the vote's garble of a catchword, not text; place letters by the rule above.
  - **Tildes**: the draft keeps some (*etiã*, *tanquã*) and drops others; leaf 178 prints *cũ* and *Arquicũ*,
    leaf 154 *exsurgũt* (seen): write each out.
- **Book 7's draft, for comparison**: its traps were the same kinds (catchwords as rows, a running head filled
  with voter words on leaf 137, doubled words, show-through on the last page); `reading-L7.md` lists them.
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
