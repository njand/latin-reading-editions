"""The TEI subset's check (docs/tei.md, approved as HUMAN.md decided 7): only the listed elements and
attributes, and the seven structural rules. Standard library only: ElementTree parses, this module checks."""

import re
import xml.etree.ElementTree as ET

NS = "{http://www.tei-c.org/ns/1.0}"
XML_ID = "{http://www.w3.org/XML/1998/namespace}id"
XML_LANG = "{http://www.w3.org/XML/1998/namespace}lang"

FRAME = {"TEI": set(), "teiHeader": set(), "fileDesc": set(), "titleStmt": set(), "title": set(),
         "publicationStmt": set(), "sourceDesc": set(), "bibl": set(), "text": set(), "body": set(),
         "p": set(), "head": set(), "foreign": {XML_LANG}, "lg": set(), "l": set(), "quote": set()}
ALLOWED = {
    "orig": {**FRAME, "div": {"type", "n"}, "pb": {"n", "facs"}, "lb": {"break", "rend"},
             "milestone": {"unit", "n", XML_ID}, "note": {"place"}},
    "text": {**FRAME, "div": {"type", "n", XML_ID}, "note": {"place", "n"}, "ref": {"target"}},
}
VALUES = {
    ("div", "type"): {"division", "section"}, ("lb", "break"): {"no"}, ("milestone", "unit"): {"letter", "section"},
    ("note", "place"): {"margin", "foot"},
}
LB_REND = {"hyphen", "none", "quote-mark"}


def local(tag):
    return tag[len(NS):] if tag.startswith(NS) else tag


def check(xml, layer, division=None, first=1):
    """Problems with one file's TEI ([] if none). layer: "orig" (text/orig/) or "text" (the reading text); first: the
    number its first section should have (work.tsv's `first`)."""
    try:
        root = ET.fromstring(xml)
    except ET.ParseError as error:
        return [f"not well-formed XML: {error}"]
    problems, allowed = [], ALLOWED[layer]
    if root.tag != NS + "TEI":
        problems.append("the root is not a TEI element in the TEI namespace")
    for el in root.iter():
        name = local(el.tag)
        if not el.tag.startswith(NS):
            problems.append(f"<{el.tag}> is not in the TEI namespace")
            continue
        if name not in allowed:
            problems.append(f"<{name}> is not in the {layer} layer's subset")
            continue
        for attr, value in el.attrib.items():
            if attr not in allowed[name]:
                problems.append(f"<{name} {attr}> is not allowed")
            elif (name, attr) in VALUES and value not in VALUES[(name, attr)]:
                problems.append(f'<{name} {attr}="{value}"> is not an allowed value')
            elif (name, attr) == ("lb", "rend") and not set(value.split()) <= LB_REND:
                problems.append(f'<lb rend="{value}"> is not an allowed value')
        if name == "pb" and "facs" not in el.attrib:
            problems.append("a <pb> without facs")                                    # rule 5
        if name == "note" and el.get("place") != ("margin" if layer == "orig" else "foot"):
            problems.append(f'<note place="{el.get("place")}"> does not belong in the {layer} layer')
    body = root.find(f"{NS}text/{NS}body")
    divisions = [] if body is None else [c for c in body if c.tag == NS + "div"]
    if body is None or len(divisions) != 1 or len(body) != 1 or divisions[0].get("type") != "division":
        return problems + ["the body must hold exactly one <div type=\"division\">"]                # rule 1
    div = divisions[0]
    if division is not None and div.get("n") != division:
        problems.append(f'the division is n="{div.get("n")}", not {division}')
    titled = [div] if layer == "orig" else [div, *(c for c in div if c.tag == NS + "div")]
    for parent in root.iter():                                                                      # rule 7
        heads = [k for k, c in enumerate(parent) if c.tag == NS + "head"]
        if heads and not any(parent is t for t in titled):
            problems.append(f"<head> in a <{local(parent.tag)}>: only a division or a reading-text section has one")
        elif parent is not div and heads and heads != [0]:
            problems.append(f'{parent.get("n")}: a section has at most one <head>, before its paragraphs')
    if layer == "orig":
        marks = [m for m in div.iter(NS + "milestone") if m.get("unit") == "section"]
        problems += _numbers(marks, division or div.get("n"), first)                                     # rule 2
        problems += _orig_order(div)                                                                # rule 3
    else:
        sections = [c for c in div if c.tag == NS + "div"]
        if any(c.get("type") != "section" for c in sections) or any(d.get("type") == "section"
                                                                     for s in sections for d in s.iter(NS + "div") if d is not s):
            problems.append("sections must be <div type=\"section\"> directly in the division")
        problems += _numbers(sections, division or div.get("n"), first)                                  # rule 2
        for child in div:                                                                            # rule 4
            if local(child.tag) not in ("head", "div"):
                problems.append(f"<{local(child.tag)}> directly in the division (it belongs in a section)")
        if (div.text or "").strip() or any((c.tail or "").strip() for c in div):
            problems.append("text directly in the division (it belongs in a section)")
    return problems


def _numbers(elements, division, first=1):
    problems, seen = [], set()
    for k, el in enumerate(elements, 1):
        expected = f"{division}.{first + k - 1}"
        if el.get("n") != expected or el.get(XML_ID) != expected:
            problems.append(f'section {k} is n="{el.get("n")}" xml:id="{el.get(XML_ID)}", expected {expected}')
            break
        if expected in seen:
            problems.append(f"{expected} given twice")
        seen.add(expected)
    return problems


def _orig_order(div):
    """Rule 3: the first section milestone comes after the head and before the first word of text."""
    for el in div:
        name = local(el.tag)
        if name in ("head", "pb"):
            if name == "head" and any(m.get("unit") == "section" for m in el.iter(NS + "milestone")):
                return ["a section starts inside the heading"]
            continue
        if name == "milestone" and el.get("unit") == "section":
            return []
        words = "".join(el.itertext()) if name != "note" else ""
        if name == "p":
            first = next((m for m in el.iter(NS + "milestone") if m.get("unit") == "section"), None)
            before = (el.text or "") if first is None else _text_before(el, first)
            if before.strip():
                return ["text stands before the first section starts"]
            return [] if first is not None else ["no section starts in the first paragraph"]
        if words.strip():
            return ["text stands before the first section starts"]
    return ["no section starts"] if div.find(f".//{NS}p") is not None else []


def _text_before(p, mark):
    out = [p.text or ""]
    for el in p.iter():
        if el is mark:
            break
        if el is not p:
            out.append((el.text or "") if local(el.tag) not in ("note",) else "")
            out.append(el.tail or "")
    return "".join(out)


def sections(xml, layer):
    """The section ids in a file, in order."""
    root = ET.fromstring(xml)
    if layer == "orig":
        return [m.get("n") for m in root.iter(NS + "milestone") if m.get("unit") == "section"]
    return [d.get("n") for d in root.iter(NS + "div") if d.get("type") == "section"]
