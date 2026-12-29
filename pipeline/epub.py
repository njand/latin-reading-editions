"""The EPUB of a work's settled divisions (pipeline/edition.py): EPUB 3 with an NCX for older readers and Kindle.

Set as a prose history: running paragraphs with indents, no numerals in the text. Each section's number stands
small at the right edge of its first line. Notes are EPUB 3 pop-up footnotes, gathered at the
end of the division for readers without pop-ups. No script and no embedded fonts, so the reader's own font and size
apply. The zip is reproducible apart from dcterms:modified."""

import uuid
import zipfile
from html import escape

from pipeline import edition

FIXED_ZIP_TIME = (2000, 1, 1, 0, 0, 0)

CSS = """body { font-family: serif; line-height: 1.5; margin: 0 .4em; }
h1 { font-weight: normal; font-size: 1.15em; line-height: 1.7; letter-spacing: .06em; text-align: center; margin: 3em 1em 2em; }
h2 { font-weight: normal; font-size: 1.1em; margin: 2.5em 0 .8em; }
p { margin: 0; text-indent: 1.4em; text-align: justify; }
p.opening { text-indent: 0; }
span.at { float: right; font-size: .62em; line-height: 1.6; color: #777; margin: .35em 0 0 1.2em; text-indent: 0; }
a.note { font-size: .65em; line-height: 0; vertical-align: super; text-decoration: none; padding: 0 .15em; }
aside { font-size: .85em; margin: .35em 0; }
aside p { text-indent: 0; text-align: left; }
.title { text-align: center; margin-top: 22%; }
.title p { text-indent: 0; text-align: center; margin: 0 0 1em; }
.title p.author { font-size: 1.3em; line-height: 1.5; letter-spacing: .06em; }
.title p.author span { font-size: .76em; }
.title p.work { font-size: 1.7em; line-height: 1.4; letter-spacing: .05em; margin: 1em 0; }
.title p.state { font-size: .85em; margin-top: 4em; }
.map { margin: 0 0 1em; text-align: center; }
.map img { max-width: 100%; }
ul.voyages { list-style: none; margin: 0; padding: 0; }
table { border-collapse: collapse; font-size: .9em; }
td { vertical-align: top; padding: .15em .9em .15em 0; }
.colophon { margin-top: 3em; font-size: .9em; }
.colophon p { text-indent: 0; text-align: left; margin: .8em 0; }
"""


LISTS = """p.entry { text-indent: -1.4em; padding-left: 1.4em; text-align: left; }
.preface p { margin: 0 0 .7em; text-indent: 0; }
p.caption { text-indent: 0; text-align: center; font-style: italic; }
"""


HEADINGS = """h2.section { font-size: 1em; font-style: italic; text-align: center; margin: 1.6em 0 .5em; }
"""


PARTS = """h2.part { font-size: 1.15em; font-weight: normal; letter-spacing: .08em; text-align: center; margin: 2.4em 0 1.2em; }
"""


VERSE = """div.verse { margin: .7em 0 .7em 1.8em; }
div.verse p { text-indent: -1.4em; padding-left: 1.4em; text-align: left; }
"""


def xhtml(title, body):
    return f"""<?xml version="1.0" encoding="utf-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" xml:lang="la" lang="la">
<head>
<meta charset="utf-8"/>
<title>{escape(title)}</title>
<link rel="stylesheet" type="text/css" href="style.css"/>
</head>
<body>
{body}
</body>
</html>
"""


def linked(text, known):
    """Text with its section citations (L1.45) as readers see them (1.45), linked where the section is in the book."""
    out, at = [], 0
    for m in edition.CITED.finditer(text):
        out.append(escape(text[at:m.start()]))
        shown = escape(edition.cite(m[0]))
        out.append(f'<a href="{known[m[0]]}">{shown}</a>' if m[0] in known else shown)
        at = m.end()
    return "".join(out) + escape(text[at:])


