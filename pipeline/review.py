"""Applying accepted proposals: the **Apply:** lines of works/<work>/data/review/*.md (CLAUDE.md, Apply lines).

A review file groups proposals under `##` headings; each proposal is a numbered item (`12. …`) with one or more
lines of the form

  **Apply:** `maffei:L1.12` text: `old text` → `new text`

where the column says which layer the replacement is in: `text` the reading text (text/<division>.xml, or
text/draft/<division>.xml for a division still in review), `orig` the approved printed text
(text/orig/<division>.xml). (Also `**Apply** (only if …): …`, applied only when its decision accepts it.)
Each replacement is scoped to its section and must match exactly once there. Whitespace in `old` matches any
whitespace. The text is the file's own TEI, markup included (`ve<lb break="no" rend="none"/>nisses`).

A section's span: in the reading text its `<div type="section">`, from its start tag to the next section's (or
the division's end); in the printed text from its milestone to the next section milestone (or the division's
end). Section 0 is the heading: from `<head` to the first section.

Decisions: a `**Decision:**` line at the start of a line is the group's (the `##` section's); an indented one,
inside an item, is that item's and wins. A decision applies the item when it starts with *accept*:
`accept`, `accept all`, `accept 1, 3–5` (only those), `accept all except 4, 7` (all but those). Anything else
(`keep`, `reject`, an empty line) leaves the item out. An item given by number on the command line is applied
whatever its decision says.

Items are applied in file order, each to the text as the earlier ones left it (so files compose), all or
nothing: if any selected replacement fails to match exactly once, or a changed file fails the TEI check
(docs/tei.md), nothing is written. A replacement whose `old` is gone and whose `new` is already there once
counts as already applied and is skipped. Ported from the Castellio pipeline's review.py."""

import re
from dataclasses import dataclass, field

from pipeline import paths, tei, tsv, works

APPLY = re.compile(r"\*\*Apply(?::\*\*|\*\*\s*\([^)]*\):)\s*`([^`]+)`\s*(\w+):\s*`(.*?)`\s*→\s*`(.*?)`(?:\s+\(.*\))?\s*$")
DECISION = re.compile(r"^(\s*)(?:\d+\.\s+)?\*\*Decision:\*\*\s*(.*)$")
ITEM = re.compile(r"^(\d+)\.\s")
HEADING = re.compile(r"^#{2,}\s")
COLUMNS = ("text", "orig")


@dataclass
class Replacement:
    vid: str
    column: str
    old: str
    new: str
    line: int                       # line number in the review file


@dataclass
class Item:
    number: int | None
    group: str
    replacements: list = field(default_factory=list)
    decision: str = ""              # the item's own decision, if any
    group_decision: str = ""

    @property
    def label(self):
        return f"{self.group[:40]} #{self.number}" if self.number is not None else self.group[:40]


def parse(text):
    """[Item] in file order. Apply lines outside a numbered item form an item of their own."""
    items, group, group_decision, current = [], "", "", None
    for n, line in enumerate(text.splitlines(), 1):
        if HEADING.match(line):
            group, group_decision, current = line.lstrip("#").strip(), "", None
            continue
        if m := ITEM.match(line):
            current = Item(int(m.group(1)), group, group_decision=group_decision)
            items.append(current)
        if m := DECISION.match(line):
            indented = bool(m.group(1)) or bool(ITEM.match(line))
            if indented and current is not None:
                current.decision = m.group(2).strip()
            else:
                group_decision = m.group(2).strip()
                current = None
                for item in items:                     # a group decision after its items still covers them
                    if item.group == group and not item.group_decision:
                        item.group_decision = group_decision
            continue
        if m := APPLY.search(line):
            if current is None:
                current = Item(None, group, group_decision=group_decision)
                items.append(current)
            current.replacements.append(Replacement(m.group(1), m.group(2), m.group(3), m.group(4), n))
    return [item for item in items if item.replacements]


def _numbers(spec):
    """'1, 3–5, 9' → {1, 3, 4, 5, 9}."""
    out = set()
    for a, b in re.findall(r"(\d+)\s*(?:[–-]\s*(\d+))?", spec):
        out.update(range(int(a), int(b or a) + 1))
    return out


def accepted(item):
    """Does the item's decision (its own, else its group's) accept it?"""
    decision = (item.decision or item.group_decision).strip().lower()
    if not decision.startswith("accept"):
        return False
    rest = re.sub(r"\([^)]*\)", "", decision[len("accept"):])     # (Nathan, 2026-11-07)
    rest = re.split(r";|\b(?:reject|keep|drop)\b", rest)[0]      # accept 1, 2; reject 3: 3 is not accepted
    if m := re.search(r"\b(?:except|but)\b(.*)", rest):
        return item.number not in _numbers(m.group(1))
    listed = _numbers(rest)
    return not listed or item.number in listed


