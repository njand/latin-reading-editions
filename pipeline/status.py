"""Where each division stands: works/<work>/data/status.tsv (`division phase status date evidence`), one row per
division, kept by hand. A division is settled when its reading text is the master copy (text/<div>.xml) or its row
says `settled`; a settled division changes only by accepted Apply lines (CLAUDE.md, Rules), so the commands that
write drafts and review files refuse it."""

from pipeline import paths, tsv


def path(work):
    return paths.data(work) / "status.tsv"


def load(work):
    """division → its row (a dict of the columns); {} when there is no status.tsv."""
    source = path(work)
    if not source.exists():
        return {}
    return {row["division"]: row for row in tsv.read(source) if row.get("division")}


def settled(work, division):
    """Why the division is settled (a sentence naming the evidence), or None if it is not."""
    reasons = []
    master = paths.text(work) / f"{division}.xml"
    if master.exists():
        reasons.append(f"its reading text is the master copy ({master.relative_to(paths.work(work)).as_posix()})")
    row = load(work).get(division)
    if row and row.get("status", "").strip() == "settled":
        reasons.append(f"data/status.tsv marks it settled ({row.get('date', '')}; {row.get('evidence', '')})")
    return " and ".join(reasons) or None