def inline(parts, division, known):
    out = []
    for part in parts:
        if part[0] == "text":
            out.append(linked(part[1], known))
        elif part[0] == "foreign":
            out.append(f'<i xml:lang="{part[1]}" lang="{part[1]}">{escape(part[2])}</i>')
        elif part[0] == "quote":
            out.append(f"<i>{inline(part[1], division, known)}</i>")
        elif part[0] == "ref":
            href = known.get(part[1])
            out.append(f'<a href="{href}">{escape(part[2])}</a>' if href else escape(part[2]))
        elif part[0] == "note":
            n = part[1]
            out.append(f'<a class="note" epub:type="noteref" role="doc-noteref" id="r{n}" href="#n{n}">{n}</a>')
    return "".join(out)


def division_xhtml(division, known):
    lines = "<br/>".join(escape(line.upper()) for line in edition.head_lines(division))
    rows = [f"<h1>{lines}</h1>"]
    for k, section in enumerate(division.sections):
        mark = f'<span class="at" id="{section.id}">{edition.cite(section.id, division.plain)}</span>'
        if title := division.parts.get(section.number):
            rows.append(f'<h2 class="part" id="pars.{section.number}">{escape(title.upper())}</h2>')
        if section.head:
            rows.append(f'<h2 class="section">{mark}{inline(section.head, division, known)}</h2>')
        for j, parts in enumerate(section.paragraphs):
            if edition.is_verse(parts):
                at = mark if j == 0 and not section.head else ""
                rows.append(f'<div class="verse">{at}' + "".join(f"<p>{inline(line, division, known)}</p>" for line in parts[0][1])
                            + "</div>")
                continue
            opening = ' class="opening"' if j == 0 and (k == 0 or section.head) or edition.runs_on(section.paragraphs, j) else ""
            at = mark if j == 0 and not section.head else ""
            rows.append(f"<p{opening}>{at}{inline(parts, division, known)}</p>")
    notes = edition.notes(division)
    if notes:
        rows.append(f'<section epub:type="footnotes" role="doc-endnotes">\n<h2>Annotātiōnēs</h2>')
        rows += [f'<aside epub:type="footnote" role="doc-footnote" id="n{n}"><p><a href="#r{n}">{n}</a>. '
                 f"{inline(parts, division, known)}</p></aside>" for n, parts in notes]
        rows.append("</section>")
    return xhtml(division.name, "\n".join(rows))


def map_xhtml(found, known, plain=False):
    """A map and its close-ups as images, its voyages and index of places as text."""
    voyages, places = [], []
    for row in found["key"]:
        if row["kind"] == "voyage":
            number, colour = row["key"].split()
            voyages.append(f'<li><b style="color:{colour}">{number}</b> <i>{escape(row["name"])}</i> {escape(row["note"])}</li>')
        else:
            cited = escape(edition.cite(row["key"], plain))
            link = f'<a href="{known[row["key"]]}">{cited}</a>' if row["key"] in known else cited
            places.append(f'<tr><td>{link}</td><td><i>{escape(row["name"])}</i></td>'
                          f'<td>{escape(row["note"])}</td></tr>')
    title = escape(edition.map_label(found))
    if found.get("plate"):
        return xhtml(edition.map_label(found), f"""<h1>{title.upper()}</h1>
<div class="map"><img src="{found['map'].name}" alt="{title}"/></div>
<p class="caption">{escape(found["caption"]).replace(" / ", "<br/>")}</p>""")
    insets = "\n".join(f'<div class="map"><img src="{path.name}" alt="Partēs tabulæ amplius dēpictæ"/></div>'
                       for path in found["insets"])
    routes = f'<h2>Itinera adumbrāta</h2>\n<ul class="voyages">\n{chr(10).join(voyages)}\n</ul>\n' if voyages else ""
    return xhtml(edition.map_label(found), f"""<h1>{title.upper()}</h1>
<div class="map"><img src="{found['map'].name}" alt="{title}"/></div>
<h2>Partēs amplius dēpictæ</h2>
{insets}
{routes}<h2>Index locōrum</h2>
<table>
{chr(10).join(places)}
</table>""")