def select(items, numbers=(), everything=False):
    """The items to apply: all (everything=True), those given by number, or those accepted."""
    if everything:
        return list(items)
    if numbers:
        return [item for item in items if item.number in set(numbers)]
    return [item for item in items if accepted(item)]


# ---------------------------------------------------------------- the TEI side

def target(sid, column):
    """The TEI file holding this section's division, and the work it belongs to."""
    work, division, _ = tsv.parse_section_id(sid)
    if not work:
        raise LookupError(f"{sid}: give the work (maffei:L1.12)")
    if column == "orig":
        candidates = [paths.text(work) / "orig" / f"{division}.xml"]
    else:
        candidates = [paths.text(work) / f"{division}.xml", paths.text(work) / "draft" / f"{division}.xml"]
    for path in candidates:
        if path.exists():
            return path
    raise LookupError(f"{sid}: no {column} file for {division}")


def section_span(xml, sid, column):
    """(start, end) of a section in a file's TEI, or None."""
    _, division, number = tsv.parse_section_id(sid)
    end_of_division = xml.rfind("</div>", 0, xml.rfind("</body>"))
    if column == "orig":
        starts = [m.start() for m in re.finditer(r'<milestone unit="section"', xml)]
        mark = re.search(rf'<milestone unit="section" n="{re.escape(division)}\.{number}"', xml)
    else:
        starts = [m.start() for m in re.finditer(r'<div type="section"', xml)]
        mark = re.search(rf'<div type="section" n="{re.escape(division)}\.{number}"', xml)
    if number == 0:
        head = xml.find("<head")
        if head < 0 or starts and head > starts[0]:         # none, or only a section's own heading
            return None
        return (head, starts[0] if starts else end_of_division)
    if not mark:
        return None
    later = [s for s in starts if s > mark.start()]
    return mark.start(), later[0] if later else end_of_division


def _pattern(old):
    return re.compile(r"\s+".join(re.escape(piece) for piece in old.split()))


@dataclass
class Outcome:
    replacement: Replacement
    item: Item
    path: object
    status: str                     # ok, already, missing, ambiguous, no-section, invalid
    count: int = 0
    note: str = ""


def apply(items, texts=None):
    """Apply the items' replacements in order. texts: {path: text} to start from (read on demand), updated in
    place. Returns ([Outcome], texts). A changed file that fails the TEI check adds an `invalid` outcome."""
    texts = {} if texts is None else texts
    outcomes = []
    for item in items:
        for r in item.replacements:
            if r.column not in COLUMNS:
                outcomes.append(Outcome(r, item, None, "no-section", note=f"unknown column {r.column!r}"))
                continue
            try:
                path = target(r.vid, r.column)
            except (LookupError, ValueError) as error:
                outcomes.append(Outcome(r, item, None, "no-section", note=str(error)))
                continue
            if path not in texts:
                texts[path] = path.read_text(encoding="utf-8")
            xml = texts[path]
            span = section_span(xml, r.vid, r.column)
            if span is None:
                outcomes.append(Outcome(r, item, path, "no-section"))
                continue
            start, end = span
            hits = list(_pattern(r.old).finditer(xml, start, end))
            if _pattern(r.old).search(r.new) and len(list(_pattern(r.new).finditer(xml, start, end))) == 1:
                outcomes.append(Outcome(r, item, path, "already", len(hits)))   # new contains old: done once
                continue
            if len(hits) == 1:
                m = hits[0]
                texts[path] = xml[:m.start()] + r.new + xml[m.end():]
                outcomes.append(Outcome(r, item, path, "ok", 1))
                continue
            done = len(list(_pattern(r.new).finditer(xml, start, end))) if r.new.strip() else 0
            status = "already" if not hits and done == 1 and r.old not in r.new else \
                "missing" if not hits else "ambiguous"
            outcomes.append(Outcome(r, item, path, status, len(hits)))
    for path, xml in texts.items():
        layer = "orig" if path.parent.name == "orig" else "text"
        for problem in tei.check(xml, layer, path.stem, works.first_section(path)):
            outcomes.append(Outcome(None, None, path, "invalid", note=problem))
    return outcomes, texts


def failed(outcomes):
    return [o for o in outcomes if o.status not in ("ok", "already")]


def write(texts):
    for path, text in texts.items():
        path.write_text(text, encoding="utf-8", newline="\n")
