"""The settled reading text of a work, loaded for the published formats (pipeline/epub.py, pipeline/pdf.py): only
the divisions in works/<work>/text/, so a build never holds a draft or an unedited printed text.

A division's inline content is a list of parts: ("text", s), ("foreign", lang, s), ("quote", parts),
("ref", target, s) and ("note", n, parts). A paragraph that is verse is the one part ("verse", [parts of a line])."""

import re
import xml.etree.ElementTree as ET
from dataclasses import dataclass, field

from pipeline import paths, tei, tsv, works

REPOSITORY = "https://github.com/njand/latin-reading-editions"
EDITOR = "Nathan Anderson"
LICENCE_URL = "https://creativecommons.org/licenses/by-sa/4.0/"


@dataclass
class Section:
    id: str
    paragraphs: list            # [parts]
    head: list = field(default_factory=list)            # parts of the section's own heading; [] without one

    @property
    def number(self):
        return self.id.rsplit(".", 1)[1]


@dataclass
class Division:
    id: str
    name: str                   # "Liber Prīmus", from work.tsv
    head: str                   # the heading as the master has it
    sections: list = field(default_factory=list)
    plain: bool = False         # its sections are cited by their number alone
    parts: dict = field(default_factory=dict)           # section number → the title of the part that begins there


def parts(el):
    out = []

    def add(text):
        text = re.sub(r"\s+", " ", text or "")
        if text:
            out.append(("text", text))

    add(el.text)
    for child in el:
        name = tei.local(child.tag)
        if name == "note":
            out.append(("note", child.get("n"), parts(child)))
        elif name == "foreign":
            out.append(("foreign", child.get(tei.XML_LANG), "".join(child.itertext())))
        elif name == "quote":
            out.append(("quote", parts(child)))
        elif name == "ref":
            out.append(("ref", child.get("target").lstrip("#"), "".join(child.itertext())))
        else:
            raise SystemExit(f"<{name}>: the builders do not set this element yet")
        add(child.tail)
    return out


def verse(lg):
    return [("verse", [parts(line) for line in lg])]


def is_verse(paragraph):
    return bool(paragraph) and paragraph[0][0] == "verse"


def runs_on(paragraphs, j):
    """Does paragraph j carry on the sentence that verse before it broke into? It begins with a small letter."""
    first = paragraphs[j][0] if paragraphs[j] else ("",)
    return j > 0 and is_verse(paragraphs[j - 1]) and first[0] == "text" and first[1].lstrip("“‘(…— ")[:1].islower()


def division(xml, name=""):
    div = ET.fromstring(xml).find(f".//{tei.NS}div")
    head = div.find(f"{tei.NS}head")
    out = Division(div.get("n"), name or div.get("n"), " ".join("".join(head.itertext()).split()) if head is not None else "")
    for section in div.findall(f"{tei.NS}div"):
        title = section.find(f"{tei.NS}head")
        body = [c for c in section if c is not title]
        strange = [tei.local(c.tag) for c in body if tei.local(c.tag) not in ("p", "lg")]
        if strange:
            raise SystemExit(f"{section.get('n')}: <{strange[0]}> in a section: the builders do not set it yet")
        out.sections.append(Section(section.get("n"), [verse(p) if tei.local(p.tag) == "lg" else parts(p) for p in body], [] if title is None else parts(title)))
    return out


def load(name):
    """(the work, its settled divisions in reading order)."""
    work, out = works.load(name), []
    for key, label in work.divisions:
        path = paths.text(name) / f"{key}.xml"
        if path.exists():
            xml = path.read_text(encoding="utf-8")
            problems = tei.check(xml, "text", key, work.first.get(key, 1))
            if problems:
                raise SystemExit(f"{path}: {problems[0]}")
            out.append(division(xml, label))
            out[-1].plain = key in work.plain
            if key in work.parts:
                out[-1].parts = {row["section"]: row["title"] for row in tsv.read(paths.work(name) / work.parts[key])}
                if lost := set(out[-1].parts) - {s.number for s in out[-1].sections}:
                    raise SystemExit(f"{work.parts[key]}: {key} has no section {', '.join(sorted(lost))}")
    if not out:
        raise SystemExit(f"{name}: no settled division in {paths.text(name)}")
    return work, out


def maps(name, key):
    """The maps that stand before a division, in the order of works/<work>/maps/maps.tsv (map, before, title, caption).
    A map without a .pdf is a plate: the one image <map>-map.png, upright on its page over its caption. Any other has
    <map>-map.pdf (two landscape pages of the book's size, for the PDF), and for the EPUB <map>-map.png, its close-ups
    <map>-insets*.png and the key as text, <map>-map.tsv."""
    folder = paths.work(name) / "maps"
    if not (folder / "maps.tsv").exists():
        return []
    return [{"id": row["map"], "title": row["title"], "caption": row.get("caption", ""),
             "plate": not (folder / f"{row['map']}-map.pdf").exists(), "pdf": folder / f"{row['map']}-map.pdf",
             "map": folder / f"{row['map']}-map.png", "insets": sorted(folder.glob(f"{row['map']}-insets*.png")),
             "key": tsv.read(places) if (places := folder / f"{row['map']}-map.tsv").exists() else []}
            for row in tsv.read(folder / "maps.tsv") if row["before"] == key]


def map_label(found, division=None):
    """A map's name for readers: "Tabula geōgraphica: India Occidentālis". In the contents, under its book
    (`division`), a map that has only the book's name is plain "Tabula geōgraphica"."""
    alone = division is not None and found["title"] == division.name
    return "Tabula geōgraphica" + ("" if alone else f": {found['title']}")