def title_xhtml(work, divisions, version):
    author = "<br/>".join(f"<span>{escape(line.upper())}</span>" if k else escape(line.upper())
                          for k, line in enumerate(work.byline or [work.author]))
    title = "<br/>".join(escape(line.upper()) for line in edition.title_lines(work))
    return xhtml(work.title, f"""<div class="title" epub:type="titlepage">
<p class="author">{author}</p>
<p class="work">{title}</p>
{f"<p>{escape(line)}</p>" if (line := edition.contents_line(work, divisions)) else ""}
<p class="state">Ēdidit {escape(edition.EDITOR)}<br/>{edition.state(work, divisions)}{f" · {escape(version)}" if version else ""}</p>
</div>""")


def preface_xhtml(found):
    title, paragraphs = found
    slanted = lambda text: "".join(f"<i>{escape(t)}</i>" if italic else escape(t) for t, italic in edition.italics(text))
    return xhtml(title, f'<div class="preface">\n<h1>{escape(title.upper())}</h1>\n'
                 + "\n".join(f"<p>{slanted(p)}</p>" for p in paragraphs) + "\n</div>")


def key_xhtml(found):
    title, rows = found
    return xhtml(title, f"<h1>{escape(title.upper())}</h1>\n"
                 + "\n".join(f'<p class="entry">{escape(name)} <i>{escape(key)}</i></p>' for name, key in rows))


def colophon_xhtml(work, divisions, mapped=False):
    rows = []
    for text, url in edition.colophon(work, divisions, mapped):
        shown = f'<br/><a href="{escape(url)}">{escape(url.removeprefix("https://"))}</a>' if url else ""
        rows.append(f"<p>{escape(text)}{shown}</p>")
    return xhtml("Dē hāc ēditiōne", '<div class="colophon">\n' + "\n".join(rows) + "\n</div>")


