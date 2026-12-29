"""python -m pipeline <command>

  config WORK                         the work's config (works/WORK/work.tsv), checked and summarized
  fetch WORK [--witness KEY…]         download the base edition's and the voters' scans → sources/WORK/; for an
        [--canvases A-B] [--hocr]     archive.org witness its OCR text, hOCR search text and page index (--hocr: the
                                      full hOCR too); for an MDZ witness its manifest and, with --canvases, those
                                      pages' hOCR. Writes works/WORK/data/witnesses/scans.tsv
  lines WORK DIVISION [--leaves A-B]  phase 1's vote: the base's OCR lines for the division, each word checked against
                                      the voters' (pages from data/witnesses/leaves.tsv; --leaves overrides the base's)
                                      → data/witnesses/voted/DIVISION.voted.tsv and .doubts.tsv
  lines WORK --heads --leaves A-B     each base page's running head and book titles, for finding a division's pages
  pages WORK DIVISION [--leaves A-B]  phase 1's reading where the pages are typed as printed (pipeline/pages.py):
        [--check]                     read/DIVISION/nNNNN.txt → read/DIVISION.read.tsv and .doubts.tsv; --check only
                                      lists, page by page, where the reading and the voted OCR differ
  orig WORK DIVISION                  the printed text: data/witnesses/read/DIVISION.read.tsv → text/orig/DIVISION.xml
                                      (TEI, docs/tei.md), checked; never overwrites an approved file
  score WORK DIVISION [--wrong]        the voted lines (and raw OCR) scored on the gold pages read on the image
                                      (data/calibration/gold/); --wrong lists the voted words still wrong
  propose WORK DIVISION [--force]     phase 2's spelling and macrons: text/orig/DIVISION.xml → the draft
                                      text/draft/DIVISION.xml (checked) and data/review/DIVISION-NN.md items, with
                                      DIVISION-propose.md (totals, words no source marks); keeps a decided review
                                      file; --force overwrites a draft changed since propose wrote it. Refuses a
                                      settled division (text/DIVISION.xml exists, or data/status.tsv says settled)
                                      and writes nothing; no flag overrides that
  check WORK [DIVISION…]              the TEI check (docs/tei.md) on the work's text/, text/draft/ and text/orig/ files
  build WORK [--version V]            the settled divisions (text/) as build/WORK/WORK.epub and WORK.pdf (LuaLaTeX);
        [--only epub|pdf]             fails on a LaTeX error, an overfull line or a missing glyph
  review check FILE…                  every Apply line of a review file, tried in order on a copy: does it match once?
  review apply FILE… [--items N…]     apply the accepted items (or those numbered, or --all); a dry run unless --write;
        [--all] [--write]             all or nothing
  latin CMD …                         read-only latin-ref lookups (macron, macron-check --text, ls, attest, …)

Downloads are cached; --refresh downloads again."""

import argparse
import datetime
import sys

import pathlib

from pipeline import archive, epub, latin, lines, mdz, orig, pages, paths, pdf, propose, review, score, tei, tsv, works


def span(text):
    """`12-40` or `12` → range."""
    first, _, last = text.partition("-")
    return range(int(first), int(last or first) + 1)


def cmd_config(args):
    work = works.load(args.work)
    print(f"{work.name}: {work.author}, {work.title} (cited {work.short})")
    print(f"  base   {work.base.key}: {work.base.library} {work.base.volume}")
    for voter in work.voters:
        print(f"  voter  {voter.key}: {voter.library} {voter.volume}")
    print(f"  {len(work.divisions)} divisions: {' '.join(work.division_ids())}")
    return 0


