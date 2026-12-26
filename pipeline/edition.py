"""The settled reading text of a work, loaded for the published formats (pipeline/epub.py, pipeline/pdf.py): only
the divisions in works/<work>/text/, so a build never holds a draft or an unedited printed text.

A division's inline content is a list of parts: ("text", s), ("foreign", lang, s), ("quote", parts),
("ref", target, s) and ("note", n, parts)."""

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

    @property
    def number(self):
        return self.id.rsplit(".", 1)[1]


@dataclass
class Division:
    id: str
    name: str                   # "Liber Prīmus", from work.tsv
    head: str                   # the heading as the master has it
    sections: list = field(default_factory=list)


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


def division(xml, name=""):
    div = ET.fromstring(xml).find(f".//{tei.NS}div")
    head = div.find(f"{tei.NS}head")
    out = Division(div.get("n"), name or div.get("n"), " ".join("".join(head.itertext()).split()) if head is not None else "")
    for section in div.findall(f"{tei.NS}div"):
        strange = [tei.local(c.tag) for c in section if tei.local(c.tag) != "p"]
        if strange:
            raise SystemExit(f"{section.get('n')}: <{strange[0]}> in a section: the builders do not set it yet")
        out.sections.append(Section(section.get("n"), [parts(p) for p in section]))
    return out


def load(name):
    """(the work, its settled divisions in reading order)."""
    work, out = works.load(name), []
    for key, label in work.divisions:
        path = paths.text(name) / f"{key}.xml"
        if path.exists():
            xml = path.read_text(encoding="utf-8")
            problems = tei.check(xml, "text", key)
            if problems:
                raise SystemExit(f"{path}: {problems[0]}")
            out.append(division(xml, label))
    if not out:
        raise SystemExit(f"{name}: no settled division in {paths.text(name)}")
    return work, out


def maps(name, key):
    """The maps that stand before a division, in the order of works/<work>/maps/maps.tsv (map, before, title). Each has
    <map>-map.pdf (two landscape pages of the book's size, for the PDF), and for the EPUB <map>-map.png, its close-ups
    <map>-insets*.png and the key as text, <map>-map.tsv."""
    folder = paths.work(name) / "maps"
    if not (folder / "maps.tsv").exists():
        return []
    return [{"id": row["map"], "title": row["title"], "pdf": folder / f"{row['map']}-map.pdf",
             "map": folder / f"{row['map']}-map.png", "insets": sorted(folder.glob(f"{row['map']}-insets*.png")),
             "key": tsv.read(folder / f"{row['map']}-map.tsv")}
            for row in tsv.read(folder / "maps.tsv") if row["before"] == key]


def map_label(found, division=None):
    """A map's name for readers: "Tabula geōgraphica: India Occidentālis". In the contents, under its book
    (`division`), a map that has only the book's name is plain "Tabula geōgraphica"."""
    alone = division is not None and found["title"] == division.name
    return "Tabula geōgraphica" + ("" if alone else f": {found['title']}")


def cite(section):
    """A section id as readers see it: L1.12 → 1.12, Ded.1 → Ded. 1 (works/maffei/HUMAN.md decided 3)."""
    division, number = section.rsplit(".", 1)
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
    return [n for s in division.sections for p in s.paragraphs for n in walk(p)]


def title_lines(work):
    """The title as the title page breaks it: ["Historiārum Indicārum", "librī XVI"]."""
    before, found, after = work.title.partition(" librī ")
    return [before, f"librī {after}"] if found else [work.title]


def head_lines(division):
    """A heading broken for display after its comma and before the division's name, its words unchanged; the full
    stop at its end is left out."""
    head = division.head.removesuffix(".")
    if head.endswith(" " + division.name):
        head = head.removesuffix(division.name).rstrip() + "\n" + division.name
    return head.replace(", ", ",\n").split("\n")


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


def colophon(work, divisions, mapped=False):
    """[(text, url or None)]: the last page of every format."""
    return [
        (f"Ēdidit {EDITOR}.", None),
        ("Textus ex ēditiōne prīmā (Flōrentiæ, apud Philippum Jūnctam, 1588) sūmptus est; orthographia, "
         "interpūnctiō, vōcālium longārum notæ, sectiōnum numerī et adnotātiōnēs ab ēditōre additæ sunt.", None),
        ("Imāginēs ēditiōnis prīmæ præbuit Internet Archive:", f"https://archive.org/details/{work.base.volume}"),
        *([("Lītora in tabulīs geōgraphicīs ex Natural Earth sūmpta sunt:", "https://www.naturalearthdata.com/"),
           ("Īnsulārum quārundam lītora in tabulā Indiæ Occidentālis: © OpenStreetMap contributors.",
            "https://www.openstreetmap.org/copyright")] if mapped else []),
        ("Hæc ēditiō licentiā CC BY-SA 4.0 permittitur:", LICENCE_URL),
        ("Hæc ēditiō adhūc corrigitur. Exemplar novissimum:" if complete(work, divisions) else
         "Hæc ēditiō nōndum perfecta est: librī cēterī, cum ēditī erunt, addentur. Exemplar novissimum:",
         f"{REPOSITORY}/releases"),
    ]
