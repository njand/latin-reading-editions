"""The map for the edition, printed as Maffei's are (works/maffei/maps/render.py). Run from the repo root:

    python works/rougemont/maps/render.py LAND.geojson FONTS EDGE

First run borders.py (it needs the two Natural Earth files it names). The PDF, the map and its close-ups as PNG and the key as text
are copied here for the edition; that output is committed, so a build of the edition needs none of this."""
import importlib.util
import pathlib
import shutil
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("render", HERE.parents[1] / "maffei" / "maps" / "render.py")
r = importlib.util.module_from_spec(spec); spec.loader.exec_module(r)
r.INSETS["Hist"] = [(13.2, 14.4, 197.0, 62.0)]


def main(land, fonts, edge):
    here, r.HERE = r.HERE, HERE            # its map script and places are this work's; the page and the copies are the same
    pdf = r.render("Hist", land, fonts, edge)
    shutil.copy(pdf, HERE); shutil.copy(r.OUT / "Hist-map.tsv", HERE)
    r.crop(pdf, 1, r.LEFT, r.TOP, *r.BOX, HERE / "Hist-map")
    x0, y0, x1, y1 = r.INSETS["Hist"][0]
    r.crop(pdf, 2, x0, y0, x1 - x0, y1 - y0, HERE / "Hist-insets")


if __name__ == "__main__":
    main(*sys.argv[1:])
