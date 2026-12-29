"""The printed text: a division's read lines → text/orig/<division>.xml, TEI as docs/tei.md sets it out.

The read lines are phase 1's reading, one row per printed line, in
works/<work>/data/witnesses/read/<division>.read.tsv with the columns leaf, line, kind, text, mark:

  kind    text     a line of the text, as read on the page (brief.md, The printed text: s for ſ,
                   abbreviations written out, the rest exactly as printed)
          title    a line of the division's heading (several title rows make one head, broken by lb); after the text
                   has begun, the heading of a later part (Rougemont's PARS SECVNDA), a head of its own there. In a
                   `headed` division (work.tsv) a title line that begins with the next section's roman number
                   (Rossi's `XXXI. Monitis …`) starts that section, and the number and title are its head
          page     the printed page number of the leaf (text; empty if the page has none); first row of a leaf
          letter   the printer's margin letter (text: A, B, C …), beside the next text line
          note     the author's marginal note, beside the next text line
  text    a text line may hold `§` where a section starts (before the section's first word; decided 6).
          It ends in `-` if the page prints a hyphen and the word runs on to the next line, in `=` if the word
          runs on with no hyphen printed (Florence's *ve / nisses*).
          A word or phrase in another language is written in braces with its language code (Maffei decided 4):
          `lingua {ar:Mir}, hoc est dux`; `und` where the language is not known; a span broken over a line is
          closed and reopened (`{und:Ca-}` / `{und:bim}`). Any other brace is refused (the OCR has stray ones).
  mark    on a text line, space-separated: `par` where the printer starts a paragraph, `quote` where the
          margin carries the printer's „ (docs/tei.md, open point 2).

A page missing from the base scan is read from another copy of the same edition, under a leaf number of 10000 or
more that is no image of the base scan. Its row in works/<work>/data/witnesses/copies.tsv (leaf, page, copy, link)
gives the page break its link and the header the copy's name.

Sections are numbered 1, 2, 3 … in order of their `§` (or on from the division's `first` in work.tsv); section 0 is the
heading. The file is written once, at
the phase 1 gate; after that it is changed only by accepted review items (CLAUDE.md)."""

import re
from xml.sax.saxutils import escape, quoteattr

from pipeline import archive, paths, tei, tsv

TEI_NS = "http://www.tei-c.org/ns/1.0"


def read_path(work, division):
    return paths.witnesses(work) / "read" / f"{division}.read.tsv"


def path(work, division):
    return paths.text(work) / "orig" / f"{division}.xml"


def copies(work):
    """The pages read from another copy of the base edition: leaf → its row in copies.tsv ({} if there is none)."""
    source = paths.witnesses(work) / "copies.tsv"
    return {int(row["leaf"]): row for row in tsv.read(source)} if source.exists() else {}


def header(work, title, others=()):
    base = work.base
    more = "".join(f"; p. {escape(row['page'])} from {escape(row['copy'])}, {escape(row['link'])}" for row in others)
    return (f'<TEI xmlns="{TEI_NS}">\n  <teiHeader>\n    <fileDesc>\n'
            f"      <titleStmt><title>{escape(work.author)}, {escape(work.title)}: {escape(title)} "
            f"(printed text)</title></titleStmt>\n"
            f"      <publicationStmt><p>Not yet published.</p></publicationStmt>\n"
            f"      <sourceDesc><bibl>{escape(base.note.split(";")[0])}. Scan: {escape(base.library)} {escape(base.volume)}{more}."
            f"</bibl></sourceDesc>\n    </fileDesc>\n  </teiHeader>\n")


def facs(work, leaf, others):
    if leaf in others:
        return others[leaf]["link"]
    if leaf >= 10000:
        raise ValueError(f"leaf {leaf} is no image of the base scan and has no row in copies.tsv")
    if work.base.library == "archive":
        return archive.page_image_url(work.base, leaf)
    from pipeline import mdz
    return mdz.image_url(work.base, leaf)


FOREIGN = re.compile(r"\{([a-z]{2,3}(?:-[A-Za-z0-9]+)*):([^{}§]+)\}")


def markup(text, where=""):
    """Escape a read line's text for XML, its {code:…} spans made <foreign xml:lang="code">. A brace outside a
    well-formed span raises ValueError."""
    out, at = [], 0
    for m in FOREIGN.finditer(text):
        out.append(escape(text[at:m.start()]))
        out.append(f'<foreign xml:lang={quoteattr(m.group(1))}>{escape(m.group(2))}</foreign>')
        at = m.end()
    out.append(escape(text[at:]))
    rest = FOREIGN.sub("", text)
    if "{" in rest or "}" in rest:
        raise ValueError(f"{where}: a brace outside a {{code:…}} span: {text!r}")
    return "".join(out)


