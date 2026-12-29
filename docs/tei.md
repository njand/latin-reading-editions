# The TEI subset

**Approved 2026-12-20** (`HUMAN.md` decided 7), with its four open points settled as recommended.

The elements the master copy uses, following `HUMAN.md` decided 5 (TEI as master) and 6 (*division.section*
references). Once approved, the pipeline's
check holds every master file to exactly this list, and adding an element means changing this file first.

Everything is TEI P5 in the TEI namespace (`http://www.tei-c.org/ns/1.0`), UTF-8, precomposed macron vowels. The
files are written so that a scholar's TEI tools can read them, but the pipeline does not need a schema validator:
Python's standard library parses them, and the check is a list of allowed elements and attributes (below) plus the
structural rules.

## Two layers, two files per division

Each division has a file in each layer, with the same section numbers in both:

| Layer | File | What it holds |
|---|---|---|
| The printed text | `works/<work>/text/orig/<div>.xml` | The base edition as printed (`brief.md`, The printed text): its lines, pages, margin letters, the printer's paragraphs, the author's marginal notes. Written once at the phase 1 gate from the approved read lines (`data/witnesses/read/<div>.read.tsv`, one row per printed line; the format is in `pipeline/orig.py`). |
| The reading text | `works/<work>/text/<div>.xml` | The edition: Gaffiot spelling, macrons, modern paragraphs and punctuation, the notes. Written at the phase 2 gate. |

The two layers need different structures. In Florence 1588 a printed paragraph can run for pages, and sections are
cut inside it (decided 6), so a section cannot be a container in the printed text. In the reading text, a section
holds one or more modern paragraphs and is never split by one (`brief.md`, Paragraphs).

- **In the printed text**, `<p>` is the printer's paragraph, and a section starts at an empty
  `<milestone unit="section" n="L1.12" xml:id="L1.12"/>` wherever it falls.
- **In the reading text**, a section is `<div type="section" n="L1.12" xml:id="L1.12">` holding its `<p>`s.

Pages and margin letters are recorded only in the printed text. A reading-text section finds its page through
its id, which is the id of the printed text's milestone. That way the page references are kept in one place.

## The elements

### Both layers

| Element | Use |
|---|---|
| `TEI`, `teiHeader`, `fileDesc`, `titleStmt`, `title`, `publicationStmt`, `p`, `sourceDesc`, `bibl`, `text`, `body` | The frame. The header is short: the work and division in `title`, "not yet published" in `publicationStmt`, the base edition and the scan in `sourceDesc/bibl`. The colophon's full credits are built from `editions.md` (`HUMAN.md` S4), not the header. |
| `div type="division" n="L1"` | The division (a book; the dedication). One per file, directly in `body`. |
| `head` | The author's heading of a division (*Liber primus*; *Philippo Regi Catholico*). In the printed text also the heading of a later part inside a division whose sections are numbered straight through (*Pars secunda*; `works/rougemont/HUMAN.md` R8), between two paragraphs; the reading text has it as its first section's `head`. In a division whose every section has a printed number and title (`headed` in `work.tsv`; `works/rossi/HUMAN.md` E5), each stands as a `head` right after its section's milestone, before its paragraphs. The printer's running heads are not recorded. In the reading text a section may also begin with one `head`, the author's title for it (*Icaria*, from the printed index; `works/icaria/HUMAN.md` decided 10). |
| `p` | A paragraph: the printer's in the printed text, a modern one in the reading text. |
| `foreign xml:lang="…"` | A word or phrase in another language (Portuguese `pt`, Greek `grc`, Arabic `ar`, Malay `ms` …), as `brief.md` says. Latinized forms inflected as Latin are not marked. In the read lines it is written `{code:…}` (Maffei decided 4; `pipeline/orig.py`). |
| `lg`, `l` | Verse, the author's own or quoted. In the reading text it stands between the paragraphs of its section, a stanza to each `lg`. The printed text keeps its lines as `lb` (*Icaria*). |
| `quote` | A quotation of another author (set in italics); its source goes in a note only where the reader needs it. |

