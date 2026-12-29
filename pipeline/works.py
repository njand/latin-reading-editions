"""A work's config: works/<work>/work.tsv.

Columns `field`, `value`, `note`; a field may repeat where it lists things, in order:

  byline                   a line of the title page's author, in the genitive as Latin title pages have it; repeats
  title, author, short     the work's title, author and short title for citations (*Hist. Ind.*)
  witness                  `<key> <library> <volume>`: one printing's scan; library is `archive` (an archive.org
                           item) or `mdz` (an MDZ id); the note says which printing it is
  base                     the key of the base edition's witness
  voter                    the key of a voting witness, in the order they vote
  facing                   the key of a voter whose scan shows the edge of the facing page: its words outside the text
                           block do not vote; repeats
  head                     a running head of the work's printings (`ICARIA`), so that `lines` keeps it out of the text;
                           repeats; without one, Maffei's heads and LIBER … are looked for
  division                 a division id (`Ded`, `L1` … `L16`), in reading order; the note names it
  first                    `<division> <number>`: the number its first section has, where the book numbers its sections on
                           from one division to the next (Bidermann's tales, numbered through each book); without it, 1
  titles                   `<division> <file>`: the table of its sections' titles, a path in the work's folder
  plain                    a division whose sections are cited by their number alone (Icaria 82); repeats

For the published formats (pipeline/edition.py), each a path in the work's folder or Latin text:

  textus                   the colophon's sentence on where the text comes from and what the editor added
  credit                   a line of the colophon on a library whose scans were used; the note is its address; repeats
  preface                  the editor's preface: a title line, then paragraphs with an empty line between
  index                    `<division> <title>`: an index of that division's section titles after it
  spacing                  `roomy`: the PDF with wider spacing and margins (pdf.ROOMY); without it, the closer page
  headed                   a division whose every section opens with its own printed number and title (Rossi's `XXXI. Monitis
                           Patrum …`): a title line that begins with the next roman number starts that section (orig.py)
  parts                    `<division> <file>`: the parts a division falls into (Rougemont's Pars prīma …), a table of the
                           section each begins at and its title
  key                      `<file> <title>`: a table (name, key) printed at the end, the author's key to his names
"""

from dataclasses import dataclass, field

from pipeline import paths, tsv

LIBRARIES = ("archive", "mdz")
FIELDS = ("title", "author", "byline", "short", "witness", "base", "voter", "facing", "head", "division", "titles", "plain",
          "textus", "credit", "preface", "index", "key", "parts", "spacing", "first", "headed")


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
    heads: list = field(default_factory=list)           # [str] running heads; [] for lines.HEADS
    witnesses: dict = field(default_factory=dict)      # key → Witness, in file order
    base: Witness = None
    voters: list = field(default_factory=list)          # [Witness]
    facing: list = field(default_factory=list)          # [str] keys of voters read only inside their text block
    divisions: list = field(default_factory=list)       # [(id, note)]
    titles: dict = field(default_factory=dict)          # division → its table of section titles, a path in the work's folder

    plain: list = field(default_factory=list)           # [str] divisions cited by the section's number alone
    textus: str = ""
    credits: list = field(default_factory=list)         # [(text, address)]
    preface: str = ""
    index: dict = field(default_factory=dict)           # division → the title of the index of its sections
    parts: dict = field(default_factory=dict)           # division → its table of parts (section, title), a path in the work's folder
    key: tuple = ()                                     # (file, title)
    spacing: str = ""                                   # "" or roomy
    headed: list = field(default_factory=list)          # divisions whose sections each have a printed, numbered heading
    first: dict = field(default_factory=dict)           # division → the number of its first section, where it is not 1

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
        if key in ("title", "author", "short", "textus", "preface"):
            setattr(work, key, value)
        elif key == "spacing":
            if value != "roomy":
                raise SystemExit(f"{where}: `spacing` is `roomy` or left out, not {value!r}")
            work.spacing = value
        elif key == "byline":
            work.byline.append(value)
        elif key == "facing":
            work.facing.append(value)
        elif key == "head":
            work.heads.append(value)
        elif key == "headed":
            work.headed.append(value)
        elif key == "plain":
            work.plain.append(value)
        elif key == "credit":
            work.credits.append((value, note))
        elif key == "index":
            work.index.update([value.split(maxsplit=1)])
        elif key == "key":
            work.key = tuple(value.split(maxsplit=1))
        elif key == "first":
            parts = value.split()
            if len(parts) != 2 or not parts[1].isdecimal() or int(parts[1]) < 1:
                raise SystemExit(f"{where}: `first` is `<division> <number>`, not {value!r}")
            work.first[parts[0]] = int(parts[1])
        elif key == "parts":
            work.parts.update([value.split(maxsplit=1)])
        elif key == "titles":
            work.titles.update([value.split(maxsplit=1)])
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
    for key in work.facing:
        if key not in voters or work.witness(key).library != "mdz":
            raise SystemExit(f"works/{name}/work.tsv: `facing` takes an MDZ voter, not {key!r}")
    if lost := set(work.first) - set(work.division_ids()):
        raise SystemExit(f"works/{name}/work.tsv: `first` names no division: {', '.join(sorted(lost))}")
    if lost := set(work.headed) - set(work.division_ids()):
        raise SystemExit(f"works/{name}/work.tsv: `headed` names no division: {', '.join(sorted(lost))}")
    if work.base in work.voters:
        raise SystemExit(f"works/{name}/work.tsv: the base cannot also vote")
    return work


def load(name):
    path = paths.work(name) / "work.tsv"
    if not path.exists():
        raise SystemExit(f"no work {name!r}: {path} not found")
    return parse(name, tsv.read(path))


def first_section(path):
    """The number of the first section of a division's file, works/<work>/text/[orig/ or draft/]<division>.xml."""
    folder = path.parent if path.parent.name == "text" else path.parent.parent
    config = folder.parent / "work.tsv"
    return parse(folder.parent.name, tsv.read(config)).first.get(path.stem, 1) if config.exists() else 1
