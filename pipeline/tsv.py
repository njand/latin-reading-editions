"""TSV files: a header row, then one row per record. Section ids are `<work>:<division>.<section>`
(`maffei:L1.12`), section 0 a division's heading (HUMAN.md decided 6; works/maffei/HUMAN.md decided 3)."""

import csv
import re
from pathlib import Path

SECTION_ID = re.compile(r"^(?:(?P<work>[a-z][a-z0-9-]*):)?(?P<division>[A-Za-z][A-Za-z0-9]*)\.(?P<section>\d+)$")


def section_id(work, division, section):
    return f"{work}:{division}.{int(section)}"


def parse_section_id(sid):
    """`maffei:L1.12` → ("maffei", "L1", 12); the work may be left off (`L1.12` → (None, "L1", 12))."""
    match = SECTION_ID.match(sid)
    if not match:
        raise ValueError(f"not a section id: {sid!r}")
    return match["work"], match["division"], int(match["section"])


def write(path: Path, rows, header=("id", "text")):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, delimiter="\t", lineterminator="\n", quoting=csv.QUOTE_NONE, escapechar="\\")
        writer.writerow(header)
        for row in rows:
            writer.writerow([str(cell).replace("\t", " ").replace("\n", " ") for cell in row])


def read(path: Path):
    with open(path, encoding="utf-8", newline="") as handle:
        reader = csv.reader(handle, delimiter="\t", quoting=csv.QUOTE_NONE, escapechar="\\")
        header = next(reader)
        return [dict(zip(header, row)) for row in reader]