def cmd_fetch(args):
    work = works.load(args.work)
    chosen = [work.witness(key) for key in args.witness] if args.witness else [work.base, *work.voters]
    rows = []
    for witness in chosen:
        if witness.library == "archive":
            rows.append(archive.fetch(work.name, witness, hocr=args.hocr, refresh=args.refresh))
            print(f"{witness.key}: archive.org {witness.volume}, {rows[-1][3]} images")
        else:
            count = mdz.canvas_count(work.name, witness)
            got = mdz.fetch(work.name, witness, span(args.canvases), args.refresh) if args.canvases else 0
            rows.append((witness.key, witness.library, witness.volume, count, "MDZ hOCR",
                         f"https://www.digitale-sammlungen.de/view/{witness.volume}", witness.note))
            print(f"{witness.key}: MDZ {witness.volume}, {count} canvases" + (f", {got} hOCR pages" if args.canvases else ""))
    if not args.witness:
        tsv.write(paths.witnesses(work.name) / "scans.tsv", rows,
                  header=("key", "library", "volume", "images", "ocr", "url", "note"))
    return 0


def cmd_lines(args):
    work = works.load(args.work)
    if args.heads:
        if not args.leaves:
            raise SystemExit("lines --heads needs --leaves A-B")
        for leaf, head, titles in lines.heads(work, span(args.leaves)):
            print(f"{leaf:4d}  {head}" + (f"   ‖ {titles}" if titles else ""))
        return 0
    if not args.division:
        raise SystemExit("lines: give a division (or --heads)")
    if args.division not in work.division_ids():
        raise SystemExit(f"lines: no division {args.division!r} in {work.name}")
    report = lines.make(work, args.division, span(args.leaves) if args.leaves else None)
    print(" ".join(f"{k}={v}" for k, v in report.items()))
    return 0


def cmd_pages(args):
    if args.check:
        first, _, last = (args.leaves or "").partition("-")
        pages.check(args.work, args.division, range(int(first), int(last or first) + 1) if first else None)
        return
    done = pages.merge(args.work, args.division)
    print(f"{args.division}: {len(done)} pages merged" + (f", {done[0]}-{done[-1]}" if done else ""))


def cmd_orig(args):
    work = works.load(args.work)
    print(orig.write(work, args.division))
    return 0


def cmd_propose(args):
    work = works.load(args.work)
    if args.division not in work.division_ids():
        raise SystemExit(f"propose: no division {args.division!r} in {work.name}")
    report = propose.run(work, args.division, force=args.force)
    hows, kinds = report["hows"], report["kinds"]
    print(f"{report['words']} words: " + ", ".join(f"{k} {n}" for k, n in hows.most_common()))
    print("respelled: " + ", ".join(f"{k} {n}" for k, n in kinds.most_common()))
    print(f"{report['unknown_forms']} forms no source marks")
    for path in [report["draft"], *report["written"], report["summary"]]:
        print(f"→ {path.relative_to(paths.ROOT).as_posix()}")
    for path in report["kept"]:
        print(f"kept (decided): {path.relative_to(paths.ROOT).as_posix()}")
    return 0


def cmd_check(args):
    work = works.load(args.work)
    divisions = args.divisions or work.division_ids()
    bad = 0
    for division in divisions:
        for layer, path in (("text", paths.text(work.name) / f"{division}.xml"),
                            ("text", paths.text(work.name) / "draft" / f"{division}.xml"),
                            ("orig", paths.text(work.name) / "orig" / f"{division}.xml")):
            if not path.exists():
                continue
            problems = tei.check(path.read_text(encoding="utf-8"), layer, division, work.first.get(division, 1))
            print(f"{path.relative_to(paths.ROOT)}: " + ("ok" if not problems else f"{len(problems)} problems"))
            for problem in problems:
                print(f"  {problem}")
            bad += bool(problems)
    return 1 if bad else 0


def cmd_build(args):
    out = paths.BUILD / args.work
    if args.only != "pdf":
        stamp = datetime.datetime.now(datetime.timezone.utc)
        print(epub.write(args.work, out / f"{args.work}.epub", args.version, stamp).relative_to(paths.ROOT))
    if args.only != "epub":
        print(pdf.write(args.work, out / f"{args.work}.pdf", args.version).relative_to(paths.ROOT))
    return 0


