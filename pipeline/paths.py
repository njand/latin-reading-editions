"""Where things live. Downloads go to sources/ and generated outputs to build/ (both git-ignored); each work's
reviewable data and master copy live under works/<work>/."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

SOURCES = ROOT / "sources"            # raw downloads, cached; never edited; git-ignored
BUILD = ROOT / "build"                # generated outputs; git-ignored
RULES = ROOT / "rules"                # series-wide rules (orthography.tsv)
WORKS = ROOT / "works"


def work(name):
    """works/<name>/: the work's folder."""
    return WORKS / name


def data(name):
    return work(name) / "data"


def witnesses(name):
    """works/<name>/data/witnesses/: OCR witnesses, voted lines and read lines."""
    return data(name) / "witnesses"


def text(name):
    """works/<name>/text/: the reading text (master copy); text/orig/ the printed text; text/draft/ drafts."""
    return work(name) / "text"


def sources(name):
    """sources/<name>/: the work's raw downloads."""
    return SOURCES / name