def write(name, path, version, stamp):
    work, divisions = edition.load(name)
    known = {s.id: f"{d.id}.xhtml#{s.id}" for d in divisions for s in d.sections}
    uid = "urn:uuid:" + str(uuid.uuid5(uuid.NAMESPACE_URL, f"{edition.REPOSITORY}#{name}"))
    body = {"title.xhtml": ("Titulus", title_xhtml(work, divisions, version))}
    if work.preface:
        body["preface.xhtml"] = (edition.preface(work)[0], preface_xhtml(edition.preface(work)))
    images, under = {}, {}          # under: each map's page → the division it stands before
    drawn = any(not found["plate"] for d in divisions for found in edition.maps(name, d.id))
    for d in divisions:
        for found in edition.maps(name, d.id):
            under[f"{found['id']}-map.xhtml"] = f"{d.id}.xhtml"
            body[f"{found['id']}-map.xhtml"] = (edition.map_label(found, d), map_xhtml(found, known, d.plain))
            images |= {path.name: path for path in (found["map"], *found["insets"])}
        body[f"{d.id}.xhtml"] = (d.name, division_xhtml(d, known))
    if work.key:
        body["clavis.xhtml"] = (work.key[1], key_xhtml(edition.name_key(work)))
    body["colophon.xhtml"] = ("Dē hāc ēditiōne", colophon_xhtml(work, divisions, drawn))
    line = lambda d, s: f'<li><a href="{d.id}.xhtml#{s.id}">{s.number}. {escape("".join(p[1] for p in s.head if p[0] == "text"))}</a></li>'
    part = lambda d, s: f'<li><a href="{d.id}.xhtml#pars.{s.number}">{escape(d.parts[s.number])}</a></li>'
    titled = {f"{d.id}.xhtml": [row for s in d.sections for row in ([part(d, s)] if s.number in d.parts else [])
                                + ([line(d, s)] if s.head and d.id in work.index else [])]
              for d in divisions if d.id in work.index or d.parts}
    tree = [(f, [m for m in under if under[m] == f]) for f in body if f not in under]    # the contents, in two levels
    entry = lambda f, inside="": f'<li><a href="{f}">{escape(body[f][0])}</a>{inside}</li>'
    items = "\n".join(entry(f, f"\n<ol>{''.join([*map(entry, maps), *titled.get(f, [])])}</ol>\n" if maps or f in titled else "") for f, maps in tree)
    nav = xhtml("Index", f'<nav epub:type="toc" id="toc">\n<h1>Index</h1>\n<ol>\n{items}\n</ol>\n</nav>\n'
                         f'<nav epub:type="landmarks" hidden="hidden"><ol>'
                         f'<li><a epub:type="titlepage" href="title.xhtml">Titulus</a></li>'
                         f'<li><a epub:type="bodymatter" href="{divisions[0].id}.xhtml">{escape(divisions[0].name)}</a></li>'
                         f"</ol></nav>")
    order = {f: k for k, f in enumerate(body, 1)}
    point = lambda f, inside="": (f'<navPoint id="np{order[f]}" playOrder="{order[f]}"><navLabel><text>{escape(body[f][0])}'
                                  f'</text></navLabel><content src="{f}"/>{inside}</navPoint>')
    points = "\n".join(point(f, "".join(map(point, maps))) for f, maps in tree)
    ncx = f"""<?xml version="1.0" encoding="utf-8"?>
<ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" version="2005-1">
<head><meta name="dtb:uid" content="{uid}"/><meta name="dtb:depth" content="{2 if under else 1}"/></head>
<docTitle><text>{escape(work.title)}</text></docTitle>
<navMap>
{points}
</navMap>
</ncx>
"""
    manifest = "\n".join(f'<item id="{f.split(".")[0]}" href="{f}" media-type="application/xhtml+xml"/>' for f in body)
    manifest += "".join(f'\n<item id="{f.split(".")[0]}-png" href="{f}" media-type="image/png"/>' for f in images)
    spine = "".join(f'<itemref idref="{f.split(".")[0]}"/>' for f in body)
    opf = f"""<?xml version="1.0" encoding="utf-8"?>
<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="uid" xml:lang="la">
<metadata xmlns:dc="http://purl.org/dc/elements/1.1/">
<dc:identifier id="uid">{uid}</dc:identifier>
<dc:title>{escape(work.title)}</dc:title>
<dc:language>la</dc:language>
<dc:creator>{escape(work.author)}</dc:creator>
<dc:contributor id="editor">{escape(edition.EDITOR)}</dc:contributor>
<meta refines="#editor" property="role" scheme="marc:relators">edt</meta>
<dc:rights>CC BY-SA 4.0 ({edition.LICENCE_URL})</dc:rights>
<dc:source>{edition.REPOSITORY}</dc:source>
<meta property="dcterms:modified">{stamp:%Y-%m-%dT%H:%M:%SZ}</meta>
</metadata>
<manifest>
<item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/>
<item id="ncx" href="toc.ncx" media-type="application/x-dtbncx+xml"/>
<item id="css" href="style.css" media-type="text/css"/>
{manifest}
</manifest>
<spine toc="ncx">{spine}</spine>
</package>
"""
    files = {
        "META-INF/container.xml": """<?xml version="1.0" encoding="utf-8"?>
<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container">
<rootfiles><rootfile full-path="EPUB/content.opf" media-type="application/oebps-package+xml"/></rootfiles>
</container>
""",
        "EPUB/content.opf": opf, "EPUB/nav.xhtml": nav, "EPUB/toc.ncx": ncx, "EPUB/style.css": CSS + (HEADINGS if any(s.head for d in divisions for s in d.sections) else "")
        + (PARTS if any(d.parts for d in divisions) else "")
        + (VERSE if any(edition.is_verse(p) for d in divisions for s in d.sections for p in s.paragraphs) else "")
        + (LISTS if work.preface or work.key or work.index else ""),
        **{f"EPUB/{f}": page for f, (_, page) in body.items()},
    }
    path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as out:
        # The mimetype entry must come first and be stored uncompressed.
        out.writestr(zipfile.ZipInfo("mimetype", FIXED_ZIP_TIME), "application/epub+zip", zipfile.ZIP_STORED)
        for f, text in files.items():
            out.writestr(zipfile.ZipInfo(f, FIXED_ZIP_TIME), text.encode("utf-8"), zipfile.ZIP_DEFLATED)
        for f, source in images.items():
            out.writestr(zipfile.ZipInfo(f"EPUB/{f}", FIXED_ZIP_TIME), source.read_bytes(), zipfile.ZIP_STORED)
    return path
