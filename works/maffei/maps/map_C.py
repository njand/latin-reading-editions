"""Regional map C (draft): the Red Sea and the Persian Gulf, Suez to Hormuz, with Abyssinia; map_base.py's drawing, without voyages.

python -I map_C.py LAND.geojson places-C.tsv OUTDIR FONTS

It serves several books, so it has no lines of voyages and no key of them, and the index is ordered by book and section. "first" in
places-C.tsv is the first section of books 4, 5, 7, 8 and 11 that names the place; books 14 and 16 are to be added when their places are done.
Positions are those of data/places.tsv, but two rows there have none: Arquīcum is from Wikidata (Hergigo, Q2861578, read 2026-12-24), Xoar from
places-L3.tsv. Peoples and kingdoms (Gedrōsiī, Fartacum, Adel, Carmānia, Abassia) are region names, not dots."""

import importlib.util
import math
import pathlib
import sys

spec = importlib.util.spec_from_file_location("map_base", pathlib.Path(__file__).resolve().parent / "map_base.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

# the frame: the same width on paper as book 1
WIDTH = m.W
m.LON0, m.LON1, m.LAT0, m.LAT1 = 28.0, 62.0, 10.0, 34.0
m.S = WIDTH / (m.LON1 - m.LON0); m.H = (m.LAT1 - m.LAT0) * m.S
m.MAIN = m.View(m.LON0, m.LAT1, m.S, m.M, m.M, m.W, m.H)
m.GRAT_LONS = range(30, 62, 10)
m.ENCLOSED = []   # at this scale both gulfs are wide enough for all the water lines

# no voyages
m.ROUTES, m.A4_ROUTES, m.ROUTE_NO, m.VOYAGES, m.ROUNDELS = [], {}, {}, [], []
m.LAND_LEGS, m.INLAND, m.CLOSE, m.END_BAR, m.CALLS = {}, None, {}, set(), {}
m.INSET_ROUNDELS, m.INSET_LANES, m.INSET_ROUTE_W, m.CHEV_INSETS = {}, {}, {}, set()

m.LABEL_FORMS = {"Arōmata prōmunturium": "Arōmata\nprōmunturium", "Philoteras (Alcocer)": "Philoteras\n(Alcocer)",
                 "Suāquenum (Aspis)": "Suāquenum\n(Aspis)"}
m.INSETS = [
    dict(num="I", lon0=38.1, lon1=41.5, lat0=14.6, lat1=16.5, s=190.0, at=(0, 0),
         places=["Mazua", "Arquīcum", "Vīsiōnis ædēs", "Baroa", "Dalaca"]),
    dict(num="II", lon0=41.7, lon1=45.9, lat0=12.2, lat1=15.8, s=100.3, at=(0, 0), numside=1,
         places=["Camarānum", "Ceilīfum", "Zebītum", "Mehum", "Elach", "Adenum"]),
]
m.INSET_NUMS = "I–II"
m.INDEX_Y, m.INDEX_COLS = 446.0, (0, 270, 530, 800); m.INDEX_SHORT = {"prōmunturium": "prōm."}
m.NO_DOT = {"Faucēs Erythrææ"}   # the strait itself; its name has a leader
m.A4_POS_INSET = {"I": {"Mazua": (17.0, 2.0, "start"), "Arquīcum": (-8.0, 6.0, "end")},
                  "II": {"Camarānum": (-10.0, 5.0, "end"), "Ceilīfum": (18.0, 6.0, "start"), "Mehum": (4.0, 18.0, "start"), "Elach": (-8.0, 4.5, "end"), "Adenum": (6.0, 14.0, "start")}}
m.INSET_REGIONS = {"I": [("ABASSIA", 15.95, 38.72, 15, 4)], "II": [("ARABIA FĒLĪX", 14.75, 44.6, 14, 3)]}
m.A4_POS = {"Pēlūsium": (4.0, 17.0, "start"), "Philoteras\n(Alcocer)": (-8.0, 4.0, "end"), "Gidda": (6.0, -8.0, "start"), "Meca": (8.0, 7.5, "start"), "Avalitēs (Zeila)": (10.0, 2.0, "start"),
            "Reixelum": (11.0, 4.5, "start"), "Mascatum": (10.0, -3.0, "start"), "Calajātum": (-8.0, 7.0, "end"),
            "Curiātum": (8.0, 9.0, "start"), "Armūzia": (4.0, -13.0, "middle"), "Dofar": (5.0, 15.0, "start"), "Meten": (4.0, 17.0, "start"), "Socotora": (20.0, 4.5, "start")}
m.A4_LEADER = {"Faucēs Erythrææ": (82.0, 17.0, "start"), "Elāna (Tōrum)": (-60.0, 4.5, "end"), "Baharēnum": (-24.0, 12.0, "end"), "Queixomen": (-12.0, -30.0, "end")}
m.BIG_POS = {}
m.REGIONS = [("ARABIA", 20.6, 47.2, 30, 14), ("ĀFRICA", 21.0, 31.5, 26, 9), ("ÆGYPTUS", 25.2, 30.1, 15, 3), ("ABASSIA", 13.6, 37.0, 17, 5), ("ÆTHIOPIA", 10.7, 36.0, 17, 6),
             ("PERSIS", 32.3, 50.0, 17, 6), ("CARMĀNIA", 28.6, 57.6, 14, 3), ("GEDRŌSIĪ", 26.2, 60.2, 12, 1), ("ADEL", 10.5, 42.3, 14, 4), ("ARABIA FĒLĪX", 16.5, 46.5, 12, 2),
             ("FARTACUM", 16.6, 51.2, 12, 1), ("SINUS ARABICUS", 19, 39.5, 9, 2), ("SINUS PERSICUS", 26.5, 52, 9, 2)]
m.A4_REGION_MOVE = {}; m.REGION_ROT_A4 = {}; m.REGION_SIZE = {}
m.SEA_LABELS = ()
m.SEA_FIT = {"ŌCEANUS ARABICUS": ((14.6, 57.0), (13.0, 18.0, 53.0, 61.0), (18,), (6,))}
m.GULFS = {"SINUS ARABICUS": [(33.6, 27.9), (35.0, 25.6), (36.6, 23.0), (38.0, 20.4), (39.6, 18.0), (41.2, 15.8), (42.4, 14.0)],
           "SINUS PERSICUS": [(48.9, 29.4), (50.0, 28.3), (51.3, 27.2), (52.8, 26.2), (54.4, 25.8), (55.8, 26.2)]}
GULF_SIZE = {"SINUS ARABICUS": (18, 6.0, 0.0, 0.0), "SINUS PERSICUS": (13, 1.5, 0.0, 0.0)}   # size, letter-spacing, sideways and lengthwise shift
m.CART_TOP = True
m.CART_TEXT = ("Arabia et Abassia", "sinus Arabicus et sinus Persicus", "ad librōs IV, V, VII, VIII, XI")


def fit_gulf(lab, polys, lines, space):
    """The gulf's name at the size set here: map_base.py's sizes are for a map four times smaller in scale."""
    size, sp, off, along = GULF_SIZE[lab]
    P, boxes = m.gulf_text(m.GULFS[lab], size, sp, off, lab, along)
    if not P:
        return None
    coast = sum(m.on_land(b, polys) for b in boxes)
    print(lab, "letters' boxes touching land:", coast)
    return (0, 0, 0, 0, 0), size, sp, off, P, boxes, along


def order(p):
    b, s = p["first"][1:].split(".")
    return int(b), int(s), p["label"]


def key_c(st, pls, route_names, grey, rx, ry, iy):
    """map_base.py's index of places without the list of voyages, by book and section."""
    ink, font, soft = st["key_ink"], st["font"], st["key_soft"]
    x0, per, rh = 12.0, math.ceil(len(pls) / 4), 25
    lx = x0 + 210
    o = [f'<g font-family="{font}" fill="{ink}">', f'<text x="{x0}" y="{iy}" font-size="17" letter-spacing="3">INDEX LOCŌRUM</text>',
         f'<circle cx="{lx}" cy="{iy - 5}" r="2.9" fill="{ink}" stroke="{ink}"/><text x="{lx + 10}" y="{iy}" font-size="14.5">locus certus</text>',
         f'<circle cx="{lx + 130}" cy="{iy - 5}" r="2.9" fill="{st["paper"]}" stroke="{ink}"/><text x="{lx + 140}" y="{iy}" font-size="14.5">locus incertus</text>',
         f'<rect x="{lx + 270}" y="{iy - 12}" width="16" height="12" fill="none" stroke="{ink}" stroke-width="0.8"/>'
         f'<text x="{lx + 292}" y="{iy}" font-size="14.5">{m.INSET_NUMS} partēs amplius dēpictæ</text>']
    for i, p in enumerate(sorted(pls, key=order)):
        c, r = divmod(i, per)
        x, y = x0 + m.INDEX_COLS[c], iy + 30 + r * rh
        q = "?" if p["inferred"] == "1" else ""
        o.append(f'<text x="{x + 40:.1f}" y="{y:.1f}" font-size="13.5" text-anchor="end" fill="{soft}">{p["first"].removeprefix("L")}</text>'
                 f'<text x="{x + 50:.1f}" y="{y:.1f}" font-size="14.5"><tspan font-style="italic">{m.escape(m.shorten(p["label"].replace(chr(10), " ")))}</tspan>'
                 f'<tspan fill="{soft}"> · {m.escape(p["modern"])}{q}</tspan></text>')
    o.append('</g>')
    return "\n".join(o), iy + 30 + per * rh


m.fit_gulf, m.key_a4 = fit_gulf, key_c


if __name__ == "__main__":
    rings = m.raw_rings(sys.argv[1]); out = sys.argv[3]; m.FONT_DIR = sys.argv[4]
    pls = [dict(p, label=m.LABEL_FORMS.get(p["label"], p["label"])) for p in m.places(sys.argv[2])]
    with open(f"{out}/C-map.tsv", "w", encoding="utf-8", newline="\n") as f:      # the key as text, for the EPUB
        f.write("kind\tkey\tname\tnote\n")
        for p in sorted(pls, key=order):
            f.write(f"place\t{p['first']}\t{p['label'].replace(chr(10), ' ')}\t{p['modern']}{'?' if p['inferred'] == '1' else ''}\n")
    r = {}
    open(f"{out}/C-map-print.svg", "w", encoding="utf-8").write(m.book_type(m.build_a4(rings, pls, report=r, route_names="roundels")))
    open(f"{out}/C-map-print-key.svg", "w", encoding="utf-8").write(m.book_type(m.build_facing(rings, pls, report=r)))
    with open(f"{out}/C-report.txt", "w", encoding="utf-8") as f:
        for k, v in r.items():
            f.write(f"== {k} ==\n" + "\n".join(map(str, v)) + "\n")