Direct speech is **not** marked with an element: its quotation marks are characters in the reading text (“…”, ‘…’),
as `CLAUDE.md` says, and the printed text has none of its own (see the open point on Florence's marginal marks).

### The printed text only

| Element | Use |
|---|---|
| `pb n="15" facs="…"` | A page break before the page's first word: the printed page number (left out where the page has none) and the URL of the base edition's page image. A page read from another copy of the edition links to that copy's record instead (`data/witnesses/copies.tsv`), and the header's `bibl` names the copy. |
| `milestone unit="letter" n="B"` | The printer's margin letter (A, B, C in Florence), at the line it stands beside. |
| `lb` | A line break, so every word can be traced back to its line on the page. `lb break="no"` where a word runs on to the next line; `rend="hyphen"` if the page prints a hyphen there, `rend="none"` if it does not (Florence's *ve / nisses*). `rend="quote-mark"` on a line the printer marks with „ in the margin (open point 2); with a hyphen value too, the two are space-separated. |
| `milestone unit="section" n="L1.12" xml:id="L1.12"` | Where a section starts (decided 6). Section 0, a division's heading, is the `head`. |
| `note place="margin"` | The author's marginal note (`brief.md`, The author's own apparatus), at the line it stands beside. |

Abbreviations are written out with no markup (*studioq.* → *studioque*, *contextũ* → *contextum*), as `brief.md`
requires; each kind is listed in the transcription summary. Misprints stay as printed, with no markup. The reading
text has the correction, and the decision is recorded in `data/decisions/`.

### The reading text only

| Element | Use |
|---|---|
| `div type="section" n="L1.12" xml:id="L1.12"` | A section, holding its paragraphs. Section 0 is the division's `head`. |
| `note place="foot" n="1"` | A footnote, placed right after the word it explains (`brief.md`, Notes). |
| `ref target="#L3.4"` | A citation of another section inside a note: the only cross-reference `brief.md` allows. |

Nothing else is used: no `hi`, no `choice`/`sic`/`corr`, no `persName`/`placeName`. Names are made consistent in
the text itself (`brief.md`, Names). Each rule above is in `brief.md`, and this file only says how it is marked.

## Structural rules the check enforces

1. Each file holds one `div type="division"`, and its `n` is the division id in `work.tsv`.
2. Section numbers run 1, 2, 3 … with no gaps, the same in both layers, and each `xml:id` is unique within its file.
3. In the printed text, the first section milestone comes after the `head` and before the first word of text.
4. In the reading text, every word belongs to a section; `p` is never directly in the division.
5. In the printed text, every `pb` has a `facs`, and `pb`, `lb` and `milestone` appear only where the elements
   above allow them.
6. Only the elements and attributes listed here are allowed. Anything else fails the check.
7. A `head` stands directly in the division or, in the reading text only, in a section: at most one there, before its
   paragraphs.

## A worked example: the dedication's opening

The printed text, from Florence 1588 image 10 (read on the page image 2026-12-20). The drop capital *S* and the
small capitals that follow it are set as a normal word, as `brief.md` says.

```xml
<TEI xmlns="http://www.tei-c.org/ns/1.0">
  <teiHeader>
    <fileDesc>
      <titleStmt><title>Maffei, Historiarum Indicarum libri XVI: dedication (printed text)</title></titleStmt>
      <publicationStmt><p>Not yet published.</p></publicationStmt>
      <sourceDesc><bibl>Florence: Philippus Iuncta, 1588. Scan: archive.org bub_gb_zOibVyJgfdoC.</bibl></sourceDesc>
    </fileDesc>
  </teiHeader>
  <text><body>
    <div type="division" n="Ded">
      <pb facs="https://archive.org/download/bub_gb_zOibVyJgfdoC/page/n10_w1200.jpg"/>
      <head>PHILIPPO REGI <lb/>CATHOLICO.</head>
      <milestone unit="section" n="Ded.1" xml:id="Ded.1"/>
      <p><lb/>Superioribus annis,cum ad compo<lb break="no" rend="hyphen"/>nendas Lusitaniæ res, Olisiponem ipse ve<lb break="no" rend="none"/>nisses, Catholice Rex, hortata me tua est
      <lb/>Maiestas,vt inchoatam Henrici Regis no<lb break="no" rend="none"/>mine auunculi tui rerum Indicarum hi<lb break="no" rend="hyphen"/>storiam, pari alacritate studioque perseque<lb break="no" rend="none"/>rer. Feci quod iusseras: totumque contextum</p>
    </div>
  </body></text>
</TEI>
```

The reading text of the same passage. Its spelling, macrons and punctuation are illustrative only: none of them has
been through the phase 2 checks.

```xml
<TEI xmlns="http://www.tei-c.org/ns/1.0">
  <teiHeader>
    <fileDesc>
      <titleStmt><title>Maffei, Historiarum Indicarum libri XVI: dedication</title></titleStmt>
      <publicationStmt><p>Not yet published.</p></publicationStmt>
      <sourceDesc><bibl>Florence: Philippus Iuncta, 1588.</bibl></sourceDesc>
    </fileDesc>
  </teiHeader>
  <text><body>
    <div type="division" n="Ded">
      <head>Philippō rēgī Catholicō</head>
      <div type="section" n="Ded.1" xml:id="Ded.1">
        <p>Superiōribus annīs, cum ad compōnendās Lūsitāniæ rēs Olīsīpōnem ipse vēnissēs, Catholice rēx, hortāta
        mē tua est Majestās ut inchoātam Henrīcī rēgis nōmine, avunculī tuī, rērum Indicārum historiam parī
        alacritāte studiōque persequerer.<note place="foot" n="1">Henrīcus: …</note></p>
      </div>
    </div>
  </body></text>
</TEI>
```

## Open points (settled 2026-12-20 as recommended)

1. **The dedication's division id.** `Ded`, settled with M3 (`works/maffei/HUMAN.md` decided 3).
2. **Florence's marginal quotation marks.** On p. 217 (book 11) the printer sets „ in the left margin of each line of
   Silveira's speech, as an older way of marking quoted speech. **Recommendation:** record it in the printed text as
   `lb rend="quote-mark"` on each such line, since it is on the page and readers of the printed text may want it;
   the reading text has its own quotation marks instead. Alternative: treat it as printers' apparatus and leave it
   out (`brief.md`).
3. **Line breaks in the printed text** (`lb`). **Recommendation: keep them.** They tie each word to its line image,
   so a later check can quote the exact line, and they cost nothing in the reading text. Alternative: paragraphs
   only, which makes smaller files but means a doubtful word has to be found on the page again.
4. **A TEI export for scholars**, which S1's recommendation had planned, is no longer needed: the master files are
   already TEI. Phase 3 can publish them as they are.
