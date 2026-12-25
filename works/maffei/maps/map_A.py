"""Regional map A (draft): western India, Gujarat to Ceylon, for books 4, 7-11 and 13. map_base.py's drawing without voyages.

python -I map_A.py LAND.geojson places-A.tsv OUTDIR FONTS

Four insets on the facing page: Goa and its forts, Diu, the coast from Bassein to Chaul, Malabar. The rows of places-A.tsv whose kind is
region are drawn as region names, without a dot. The sections are the first in books 4 and 7-11 (book 13's names are not settled)."""

import importlib.util
import math
import pathlib
import sys

spec = importlib.util.spec_from_file_location("map_base", pathlib.Path(__file__).resolve().parent / "map_base.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

# the frame: the page of the other maps, four times their scale
m.LON0, m.LON1, m.LAT0, m.LAT1 = 60.5, 91.5, 3.2, 25.8
m.S = m.W / (m.LON1 - m.LON0)
m.H = (m.LAT1 - m.LAT0) * m.S
m.MAIN = m.View(m.LON0, m.LAT1, m.S, m.M, m.M, m.W, m.H)
m.GRAT_LONS = range(65, 91, 5)
GRAT_LATS = (5, 10, 15, 20, 25)

# no voyages
m.ROUTES = []; m.VOYAGES = []; m.ROUNDELS = []; m.CALLS = {}; m.LAND_LEGS = {}; m.INLAND = None; m.CLOSE = {}; m.END_BAR = set()
m.INSET_LANES = {}; m.INSET_ROUNDELS = {}; m.INSET_ROUTE_W = {}; m.CHEV_INSETS = set()

TWIN = "\u200b"   # marks the Mangalōr of Gujarat apart from Malabar's in the label tables; taken out of what is drawn
m.LABEL_FORMS = {"Cōrī prōmunturium": "Cōrī\nprōmunturium", "Maīnus flūmen": "Maīnus\nflūmen", "Salsetānæ īnsulæ": "Salsetānæ\nīnsulæ"}
m.INDEX_SHORT = {"prōmunturium": "prōm.", "flūmen": "fl."}
m.INSETS = [
    dict(num="I", lon0=73.62, lon1=74.22, lat0=15.10, lat1=15.75, s=470.0, at=(0, 0), numside=1,
         places=["Pangīnum", "Gōa", "Bārdēsium", "Ponda", "Raciolum"]),
    dict(num="II", lon0=70.0, lon1=71.75, lat0=20.0, lat1=21.97, s=155.0, at=(0, 0), numside=2,
         places=["Dīum", "Patane", "Mangalōr" + TWIN, "Madrafāba"]),
    dict(num="III", lon0=72.4, lon1=73.4, lat0=18.32, lat1=19.71, s=220.0, at=(0, 0), numside=2,
         places=["Bazaīnum", "Tānaha", "Salsetānæ\nīnsulæ", "Bandora", "Bombaīnum", "Maīnus\nflūmen", "Nagotane", "Ciaulum"]),
    dict(num="IV", lon0=75.13, lon1=76.95, lat0=9.80, lat1=12.18, s=128.5, at=(0, 0), numside=2,
         places=["Cananor", "Termapatanum", "Coulētum", "Cālecūtum", "Ciālis", "Ciāles amnis", "Panāne", "Catua", "Repelīnum", "Cocīnum"]),
]
ON_MAIN = {"Gōa", "Dīum"}   # in an inset, but named on the main map too
INSET_ONLY = {"Pangīnum", "Bārdēsium", "Ponda", "Raciolum"}   # too near Gōa for a mark of their own on the main map
m.INSET_NUMS = "I–IV"
m.INSET_REGIONS = {"I": [("Ticuarīna īnsula", 15.53, 73.95, 14, 0.5), ("Salsetāna portōria", 15.2125, 74.075, 14, 0.5)], "II": [("CAMBAJA", 21.6, 71.0, 15, 6)]}
m.A4_POS_INSET = {
    "I": {},
    "II": {"Patane": (-5.0, 16.0, "end"), "Dīum": (0.0, 19.0, "middle"), "Madrafāba": (11.0, 21.0, "middle")},
    "III": {"Bandora": (-9.0, 1.0, "end"), "Maīnus\nflūmen": (-10.0, 17.0, "end"), "Bombaīnum": (40.0, 5.0, "start"), "Salsetānæ\nīnsulæ": (-34.0, -4.0, "end")},
    "IV": {"Repelīnum": (6.0, 0.0, "start"), "Cocīnum": (-7.0, 5.0, "end")}}
INSET_LEADER = {"Bombaīnum", "Salsetānæ\nīnsulæ"}   # fixed places in an inset that want a leader line
m.A4_POS = {"Rainelum": (12.0, -3.5, "start"), "Surratum": (10.6, 11.0, "start"), "Damanum": (7.0, 5.0, "start"), "Goga": (-8.0, -18.0, "end"),
            "Colānum": (-6.0, 13.0, "end"), "Cōrī\nprōmunturium": (-6.0, 12.0, "end"), "Columbum": (-7.0, 5.0, "end"),
            "Paleacāte": (7.0, 2.0, "start"), "Meliāpōr": (7.0, 8.0, "start")}
m.A4_LEADER = {}
m.NO_DOT = set(); m.BIG_POS = {"Ceilānum": (68.0, 5.0)}; m.BIG_UP["Ceilānum"] = 3.0
m.REGIONS = [("INDIA", 20.6, 80.4, 24, 14), ("CAMBAJA", 23.6, 71.4, 15, 5), ("MANDOA", 22.3, 77.4, 13, 4), ("DECANIA", 18.4, 76.2, 15, 5),
             ("NARSINGA", 15.0, 77.4, 15, 5), ("CONCANUM", 16.7, 75.2, 11, 2), ("CŌROMANDEL", 12.35, 78.5, 10.5, 1)]
m.A4_REGION_MOVE = {}; m.REGION_ROT_A4 = {}; m.REGION_SIZE = {}
m.GULFS = {}; m.LAND_FIT = {}; m.SEA_LABELS = ()
m.SEA_FIT = {"ŌCEANUS INDICUS": ((12.0, 66.6), (8.0, 14.0, 63.0, 70.0), (17,), (6,)),
             "SINUS GANGĒTICUS": ((14.8, 86.2), (12.0, 17.0, 84.0, 89.0), (14,), (4,))}
m.CART_TOP = False
m.CART_TEXT = ("India Occidentālis", "ā Cambajā ad Ceilānum", "ad librōs IV, VII–XI, XIII")
m.INDEX_Y, m.INDEX_COLS = 398.0, (0, 272, 545, 818)


def neatline(st):
    """map_base's frame, with a scale of single degrees and a number every five."""
    ink, paper, font = st["ink"], st["paper"], st["font"]; M, W, H, S = m.M, m.W, m.H, m.S; x1, y1 = M + W, M + H
    o = [f'<rect x="{M - 14}" y="{M - 14}" width="{W + 28}" height="{H + 28:.1f}" fill="none" stroke="{ink}" stroke-width="1.6"/>',
         f'<rect x="{M}" y="{M}" width="{W}" height="{H:.1f}" fill="none" stroke="{ink}" stroke-width="0.8"/>']
    for lon in range(math.floor(m.LON0), math.ceil(m.LON1)):
        a, b = max(M, m.xy(0, lon)[0]), min(x1, m.xy(0, lon + 1)[0])
        for yy in (M - 7, y1):
            o.append(f'<rect x="{a:.1f}" y="{yy:.1f}" width="{b - a:.1f}" height="7" fill="{ink if lon % 2 else paper}" stroke="{ink}" stroke-width="0.4"/>')
    for lat in range(math.floor(m.LAT0), math.ceil(m.LAT1)):
        a, b = max(M, m.xy(lat + 1, 0)[1]), min(y1, m.xy(lat, 0)[1])
        for xx in (M - 7, x1):
            o.append(f'<rect x="{xx:.1f}" y="{a:.1f}" width="7" height="{b - a:.1f}" fill="{ink if lat % 2 else paper}" stroke="{ink}" stroke-width="0.4"/>')
    for lon in m.GRAT_LONS:
        o.append(f'<text x="{m.xy(0, lon)[0]:.1f}" y="{M - 19}" text-anchor="middle" font-size="12" fill="{ink}" font-family="{font}">{lon}</text>')
    for lat in GRAT_LATS:
        o.append(f'<text x="{M - 18}" y="{m.xy(lat, 0)[1] + 4:.1f}" text-anchor="end" font-size="12" fill="{ink}" font-family="{font}">{lat}</text>')
    return "\n".join(o)


def place_labels(space, items, lines, fixed, base=m.place_labels):
    return base(space, items, lines, {k: (*v[:3], v[3] or k in INSET_LEADER) for k, v in fixed.items()})


def order(p):
    book, sec = p["first"].removeprefix("L").split(".")
    return int(book), int(sec), p["label"]


def index(st, pls, route_names, grey, rx, ry, iy):
    """map_base's index of places over several books, without the key of voyages."""
    ink, font, soft = st["key_ink"], st["font"], st["key_soft"]; X, rh = 12.0, 21.5; lx = X + 210
    o = [f'<g font-family="{font}" fill="{ink}">', f'<text x="{X}" y="{iy}" font-size="17" letter-spacing="3">INDEX LOCŌRUM</text>']
    for x, fill, t in ((lx, ink, "locus certus"), (lx + 130, st["paper"], "locus incertus")):
        o.append(f'<circle cx="{x}" cy="{iy - 5}" r="2.9" fill="{fill}" stroke="{ink}"/><text x="{x + 10}" y="{iy}" font-size="14.5">{t}</text>')
    o.append(f'<rect x="{lx + 270}" y="{iy - 12}" width="16" height="12" fill="none" stroke="{ink}" stroke-width="0.8"/>'
             f'<text x="{lx + 292}" y="{iy}" font-size="14.5">{m.INSET_NUMS} partēs amplius dēpictæ</text>')
    pls = sorted(ALL, key=order); per = math.ceil(len(pls) / 4)
    for i, p in enumerate(pls):
        c, r = divmod(i, per); x = X + m.INDEX_COLS[c]; y = iy + 29 + r * rh
        o.append(f'<text x="{x + 40:.1f}" y="{y:.1f}" font-size="13.5" text-anchor="end" fill="{soft}">{p["first"].removeprefix("L")}</text>'
                 f'<text x="{x + 50:.1f}" y="{y:.1f}" font-size="14.5"><tspan font-style="italic">{m.escape(m.shorten(p["label"].replace(chr(10), " ")))}</tspan>'
                 f'<tspan fill="{soft}"> · {m.escape(p["modern"])}{"?" if p["inferred"] == "1" else ""}</tspan></text>')
    return "\n".join(o + ["</g>"]), iy + 29 + per * rh


m.neatline_a4, m.key_a4, m.place_labels = neatline, index, place_labels


if __name__ == "__main__":
    rings = m.raw_rings(sys.argv[1]); out = sys.argv[3]; m.FONT_DIR = sys.argv[4]
    ALL = [dict(p, label=m.LABEL_FORMS.get(p["label"], p["label"]) + (TWIN if p["id"] == "mangalorguzarat" else "")) for p in m.places(sys.argv[2])]
    dots = [p for p in ALL if p["kind"] != "region"]
    with open(f"{out}/A-map.tsv", "w", encoding="utf-8", newline="\n") as f:      # the key as text, for the EPUB
        f.write("kind\tkey\tname\tnote\n")
        for p in sorted(ALL, key=order):
            f.write(f"place\t{p['first']}\t{p['label'].replace(chr(10), ' ').replace(TWIN, '')}\t{p['modern']}{'?' if p['inferred'] == '1' else ''}\n")
    r = {}; full = [ins["places"] for ins in m.INSETS]
    for ins in m.INSETS:
        ins["places"] = [n for n in ins["places"] if n not in ON_MAIN]
    svg = m.build_a4(rings, [p for p in dots if p["label"] not in INSET_ONLY], report=r, route_names="roundels")
    top = '<g clip-path="url(#frame)">'   # map_base rules every ten degrees of latitude: add the fives
    five = "".join(f'<path d="{m.poly([(lat, m.LON0), (lat, m.LON1)])}" stroke="{m.A4["grat"]}" stroke-width="0.5" fill="none"/>' for lat in GRAT_LATS if lat % 10)
    svg = svg.replace(top, top + five, 1)
    for ins, names in zip(m.INSETS, full):
        ins["places"] = names
    open(f"{out}/A-map-print.svg", "w", encoding="utf-8").write(m.book_type(svg).replace(TWIN, ""))
    open(f"{out}/A-map-print-key.svg", "w", encoding="utf-8").write(m.book_type(m.build_facing(rings, dots, report=r)).replace(TWIN, ""))
    with open(f"{out}/A-report.txt", "w", encoding="utf-8") as f:
        for k, v in r.items():
            f.write(f"== {k} ==\n" + "\n".join(map(str, v)) + "\n")