def cmd_review(args):
    items = []
    for name in args.files:
        items += review.parse(pathlib.Path(name).read_text(encoding="utf-8"))
    chosen = items if args.action == "check" else review.select(items, args.items or (), args.all)
    outcomes, texts = review.apply(chosen)
    for o in outcomes:
        where = f"{o.replacement.vid} {o.replacement.column} (line {o.replacement.line})" if o.replacement else str(o.path)
        print(f"{o.status:10} {where}" + (f"  {o.note}" if o.note else ""))
    failures = review.failed(outcomes)
    print(f"{len(chosen)} items, {len(outcomes)} outcomes, {len(failures)} failed")
    if args.action == "apply" and args.write:
        if failures:
            print("nothing written: every replacement must apply")
            return 1
        review.write(texts)
        print(f"written: {', '.join(str(p.relative_to(paths.ROOT)) for p in texts)}")
    return 1 if failures else 0


def cmd_score(args):
    w = works.load(args.work)
    results = score.division(w, args.division)
    if not results:
        print(f"score: no gold pages for {args.division}")
        return 1
    for gold, column, r in results:
        print(f"{gold.name}  {column:5}  {r['words']} words  right {r['right']} ({100 * r['right'] / r['words']:.1f}%)"
              f"  exact {r['exact']} ({100 * r['exact'] / r['words']:.1f}%)")
        if args.wrong and column == "voted":
            for g, c in r["wrong"]:
                print(f"    {g!r} → {c!r}")
    return 0


def main(argv):
    sys.stdout.reconfigure(encoding="utf-8")
    if argv and argv[0] == "latin":
        return latin.run(argv[1:])
    parser = argparse.ArgumentParser(prog="python -m pipeline", description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("config")
    p.add_argument("work")
    p.set_defaults(run=cmd_config)
    p = sub.add_parser("fetch")
    p.add_argument("work")
    p.add_argument("--witness", nargs="+")
    p.add_argument("--canvases")
    p.add_argument("--hocr", action="store_true")
    p.add_argument("--refresh", action="store_true")
    p.set_defaults(run=cmd_fetch)
    p = sub.add_parser("lines")
    p.add_argument("work")
    p.add_argument("division", nargs="?")
    p.add_argument("--leaves")
    p.add_argument("--heads", action="store_true")
    p.set_defaults(run=cmd_lines)
    p = sub.add_parser("pages")
    p.add_argument("work")
    p.add_argument("division")
    p.add_argument("--leaves")
    p.add_argument("--check", action="store_true")
    p.set_defaults(run=cmd_pages)
    p = sub.add_parser("orig")
    p.add_argument("work")
    p.add_argument("division")
    p.set_defaults(run=cmd_orig)
    p = sub.add_parser("propose")
    p.add_argument("work")
    p.add_argument("division")
    p.add_argument("--force", action="store_true")
    p.set_defaults(run=cmd_propose)
    p = sub.add_parser("check")
    p.add_argument("work")
    p.add_argument("divisions", nargs="*")
    p.set_defaults(run=cmd_check)
    p = sub.add_parser("build")
    p.add_argument("work")
    p.add_argument("--version", default="")
    p.add_argument("--only", choices=("epub", "pdf"))
    p.set_defaults(run=cmd_build)
    p = sub.add_parser("review")
    p.add_argument("action", choices=("check", "apply"))
    p.add_argument("files", nargs="+")
    p.add_argument("--items", nargs="+", type=int)
    p.add_argument("--all", action="store_true")
    p.add_argument("--write", action="store_true")
    p.set_defaults(run=cmd_review)
    p = sub.add_parser("score")
    p.add_argument("work")
    p.add_argument("division")
    p.add_argument("--wrong", action="store_true")
    p.set_defaults(run=cmd_score)
    sub.add_parser("latin", help="read-only latin-ref lookups (see `latin --help`)")
    args = parser.parse_args(argv)
    return args.run(args)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
