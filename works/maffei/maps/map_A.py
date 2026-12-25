"""Regional map A (draft): western India, Gujarat to Ceylon, for books 4 and 7-16. map_base.py's drawing without voyages.

python -I map_A.py LAND.geojson places-A.tsv OUTDIR FONTS

India is taller than it is wide, so the first page has a narrow main map and, beside it, the title and three close-ups; the facing
page has the index of places and the other three. The rows of places-A.tsv whose kind is region are drawn as names, without a dot (lands,
and two river mouths and an island that share another place's point). The sections are the first in books 4 and 7-16."""

import importlib.util
import math
import pathlib
import sys

spec = importlib.util.spec_from_file_location("map_base", pathlib.Path(__file__).resolve().parent / "map_base.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

# The land files of the close-ups, in LAND's folder (Natural Earth 1:10m, with the minor islands); empty: LAND itself.
INSET_LAND = ("ne_10m_land.geojson",)

# Islands that file joins to the mainland (Diu, Goa and its neighbours, Elephanta), from OpenStreetMap: osm_islands.py.
ISLAND_FILE = "../osm/islands.geojson"
m.ISLAND_SEA = [[(73.7894, 15.487), (73.8183, 15.501), (73.8183, 15.4567), (73.8592, 15.4381), (73.8964, 15.4195), (73.8917, 15.414),
                 (73.8592, 15.4233), (73.7894, 15.4381), (73.7824, 15.466)]]   # off Goa, where that file has land beyond the island's shore

MAIN_FINE = True   # the main map from the same fine files

# the frame
m.LON0, m.LON1, m.LAT0, m.LAT1 = 67.7, 84.1, 3.49, 25.4
m.S = 33.4
m.W = (m.LON1 - m.LON0) * m.S; m.H = (m.LAT1 - m.LAT0) * m.S
m.MAIN = m.View(m.LON0, m.LAT1, m.S, m.M, m.M, m.W, m.H)
m.GRAT_LONS = range(70, 84, 5)
GRAT_LATS = (5, 10, 15, 20, 25)

# no voyages
m.ROUTES = []; m.VOYAGES = []; m.ROUNDELS = []; m.CALLS = {}; m.LAND_LEGS = {}; m.INLAND = None; m.CLOSE = {}; m.END_BAR = set()
m.INSET_LANES = {}; m.INSET_ROUNDELS = {}; m.INSET_ROUTE_W = {}; m.CHEV_INSETS = set()

TWIN = "\u200b"   # marks the Mangalōr of Gujarat apart from Malabar's in the label tables; taken out of what is drawn
m.LABEL_FORMS = {"Cōrī prōmunturium": "Cōrī\nprōmunturium", "Tremelānum dēlūbrum": "Tremelānum\ndēlūbrum", "Dīvāre īnsula": "Dīvāre",
                 "Ciorānum īnsula": "Ciorānum", "Betele īnsula": "Betele", "Manār īnsula": "Manār", "Vaccārum īnsula": "Vaccārum\nīnsula",
                 "Elephantis fānum": "Elephantis\nfānum"}
m.INDEX_SHORT = {"prōmunturium": "prōm.", "flūmen": "fl.", "amnis": "fl.", "īnsulæ": "īnss.", "īnsula": "īns."}

# the close-ups: num, extent, units per degree, top left corner of the box; page 1 beside the map, page 2 beside the index
RX0 = m.M + m.W + 14 + 22          # left edge of the column beside the map
CW = 233.0                         # inner width of a close-up on page 1
TOP1 = 113.0; BOT1 = m.M + m.H + 14 - 5
X2 = 806.0; W2 = 287.0             # the strip on page 2


def box(num, lon0, lat1, s, x, y, w, h, places, side=0):
    return dict(num=num, lon0=lon0, lon1=lon0 + w / s, lat0=lat1 - h / s, lat1=lat1, s=s, pos=(x, y), at=(0, 0), numside=side, places=places)


H1 = 262.0; GAP = 20
m.INSETS = [
    box("I", 75.30, 12.12, 214.0, RX0, TOP1, CW, BOT1 - TOP1,
        ["Cananor", "Termapatanum", "Tiracolum", "Coulētum", "Cālecūtum", "Ciālis", "Tanor", "Panāne", "Catua", "Repelīnum", "Cocīnum", "Porca"], 1),
    box("II", 73.715, 15.660, 640.0, RX0 + CW + GAP, TOP1, CW, H1,
        ["Pangīnum", "Gōa", "Bārdēsium", "Ponda", "Raciolum", "Benestarīnum", "Dīvāre", "Ciorānum", "Calapor", "Agacīnum", "Margānum"], 0),
    box("III", 78.04, 10.12, 96.0, RX0 + CW + GAP, TOP1 + H1 + GAP, CW, BOT1 - TOP1 - H1 - GAP,
        ["Punicale", "Calecare", "Remanacor", "Manār", "Vaccārum\nīnsula", "Jafanapatanum", "Columbum", "Cōtta", "Ceitāvaca"], 2),
    box("IV", 69.95, 21.50, 162.0, X2, 40.0, W2, 172.0, ["Dīum", "Gogala", "Patane", "Mangalōr" + TWIN, "Madrafāba", "Betele"], 2),
    box("V", 72.10, 21.87, 165.0, X2, 40.0 + 172 + GAP, W2, 142.0, ["Goga", "Barocum", "Rainelum", "Surratum"], 0),
    box("VI", 72.36, 19.55, 278.0, X2, 40.0 + 172 + 142 + 2 * GAP, W2, 324.0,
        ["Agazinum", "Bazaīnum", "Tānaha", "Canarīnī fānum", "Elephantis\nfānum", "Bandora", "Bombaīnum", "Nagotane", "Ciaulum"], 0),
]
PAGE1 = {"I", "II", "III"}
ON_MAIN = {"Gōa", "Dīum", "Barocum", "Surratum", "Ciaulum", "Cananor", "Cālecūtum", "Cocīnum", "Columbum"}   # in a close-up, but named on the main map too
SHARED = {"Gogala"}   # too near Dīum for a dot on the main map
MOVED = {"Gogala": 0.05}   # degrees north, in close-up IV: it lies a kilometre from Dīum, across the channel, and the two dots would be one
INSET_ONLY = {"Pangīnum", "Bārdēsium", "Ponda", "Raciolum", "Benestarīnum", "Dīvāre", "Ciorānum", "Calapor", "Agacīnum", "Margānum"}   # too near Gōa for a mark on the main map
m.INSET_NUMS = "I–VI"
m.INSET_REGIONS = {"I": [("Ciālēs amnis", 11.141, 76.06, 12.5, 0.2)],
                   "II": [("Ticuarīna", 15.4637, 73.7495, 10.5, 0), ("īnsula", 15.446, 73.7495, 10.5, 0), ("Salsetāna portōria", 15.345, 74.005, 12.5, 0.2)],
                   "III": [("Piscāria ōra", 8.80, 78.65, 12.5, 0.2)],
                   "IV": [("CAMBAJA", 21.2, 71.0, 15, 6)],
                   "VI": [("Salsetānæ īnsulæ", 19.125, 72.58, 12.5, 0.2), ("Maīnus flūmen", 18.99, 72.62, 12.5, 0.2)]}
# a label's place from its dot: dx, dy, anchor, and whether a leader joins them
FIXED = {
    "main": {"Dīum": (-41, 5, "end", 1), "Barocum": (35, 1, "start", 1), "Surratum": (40, 8, "start", 1), "Ciaulum": (-26, 5, "end", 1), "Calacīnum": (-8, 5, "end"),
             "Gōa": (-15, 15, "end", 1), "Bilgānum": (8, 5, "start"), "Anchedīva": (-8, 9, "end"), "Cananor": (-8, 5, "end"), "Cālecūtum": (-24, 5, "end", 1),
             "Cocīnum": (-39, 5, "end", 1), "Colānum": (-7, 10, "end"), "Columbum": (-7, 5, "end"), "Trichinamalum": (0, -10, "start"),
             "Cōrī\nprōmunturium": (-6, 13, "end")},
    "I": {"Cālecūtum": (-7, 5, "end"), "Ciālis": (-7, 5, "end"), "Repelīnum": (-44, 5, "end", 1), "Cocīnum": (-11, 6, "end")},
    "II": {"Calapor": (-2, 16, "middle"), "Gōa": (1, 14, "start"), "Dīvāre": (62, -14, "start", 1), "Ciorānum": (62, -20, "start", 1), "Benestarīnum": (-3, 17, "start"), "Agacīnum": (42, -2, "start", 1), "Pangīnum": (-14, -36, "middle", 1), "Ponda": (0, 18, "middle"), "Margānum": (7, 5, "start"), "Raciolum": (-7, 5, "end")},
    "III": {"Jafanapatanum": (-8, -26, "middle", 1), "Vaccārum\nīnsula": (-7, -4, "end"), "Calecare": (-7, 3, "end"), "Remanacor": (-7, 1, "end"), "Manār": (-18, 5, "end"),
            "Cōtta": (4, 16, "start"), "Ceitāvaca": (-7, -8, "middle")},
    "IV": {"Gogala": (-6, -4, "end"), "Dīum": (0, 19, "middle"), "Patane": (4, -8, "start"), "Madrafāba": (-26, -8, "middle"), "Betele": (5, 21, "middle")},
    "V": {"Barocum": (4, 16, "start"), "Rainelum": (-14, -9, "start"), "Surratum": (7, 8, "start")},
    "VI": {"Bazaīnum": (-12, 5, "end"), "Canarīnī fānum": (30, -34, "start", 1), "Tānaha": (8, 8, "start"), "Bandora": (-13, 5, "end"), "Bombaīnum": (42, 5, "start", 1), "Elephantis\nfānum": (27, 5, "start", 1)},
}
m.PINS = {"Ceitāvaca", "Canarīnī fānum", "Calapor"}
m.A4_POS_INSET = {n: {k: v[:3] for k, v in d.items()} for n, d in FIXED.items()}
m.A4_POS = {k: v[:3] for k, v in FIXED["main"].items() if len(v) == 3}
m.A4_LEADER = {k: v[:3] for k, v in FIXED["main"].items() if len(v) == 4}
INSET_LEADER = {k for n, d in FIXED.items() if n != "main" for k, v in d.items() if len(v) == 4}   # no name has a leader in one close-up and none in another
m.NO_DOT = set(); m.BIG_POS = {}
m.AREA_NAMES = {"Ceilānum"}; m.AREAS = [("CEILĀNUM", 7.3, 81.08, 11, 1, -94, False, None)]
m.REGIONS = [("INDIA", 20.1, 79.0, 24, 14), ("CAMBAJA", 23.75, 71.5, 14, 4), ("MANDOA", 22.75, 77.0, 13, 4), ("DECANIA", 18.4, 76.7, 15, 5),
             ("NARSINGA", 15.0, 77.4, 15, 5), ("CONCANUM", 16.4, 74.9, 10.5, 1), ("CŌROMANDEL", 12.6, 78.65, 10, 1), ("SANGA", 24.95, 72.3, 13, 4),
             ("Travancor", 9.3, 77.22, 12.5, 0.2)]
m.TROPIC_AT = {"Tropicus Cancrī": 81.2}
m.A4_REGION_MOVE = {}; m.REGION_ROT_A4 = {}; m.REGION_SIZE = {}
m.GULFS = {}; m.LAND_FIT = {}; m.SEA_LABELS = (); m.SEA_FIT = {}
SEAS = [("ŌCEANUS", 12.4, 70.5, 17, 6), ("INDICUS", 11.5, 70.5, 17, 6), ("SINUS", 11.6, 82.0, 12, 2.5), ("GANGĒTICUS", 11.0, 82.0, 12, 2.5)]
m.CART_TOP = True; m.CART = dict(h=-400.0, base=(0.0, 0.0, 0.0))   # no title on the map itself: title() sets it beside
TITLE = ("India Occidentālis", "ā Cambajā ad Ceilānum", "loca librōrum IV, VII–XVI")
m.INDEX_Y, m.INDEX_COLS = 24.0, (0, 262, 524)
ROWS = 21.6


def neatline(st):
    """map_base's frame, with a scale of single degrees and a number every five."""
    ink, paper, font = st["ink"], st["paper"], st["font"]; M, W, H, S = m.M, m.W, m.H, m.S; x1, y1 = M + W, M + H
    o = [f'<rect x="{M - 14}" y="{M - 14}" width="{W + 28}" height="{H + 28:.1f}" fill="none" stroke="{ink}" stroke-width="1.6"/>',
         f'<rect x="{M}" y="{M}" width="{W}" height="{H:.1f}" fill="none" stroke="{ink}" stroke-width="0.8"/>']
    for lon in range(math.floor(m.LON0), math.ceil(m.LON1)):
        a, b = max(M, m.MAIN.xy(0, lon)[0]), min(x1, m.MAIN.xy(0, lon + 1)[0])
        for yy in (M - 7, y1):
            o.append(f'<rect x="{a:.1f}" y="{yy:.1f}" width="{b - a:.1f}" height="7" fill="{ink if lon % 2 else paper}" stroke="{ink}" stroke-width="0.4"/>')
    for lat in range(math.floor(m.LAT0), math.ceil(m.LAT1)):
        a, b = max(M, m.MAIN.xy(lat + 1, 0)[1]), min(y1, m.MAIN.xy(lat, 0)[1])
        for xx in (M - 7, x1):
            o.append(f'<rect x="{xx:.1f}" y="{a:.1f}" width="7" height="{b - a:.1f}" fill="{ink if lat % 2 else paper}" stroke="{ink}" stroke-width="0.4"/>')
    for lon in m.GRAT_LONS:
        o.append(f'<text x="{m.MAIN.xy(0, lon)[0]:.1f}" y="{M - 19}" text-anchor="middle" font-size="12" fill="{ink}" font-family="{font}">{lon}</text>')
    for lat in GRAT_LATS:
        o.append(f'<text x="{M - 18}" y="{m.MAIN.xy(lat, 0)[1] + 4:.1f}" text-anchor="end" font-size="12" fill="{ink}" font-family="{font}">{lat}</text>')
    return "\n".join(o)


def place_labels(space, items, lines, fixed, base=m.place_labels):
    return base(space, items, lines, {k: (*v[:3], v[3] or k in INSET_LEADER) for k, v in fixed.items()})


def order(p):
    book, sec = p["first"].removeprefix("L").split(".")
    return int(book), int(sec), p["label"]


def index(st, iy):
    """map_base's index of places over several books, in three columns, without the key of voyages."""
    ink, font, soft = st["key_ink"], st["font"], st["key_soft"]; X = 12.0; lx = X + 205
    o = [f'<g font-family="{font}" fill="{ink}">', f'<text x="{X}" y="{iy}" font-size="17" letter-spacing="3">INDEX LOCŌRUM</text>']
    for x, fill, t in ((lx, ink, "locus certus"), (lx + 105, st["paper"], "locus incertus")):
        o.append(f'<circle cx="{x}" cy="{iy - 5}" r="2.9" fill="{fill}" stroke="{ink}"/><text x="{x + 10}" y="{iy}" font-size="14.5">{t}</text>')
    o.append(f'<rect x="{lx + 222}" y="{iy - 12}" width="16" height="12" fill="none" stroke="{ink}" stroke-width="0.8"/>'
             f'<text x="{lx + 244}" y="{iy}" font-size="14.5">{m.INSET_NUMS} partēs amplius dēpictæ</text>')
    pls = sorted(ALL, key=order); per = math.ceil(len(pls) / 3)
    for i, p in enumerate(pls):
        c, r = divmod(i, per); x = X + m.INDEX_COLS[c]; y = iy + 34 + r * ROWS
        o.append(f'<text x="{x + 36:.1f}" y="{y:.1f}" font-size="13.5" text-anchor="end" fill="{soft}">{p["first"].removeprefix("L")}</text>'
                 f'<text x="{x + 45:.1f}" y="{y:.1f}" font-size="14.5"><tspan font-style="italic">{m.escape(m.shorten(p["name"]))}</tspan>'
                 f'<tspan fill="{soft}"> · {m.escape(p["modern"])}{"?" if p["inferred"] == "1" else ""}</tspan></text>')
    return "\n".join(o + ["</g>"])


def title(st):
    ink, font = st["ink"], st["font"]; x0, x1 = RX0 - 5, RX0 + 2 * CW + 25; mx = (x0 + x1) / 2
    o = [f'<g font-family="{font}" fill="{ink}" text-anchor="middle">',
         f'<rect x="{x0:.1f}" y="{m.M - 14}" width="{x1 - x0:.1f}" height="{TOP1 - 5 - 10 - m.M + 14:.1f}" fill="none" stroke="{ink}" stroke-width="1.3"/>',
         f'<text x="{mx:.1f}" y="57" font-size="25" letter-spacing="0.8">{TITLE[0]}</text>',
         f'<text x="{mx:.1f}" y="82" font-size="15.5" font-style="italic">{TITLE[1]}: {TITLE[2]}</text>', '</g>']
    return "\n".join(o)


def seas(st):
    out = []
    for lab, lat, lon, size, sp in SEAS:
        x, y = m.MAIN.xy(lat, lon)
        out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="middle" font-size="{size}" letter-spacing="{sp}" fill="{st["region_col"]}" font-family="{st["font"]}" '
                   f'font-style="italic" opacity="0.85" transform="{m.shear([(x - 1, y), (x, y), (x + 1, y)])}">{lab}</text>')
    return "\n".join(out)


