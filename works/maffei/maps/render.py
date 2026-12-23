"""Book 1's map for the edition: map_L1.py's two SVG pages printed by headless Edge to L1-map.pdf (two A5 pages, for the
PDF), and, for the EPUB, the map and its insets as PNG and the key as
text (L1-map.tsv). Run from the repo root:

  python works/maffei/maps/render.py LAND.geojson FONTS EDGE

LAND is Natural Earth's 1:50m land (public domain), FONTS the folder of EBGaramond-*.otf (OFL), EDGE msedge.exe.
Needs pdftoppm. The output is committed, so a build of the edition needs none of this."""

import pathlib
import shutil
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
PAGE = """<!DOCTYPE html><meta charset="utf-8"><style>@page{size:210mm 148mm;margin:0}body{margin:0}
div{width:210mm;height:147.5mm;display:flex;align-items:center;justify-content:center;break-after:page}
div:last-child{break-after:auto}</style>
<div><img src="L1-map-print.svg"></div><div><img src="L1-map-print-key.svg"></div>"""
DPI = 220
INSETS = (71, 100, 962, 462)            # the insets on the second page, in pixels at 170 dpi


def main(land, fonts, edge):
    out = HERE.parents[2] / "build" / "maps-print"
    out.mkdir(parents=True, exist_ok=True)
    subprocess.run([sys.executable, "-I", str(HERE / "map_L1.py"), land, str(HERE / "places-L1.tsv"), str(out), "only",
                    str(out), "nogrey", "fonts", fonts], check=True)
    (out / "print.html").write_text(PAGE, encoding="utf-8")
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as profile:
        subprocess.run([edge, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", f"--user-data-dir={profile}",
                        f"--print-to-pdf={out / 'L1-map.pdf'}", (out / "print.html").as_uri()], check=True, timeout=60)
    shutil.copy(out / "L1-map.pdf", HERE)
    shutil.copy(out / "L1-map.tsv", HERE)
    crop = ["pdftoppm", "-r", str(DPI), "-png", "-singlefile"]
    x0, y0, x1, y1 = (round(v * DPI / 170) for v in INSETS)
    mx, my, mw, mh = (round(v * DPI / 170) for v in (106, 74, 1192, 840))
    subprocess.run(crop + ["-f", "1", "-x", str(mx), "-y", str(my), "-W", str(mw), "-H", str(mh), str(HERE / "L1-map.pdf"),
                           str(HERE / "L1-map")], check=True)
    subprocess.run(crop + ["-f", "2", "-x", str(x0), "-y", str(y0), "-W", str(x1 - x0), "-H", str(y1 - y0),
                           str(HERE / "L1-map.pdf"), str(HERE / "L1-insets")], check=True)


if __name__ == "__main__":
    main(*sys.argv[1:])