def roman(number):
    """31 → XXXI."""
    out = ""
    for value, sign in ((1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
                        (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")):
        out += sign * (number // value)
        number %= value
    return out


def build(work, division, rows):
    """The printed text's TEI for one division, from its read-line rows. Raises ValueError on rows that cannot
    make a valid file (a § before the heading ends, a run-on at the division's end, an unknown kind)."""
    note = re.sub(r"\s*\([^)]*\)", "", dict(work.divisions).get(division, division))
    others = copies(work.name)
    used = [others[leaf] for leaf in sorted({int(row["leaf"]) for row in rows} & set(others))]
    out = [header(work, note, used), f'  <text><body>\n    <div type="division" n="{division}">\n']
    head, body, section = [], [], 0
    in_p, pending, last_leaf, join, head_join = False, [], None, None, False
    later = False                                   # inside a later part's head, or a section's own
    headed, broken_title = division in work.headed, False
    half, title_leaf = [], None                     # a half-title's lines; the leaf of the last title line
    for row in rows:
        kind, text, leaf = row["kind"], row.get("text", ""), int(row["leaf"])
        marks = set(row.get("mark", "").split())
        if leaf != last_leaf:
            page = text if kind == "page" else ""
            target = body if (body or not head and kind != "title") else head
            target.append(f'<pb{" n=" + quoteattr(page) if page else ""} facs={quoteattr(facs(work, leaf, others))}/>')
            last_leaf = leaf
            if kind == "page":
                continue
        if kind == "page":
            raise ValueError(f"leaf {leaf}: a page row must be the leaf's first")
        if later and kind != "title":
            body.append("</head>\n      ")
            later = False
        if headed and kind == "title" and re.match(r"[IVXLCDM]+\.", text):      # a section with its own heading
            number = work.first.get(division, 1) + section
            if not text.startswith(roman(number) + "."):
                raise ValueError(f"leaf {leaf}: section {roman(number)} expected, not {text!r}")
            if later or join:
                raise ValueError(f"leaf {leaf}: {text!r} starts inside a heading or a broken word")
            if in_p:
                body.append("</p>\n      ")
                in_p = False
            section += 1
            body.append(f'<milestone unit="section" n="{division}.{number}" xml:id="{division}.{number}"/>\n      <head>'
                        + markup(text.removesuffix("-"), f"leaf {leaf}"))
            later, broken_title = True, text.endswith("-")
            continue
        if headed and kind == "title" and later:
            body.append(('<lb break="no" rend="hyphen"/>' if broken_title else "<lb/>")
                        + markup(text.removesuffix("-"), f"leaf {leaf}"))
            broken_title = text.endswith("-")
            continue
        if kind == "title" and section:
            if text.endswith("-"):
                raise ValueError(f"leaf {leaf}: a word broken over the lines of a later heading")
            if in_p:
                body.append("</p>\n      ")
                in_p = False
            body.append(("<lb/>" if later else "<head>") + markup(text, f"leaf {leaf}"))
            later = True
            continue
        if kind == "title":
            if title_leaf not in (None, leaf) and not head_join and all(b.startswith("<pb") for b in body):
                half, head = head, []
            title_leaf = leaf
            broken = head_join and '<lb break="no" rend="hyphen"/>'         # AU- / STRIÆ: a word run over the line
            head_join = text.endswith("-")
            head.append((broken or ("<lb/>" if head and not head[-1].startswith("<pb") else ""))
                        + markup(text.removesuffix("-"), f"leaf {leaf}"))
            continue
        if kind == "letter":
            pending.append(f'<milestone unit="letter" n={quoteattr(text)}/>')
            continue
        if kind == "note":
            pending.append(f'<note place="margin">{markup(text, f"leaf {leaf}")}</note>')
            continue
        if kind != "text":
            raise ValueError(f"leaf {leaf} line {row['line']}: unknown kind {kind!r}")
        line = text.rstrip()
        rend = []
        if join == "-":
            rend.append("hyphen")
        elif join == "=":
            rend.append("none")
        if "quote" in marks:
            rend.append("quote-mark")
        lb = "<lb" + (' break="no"' if join else "") + (f' rend="{" ".join(rend)}"' if rend else "") + "/>"
        join = line[-1] if line.endswith(("-", "=")) else None
        if join:
            line = line[:-1]
        where = f"leaf {leaf} line {row['line']}"
        if headed and (not section or "§" in line):
            raise ValueError(f"{where}: in a headed division each section starts with its heading")
        pieces = line.split("§")
        parts = [markup(pieces[0], where)]
        for piece in pieces[1:]:
            section += 1
            sid = f"{division}.{work.first.get(division, 1) + section - 1}"
            parts.append(f'<milestone unit="section" n="{sid}" xml:id="{sid}"/>' + markup(piece.lstrip(), where))
        content = "".join(parts)
        if "par" in marks or not in_p:
            if in_p:
                body.append("</p>\n      ")
            # a section that starts the paragraph stands before it (docs/tei.md, rule 3)
            if content.startswith("<milestone unit=\"section\""):
                end = content.index("/>") + 2
                body.append(content[:end] + "\n      ")
                content = content[end:]
            body.append("<p>")
            in_p = True
            sep = ""
        else:
            sep = "" if lb.startswith('<lb break="no"') else "\n      "
        body.append(sep + lb + "".join(pending) + content)
        pending = []
    if join:
        raise ValueError(f"{division}: the last line runs on (ends in {join!r})")
    if later:
        raise ValueError(f"{division}: ends in a heading")
    if in_p:
        body.append("</p>")
    if half:                                        # a title on a page of its own (PARS PRIMA) is a head of its own, after its page break
        first = body.pop(0)
        out.append(f"      {first}\n      <head>{''.join(half)}</head>\n")
    if head:
        pb = [h for h in head if h.startswith("<pb")]
        words = [h for h in head if not h.startswith("<pb")]
        if half:
            pb.append(body.pop(0))
        out.append("      " + "".join(pb) + ("\n      " if pb else "") + "<head>" + "".join(words) + "</head>\n")
    out.append("      " + "".join(body) + "\n    </div>\n  </body></text>\n</TEI>\n")
    return "".join(out)


def write(work, division):
    """Write text/orig/<division>.xml from the read lines, after checking it. Never overwrites an approved file."""
    target = path(work.name, division)
    if target.exists():
        raise SystemExit(f"{target} exists: the printed text is approved and changes only through review items")
    xml = build(work, division, tsv.read(read_path(work.name, division)))
    problems = tei.check(xml, layer="orig", division=division, first=work.first.get(division, 1))
    if problems:
        raise SystemExit("orig: the printed text fails the TEI check:\n  " + "\n  ".join(problems))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(xml, encoding="utf-8", newline="\n")
    return target
