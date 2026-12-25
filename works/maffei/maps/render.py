"""The maps for the edition: each map's two SVG pages printed by headless Edge to a PDF of two A5 landscape pages. Run
from the repo root:

  python works/maffei/maps/render.py LAND.geojson FONTS EDGE [NAME ...]

LAND is Natural Earth's 1:50m land (public domain), FONTS the folder of EBGaramond-*.otf (OFL), EDGE msedge.exe, NAME a
map (L1, L2, L3, A, B, C, D, E; L1 if none is given). Every map page has the same box on paper (BOX), so all the margins
agree. The PDFs go to build/maps-print and are copied here for the edition, with the map and its close-ups as PNG for the
EPUB and the key as text (NAME-map.tsv); maps.tsv says before which book each stands. Needs pdftoppm. That output is
committed, so a build of the edition needs none of this. With "-" for LAND, only the copies are made again."""

import pathlib
import shutil
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE.parents[2] / "build" / "maps-print"
BOX = (184.0, 129.5)                    # width and height of a map page's box, mm
LEFT, TOP = (210 - BOX[0]) / 2, (148 - BOX[1]) / 2
PAGE = """<!DOCTYPE html><meta charset="utf-8"><style>@page{size:210mm 148mm;margin:0}body{margin:0}
div{width:210mm;height:147.5mm;padding:%smm 0 0 %smm;box-sizing:border-box;break-after:page}div:last-child{break-after:auto}
img{display:block;width:%smm;height:%smm}</style>
<div><img src="NAME-map-print.svg"></div><div><img src="NAME-map-print-key.svg"></div>""" % (TOP, LEFT, *BOX)
DPI = 220
INSETS = {                              # the close-ups on the second page: left, top, right, bottom, mm on the page
    "L1": [(13.2, 12.9, 142.6, 65.1)], "L2": [(13.5, 14.4, 120.8, 84.7)], "L3": [(13.5, 14.4, 149.6, 70.3)],
    "A": [(144.8, 13.5, 196.6, 131.2)], "B": [(13.5, 15.2, 196.6, 67.0)], "C": [(13.5, 14.4, 197.0, 76.7)],
    "D": [(13.5, 14.4, 192.4, 76.7), (13.5, 80.4, 101.2, 136.5)], "E": [(13.5, 15.7, 196.2, 80.9)]}


def render(name, land, fonts, edge):
    OUT.mkdir(parents=True, exist_ok=True)
    args = [land, str(HERE / f"places-{name}.tsv"), str(OUT)]
    args += ["only", str(OUT), "nogrey", "fonts", fonts] if name == "L1" else [fonts]
    subprocess.run([sys.executable, "-B", "-I", "-X", "utf8", str(HERE / f"map_{name}.py"), *args], check=True)
    html, pdf = OUT / f"{name}.html", OUT / f"{name}-map.pdf"
    html.write_text(PAGE.replace("NAME", name), encoding="utf-8")
    pdf.unlink(missing_ok=True)
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as profile:
        subprocess.run([edge, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", f"--user-data-dir={profile}",
                        f"--print-to-pdf={pdf}", html.as_uri()], check=True, timeout=60)
    return pdf


def crop(pdf, page, left, top, width, height, target):
    """Part of a page, given in mm, as a PNG."""
    x, y, w, h = (str(round(v / 25.4 * DPI)) for v in (left, top, width, height))
    subprocess.run(["pdftoppm", "-r", str(DPI), "-png", "-singlefile", "-f", str(page), "-x", x, "-y", y, "-W", w, "-H", h,
                    str(pdf), str(target)], check=True)


def main(land, fonts, edge, *names):
    for name in names or ("L1",):
        pdf = OUT / f"{name}-map.pdf" if land == "-" else render(name, land, fonts, edge)
        shutil.copy(pdf, HERE)
        shutil.copy(OUT / f"{name}-map.tsv", HERE)
        crop(pdf, 1, LEFT, TOP, *BOX, HERE / f"{name}-map")
        for k, (x0, y0, x1, y1) in enumerate(INSETS[name], 1):
            crop(pdf, 2, x0, y0, x1 - x0, y1 - y0, HERE / f"{name}-insets{k if k > 1 else ''}")


if __name__ == "__main__":
    main(*sys.argv[1:])