def crop(rings, lon0, lon1, lat0, lat1, margin):
    """The rings cut to the box and a margin round it (the cut edges fall outside what is seen): all Asia is one ring of the fine file."""
    out = []
    for ring in rings:
        P = [tuple(q[:2]) for q in ring]
        for k, lim, sign in ((0, lon0 - margin, 1), (0, lon1 + margin, -1), (1, lat0 - margin, 1), (1, lat1 + margin, -1)):
            Q = []
            for a, b in zip(P, P[1:] + P[:1]):
                ia, ib = (a[k] - lim) * sign >= 0, (b[k] - lim) * sign >= 0
                if ia:
                    Q.append(a)
                if ia != ib:
                    t = (lim - a[k]) / (b[k] - a[k]); Q.append((a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])))
            P = Q
        if len(P) > 2:
            out.append(P + P[:1])
    return out


def draw_insets(nums, rings, dots, defs, report):
    out = []
    for ins in m.INSETS:
        if ins["num"] in nums:
            x, y = ins["pos"]; ins["box"] = (x, y, x + (ins["lon1"] - ins["lon0"]) * ins["s"], y + (ins["lat1"] - ins["lat0"]) * ins["s"])
            near = crop(rings, ins["lon0"], ins["lon1"], ins["lat0"], ins["lat1"], 40 / ins["s"])
            here = [dict(p, lat=str(float(p["lat"]) + MOVED.get(p["label"], 0))) for p in dots]
            out.append(m.draw_inset(ins, near, here, m.A4, False, False, defs, report))
    return "\n".join(out)


