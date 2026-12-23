"""A work's config: works/<work>/work.tsv.

Columns `field`, `value`, `note`; a field may repeat where it lists things, in order:

  byline                   a line of the title page's author, in the genitive as Latin title pages have it; repeats
  title, author, short     the work's title, author and short title for citations (*Hist. Ind.*)
  witness                  `<key> <library> <volume>`: one printing's scan; library is `archive` (an archive.org
                           item) or `mdz` (an MDZ id); the note says which printing it is
  base                     the key of the base edition's witness
  voter                    the key of a voting witness, in the order they vote
  division                 a division id (`Ded`, `L1` … `L16`), in reading order; the note names it
"""

from dataclasses import dataclass, field

from pipeline import paths, tsv

LIBRARIES = ("archive", "mdz")
FIELDS = ("title", "author", "byline", "short", "witness", "base", "voter", "division")


@dataclass(frozen=True)
class Witness:
    key: str
    library: str
    volume: str
    note: str = ""


@dataclass
class Work:
    name: str
    title: str = ""
    author: str = ""
    short: str = ""
    byline: list = field(default_factory=list)          # [str]
    witnesses: dict = field(default_factory=dict)      # key → Witness, in file order
    base: Witness = None
    voters: list = field(default_factory=list)          # [Witness]
    divisions: list = field(default_factory=list)       # [(id, note)]

    def division_ids(self):
        return [d for d, _ in self.divisions]

    def witness(self, key):
        if key not in self.witnesses:
            raise SystemExit(f"{self.name}: no witness {key!r} (known: {', '.join(self.witnesses)})")
        return self.witnesses[key]


def parse(name, rows):
    """A Work from work.tsv's rows ({field, value, note}). Raises SystemExit on a config that cannot be used."""
    work, base, voters = Work(name), None, []
    for n, row in enumerate(rows, 2):
        key, value, note = row.get("field", ""), row.get("value", "").strip(), row.get("note", "")
        where = f"works/{name}/work.tsv line {n}"
        if key not in FIELDS:
            raise SystemExit(f"{where}: unknown field {key!r}")
        if key in ("title", "author", "short"):
            setattr(work, key, value)
        elif key == "byline":
            work.byline.append(value)
        elif key == "witness":
            parts = value.split()
            if len(parts) != 3 or parts[1] not in LIBRARIES:
                raise SystemExit(f"{where}: a witness is `<key> <archive|mdz> <volume>`, not {value!r}")
            if parts[0] in work.witnesses:
                raise SystemExit(f"{where}: witness {parts[0]!r} given twice")
            work.witnesses[parts[0]] = Witness(*parts, note)
        elif key == "base":
            base = value
        elif key == "voter":
            voters.append(value)
        elif key == "division":
            if value in work.division_ids():
                raise SystemExit(f"{where}: division {value!r} given twice")
            if not tsv.SECTION_ID.match(f"{value}.1"):
                raise SystemExit(f"{where}: {value!r} cannot be a division id")
            work.divisions.append((value, note))
    if base is None:
        raise SystemExit(f"works/{name}/work.tsv: no base")
    work.base = work.witness(base)
    work.voters = [work.witness(key) for key in voters]
    if work.base in work.voters:
        raise SystemExit(f"works/{name}/work.tsv: the base cannot also vote")
    return work


def load(name):
    path = paths.work(name) / "work.tsv"
    if not path.exists():
        raise SystemExit(f"no work {name!r}: {path} not found")
    return parse(name, tsv.read(path))