def cite(section, plain=False):
    """A section id as readers see it: L1.12 → 1.12, Ded.1 → Ded. 1 (works/maffei/HUMAN.md decided 3); the number
    alone in a `plain` division, Ic.82 → 82 (works/icaria/HUMAN.md decided 3); the book and the number where the
    sections run through a book of several divisions, II2.21 → II.21 (works/bidermann/HUMAN.md decided 4)."""
    division, number = section.rsplit(".", 1)
    if plain:
        return number
    if book := re.fullmatch(r"([IVX]+)\d+", division):
        return f"{book[1]}.{number}"
    return f"{division[1:]}.{number}" if re.fullmatch(r"L\d+", division) else f"{division}. {number}"


CITED = re.compile(r"\bL\d+\.\d+\b")


def notes(division):
    """[(n, parts)]: the division's notes in order."""
    def walk(items):
        for part in items:
            if part[0] == "note":
                yield part[1], part[2]
            elif part[0] == "quote":
                yield from walk(part[1])
            elif part[0] == "verse":
                for line in part[1]:
                    yield from walk(line)
    return [n for s in division.sections for p in (s.head, *s.paragraphs) for n in walk(p)]


def title_lines(work):
    """The title as the title page breaks it: ["Historiārum Indicārum", "librī XVI"]; a long one before its *et*:
    ["Exempla virtūtum", "et vitiōrum"]."""
    before, found, after = work.title.partition(" librī ")
    if found:
        return [before, f"librī {after}"]
    before, found, after = work.title.partition(" et ")
    return [before, f"et {after}"] if found and len(work.title) > 24 else [work.title]


def running_title(work):
    """The title in the running heads, without its number of books."""
    return work.title.partition(" librī ")[0]


def head_lines(division):
    """A heading broken for display after its comma and before the division's name (but a bare numeral stays with the name), its
    words unchanged; the full stop at its end is left out."""
    head = division.head if re.search(r"\b\w\.$", division.head) else division.head.removesuffix(".")    # s. d. keeps its stop
    if head.endswith(" " + division.name) and not re.fullmatch(r"[IVX]+\.", head.removesuffix(division.name).strip()):
        head = head.removesuffix(division.name).rstrip() + "\n" + division.name
    lines = head.replace(", ", ",\n").split("\n")
    if len(lines) > 5:                              # a long dedication: its short pieces share lines
        out = lines[:2]
        for line in lines[2:]:
            if len(out) > 2 and len(out[-1]) + len(line) < 45:
                out[-1] += " " + line
            else:
                out.append(line)
        lines = out
    return lines


def complete(work, divisions):
    return len(divisions) == len(work.divisions)


def state(work, divisions):
    """The title page's word on how far the edition is."""
    return "Ēditiō adhūc corrigitur" if complete(work, divisions) else "Ēditiō nōndum perfecta"


def contents_line(work, divisions):
    """What the edition holds so far: "Liber Prīmus" or "Liber Prīmus – Liber Tertius"; nothing once it is whole."""
    if complete(work, divisions):
        return ""
    names = [d.name for d in divisions]
    return names[0] if len(names) == 1 else f"{names[0]} – {names[-1]}"


def preface(work):
    """(title, [paragraph]) of the editor's preface, or None. ⟨…⟩ stands round words in italics."""
    if not work.preface:
        return None
    title, *paragraphs = (paths.work(work.name) / work.preface).read_text(encoding="utf-8").strip().split("\n\n")
    return title, [" ".join(p.split()) for p in paragraphs]


def italics(text):
    """[(text, italic?)] of a line with ⟨…⟩ round its italics."""
    return [(piece, k % 2 == 1) for k, piece in enumerate(re.split("[⟨⟩]", text)) if piece]


def name_key(work):
    """(title, [(name, key)]) of the author's key to his names, or None."""
    if not work.key:
        return None
    return work.key[1], [(row["name"], row["key"]) for row in tsv.read(paths.work(work.name) / work.key[0])]


def colophon(work, divisions, mapped=False):
    """[(text, url or None)]: the last page of every format."""
    return [
        (f"Ēdidit {EDITOR}.", None),
        (work.textus or
         "Textus ex ēditiōne prīmā (Flōrentiæ, apud Philippum Jūnctam, 1588) sūmptus est; orthographia, "
         "interpūnctiō, vōcālium longārum notæ, sectiōnum numerī et annotātiōnēs ab ēditōre additæ sunt.", None),
        *(work.credits or
          [("Imāginēs ēditiōnis prīmæ præbuit Internet Archive:", f"https://archive.org/details/{work.base.volume}")]),
        *([("Lītora in tabulīs geōgraphicīs ex Natural Earth sūmpta sunt:", "https://www.naturalearthdata.com/"),
           *([] if work.credits else [("Īnsulārum quārundam lītora in tabulā Indiæ Occidentālis: © OpenStreetMap contributors.",
            "https://www.openstreetmap.org/copyright")])] if mapped else []),    # Maffei's map D
        ("Hæc ēditiō licentiā CC BY-SA 4.0 permittitur:", LICENCE_URL),
        ("Hæc ēditiō adhūc corrigitur. Exemplar novissimum:" if complete(work, divisions) else
         "Hæc ēditiō nōndum perfecta est: librī cēterī, cum ēditī erunt, addentur. Exemplar novissimum:",
         f"{REPOSITORY}/releases"),
    ]