def svg_page(w, h, defs, body, x0=0.0, y0=0.0):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0} {y0} {w:.1f} {h:.1f}" width="{w * m.PT:.1f}pt" height="{h * m.PT:.1f}pt">\n'
            f'<defs>{chr(10).join(defs)}</defs>\n<rect x="{x0}" y="{y0}" width="100%" height="100%" fill="{m.A4["paper"]}"/>\n{body}\n</svg>')


m.neatline_a4, m.place_labels = neatline, place_labels


if __name__ == "__main__":
    land = pathlib.Path(sys.argv[1]); rings = m.raw_rings(land); out = sys.argv[3]; m.FONT_DIR = sys.argv[4]
    fine = [r for n in INSET_LAND for r in m.raw_rings(land.with_name(n))] or rings
    m.ISLANDS = m.raw_rings(land.parent / ISLAND_FILE)
    rings = crop(fine if MAIN_FINE else rings, m.LON0, m.LON1, m.LAT0, m.LAT1, 1.5)
    ALL = [dict(p, name=p["label"], label=m.LABEL_FORMS.get(p["label"], p["label"]) + (TWIN if p["id"] == "mangalorguzarat" else "")) for p in m.places(sys.argv[2])]
    dots = [p for p in ALL if p["kind"] != "region"]
    with open(f"{out}/A-map.tsv", "w", encoding="utf-8", newline="\n") as f:      # the key as text, for the EPUB
        f.write("kind\tkey\tname\tnote\n")
        for p in sorted(ALL, key=order):
            f.write(f"place\t{p['first']}\t{p['name']}\t{p['modern']}{'?' if p['inferred'] == '1' else ''}\n")
    r = {}; full = [ins["places"] for ins in m.INSETS]
    for ins in m.INSETS:
        ins["places"] = [n for n in ins["places"] if n not in ON_MAIN]
    svg = m.build_a4(rings, [p for p in dots if p["label"] not in INSET_ONLY | SHARED], report=r, route_names="roundels")
    top = '<g clip-path="url(#frame)">'   # map_base rules every ten degrees of latitude: add the fives
    five = "".join(f'<path d="{m.poly([(lat, m.LON0), (lat, m.LON1)])}" stroke="{m.A4["grat"]}" stroke-width="0.5" fill="none"/>' for lat in GRAT_LATS if lat % 10)
    svg = svg.replace(top, top + five, 1)
    body = svg[svg.index("</defs>") + 7:svg.rindex('<g font-family=')]   # without its own empty title
    body = body[body.index("/>") + 2:]   # and its own paper
    defs = [svg[svg.index("<defs>") + 6:svg.index("</defs>")]]
    for ins, names in zip(m.INSETS, full):
        ins["places"] = names
    beside = draw_insets(PAGE1, fine, dots, defs, r)
    W1 = RX0 + 2 * CW + 25 - 8 + 6; H_1 = m.M + m.H + 18 - 8
    open(f"{out}/A-map-print.svg", "w", encoding="utf-8").write(m.book_type(svg_page(W1, H_1, defs, body + seas(m.A4) + title(m.A4) + beside, 8, 8)).replace(TWIN, ""))
    print("page 1, units:", round(W1), round(H_1))
    defs = []
    strip = draw_insets({"IV", "V", "VI"}, fine, dots, defs, r)
    head = f'<text x="{X2 - 5}" y="24" font-size="17" letter-spacing="1.6" font-family="{m.A4["font"]}" fill="{m.A4["key_ink"]}">PARTĒS AMPLIUS DĒPICTÆ</text>'
    head += (f'<text x="{X2 + W2 + 5}" y="733" text-anchor="end" font-size="8.5" font-family="{m.A4["font"]}" fill="{m.A4["key_soft"]}">'
             'Gōa, Dīum, Elephantis īnsula: © OpenStreetMap contributors</text>')
    open(f"{out}/A-map-print-key.svg", "w", encoding="utf-8").write(m.book_type(svg_page(m.PAGE_W, m.PAGE_H, defs, index(m.A4, m.INDEX_Y) + head + strip)).replace(TWIN, ""))
    with open(f"{out}/A-report.txt", "w", encoding="utf-8") as f:
        for k, v in r.items():
            f.write(f"== {k} ==\n" + "\n".join(map(str, v)) + "\n")
