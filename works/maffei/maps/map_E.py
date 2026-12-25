"""Regional map E (draft): China and Japan, from Canton to Miyako, for books 5, 6, 8, 12, 14, 15 and 16.

python -I map_E.py LAND.geojson places-E.tsv OUTDIR FONTS

Made as map_B.py is: map_base.py's drawing without voyages, and map_base.py left as it is. Two insets, Kyushu with Shikoku and the
mouth of the Pearl River, stand on the facing page with the index below them. In the index a place has the first section of books 5-16
that names it (books 1-3 have their own maps).

The places' points and their sources are in places-E.tsv. The provinces (Bungum, Saxuma, Figēnse rēgnum, Tosa) have Wikidata's points
there, but no dot: their names stand by eye on the province's land near that point, clear of the towns. The site of Tamum is not settled:
its hollow dot is on Nei Lingding, one of the islands proposed. Tensa (12.85), the land round Miyako, has no row in the places and is
left out. The sea's name is Maffei's (6.1: "Ōceanō, quem Sēricum vel Ēōum prīscī dīxēre")."""

import importlib.util
import math
import pathlib
import sys
from xml.sax.saxutils import escape

spec = importlib.util.spec_from_file_location("map_base", pathlib.Path(__file__).resolve().parent / "map_base.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

# The land of the close-ups: the names of its files, which lie beside LAND.geojson (here Natural Earth 1:10m, land and minor islands).
# () takes LAND.geojson itself (1:50m), as the main map does. The names' places are set for the 1:10m coast.
FINE_LAND = ("ne_10m_land.geojson",)

# the frame: 28 by 18 degrees, on a page as wide as the other maps' and less high
m.LON0, m.LON1, m.LAT0, m.LAT1 = 112.0, 140.0, 19.4, 38.65
m.S = 992.0 / (m.LON1 - m.LON0)
m.W, m.H = (m.LON1 - m.LON0) * m.S, (m.LAT1 - m.LAT0) * m.S
m.MAIN = m.View(m.LON0, m.LAT1, m.S, m.M, m.M, m.W, m.H)
m.GRAT_LONS = range(115, 141, 5)
GRAT_LATS = range(20, 39, 5)
m.TROPIC_AT = {"Tropicus Cancrī": 124.6}   # in the open sea

# no voyages
m.ROUTES = []; m.VOYAGES = []; m.ROUNDELS = []; m.CALLS = {}; m.CLOSE = {}; m.END_BAR = set(); m.INLAND = None; m.LAND_LEGS = {}
m.CHEV_INSETS = set(); m.INSET_ROUNDELS = {}; m.INSET_LANES = {}; m.INSET_ROUTE_W = {}; m.ENCLOSED = []

m.LABEL_FORMS = {}
INSET_I = dict(num="I", lon0=128.5, lon1=134.9, lat0=30.95, lat1=34.6, s=103.0, at=(0, 0), numside=0,
               places=["Vosuquis", "Funajum", "Gotum", "Cangoxima", "Firandum", "Amangutium"])
INSET_II = dict(num="II", lon0=112.35, lon1=114.55, lat0=21.35, lat1=23.45, s=179.0, at=(0, 0), numside=3,
                places=["Canton", "Tamum", "Amacānum", "Sanctiānum"])
INSETS = [INSET_I, INSET_II]
ON_BOTH = set()   # names given on the main map as well as in a close-up
m.INSET_NUMS = "I–II"
INDEX_COLS, INDEX_STEP = (17.0, 372.0, 727.0), 26.0

m.NO_DOT = set()
m.AREA_NAMES = {"Ximum", "Xicocum"}   # large islands: named where they lie, no dot
m.AREAS = [("XIMUM", 33.0, 131.2, 9, 0.4, 0, False, None), ("XICOCUM", 33.74, 133.55, 8.5, 0.2, -24, False, None)]
AS_REGION = {"Sīnæ", "Japonia", "Cantōnia", "Bungum", "Saxuma", "Figēnse rēgnum", "Tosa"}   # set as region names, still in the index
# label positions from the mark: (dx, dy, anchor); those of A4_LEADER and INSET_LEADERS have a leader line
m.A4_POS = {"Cinceus portus": (-8.0, -5.0, "end"), "Meacum": (6.0, -5.0, "start"), "Liampum": (-7.0, 4.5, "end"), "Figenojama": (-4.0, -8.0, "middle")}
m.A4_LEADER = {}
m.A4_POS_INSET = {"I": {"Vosuquis": (8.0, 12.0, "start"), "Funajum": (-8.0, 6.0, "end"), "Gotum": (6.0, 13.0, "start"),
                        "Cangoxima": (-39.0, 12.0, "end"), "Firandum": (-6.0, -5.0, "end"), "Amangutium": (15.0, -9.0, "middle")},
                  "II": {"Canton": (-9.0, 5.0, "end"), "Tamum": (-8.0, 19.0, "middle"), "Amacānum": (7.0, 13.0, "start"), "Sanctiānum": (9.0, 12.0, "start")}}
INSET_LEADERS = {"Cangoxima"}; m.PINS = {"Cangoxima"}
m.INSET_REGIONS = {"I": [("XIMUM", 32.4, 131.13, 16, 5), ("XICOCUM", 33.83, 133.95, 13, 2.5), ("BUNGUM", 32.8, 131.1, 11.5, 2), ("SAXUMA", 31.9, 130.62, 11.5, 2),
                         ("FIGĒNSE", 33.38, 130.34, 10.5, 1), ("RĒGNUM", 33.25, 130.34, 10.5, 1), ("TOSA", 33.58, 133.3, 11.5, 2)],
                  "II": [("CANTŌNIA", 22.72, 112.85, 14, 3)]}
m.REGIONS = [("SĪNÆ", 29.4, 115.9, 28, 24), ("CANTŌNIA", 23.85, 115.6, 12, 3), ("JAPONIA", 36.55, 138.55, 13, 2.5), ("ŌCEANUS SĒRICUS SEU ĒŌUS", 26.3, 134.2, 16, 4.5)]
m.A4_REGION_MOVE = {}; m.REGION_ROT_A4 = {}; m.REGION_SIZE = {}; m.SEA_LABELS = (); m.SEA_FIT = {}
m.GULFS = {}
m.CART_TOP = False
m.CART_TEXT = ("Sīnæ et Japonia", "ā Cantōne ad Meacum", "loca librōrum V, VI, VIII, XII, XIV, XV, XVI")


def neatline(st):
    """map_base's neatline, for these latitudes: the last cell of the degree bar cut at the frame."""
    ink, paper, font = st["ink"], st["paper"], st["font"]; M, W, H, S = m.M, m.W, m.H, m.S
    x0, y0, x1, y1 = M, M, M + W, M + H
    out = [f'<rect x="{x0 - 14}" y="{y0 - 14}" width="{W + 28}" height="{H + 28}" fill="none" stroke="{ink}" stroke-width="1.6"/>',
           f'<rect x="{x0}" y="{y0}" width="{W}" height="{H}" fill="none" stroke="{ink}" stroke-width="0.8"/>']
    for lon in range(int(m.LON0), int(m.LON1), 2):
        x = m.xy(0, lon)[0]; fill = ink if (lon // 2) % 2 else paper
        for yy in (y0 - 7, y1):
            out.append(f'<rect x="{x:.1f}" y="{yy:.1f}" width="{min(2 * S, x1 - x):.2f}" height="7" fill="{fill}" stroke="{ink}" stroke-width="0.4"/>')
    for lat in range(2 * math.floor(m.LAT0 / 2), math.ceil(m.LAT1), 2):
        top = max(m.xy(lat + 2, 0)[1], y0); bottom = min(m.xy(lat, 0)[1], y1); fill = ink if (lat // 2) % 2 else paper
        for xx in (x0 - 7, x1):
            out.append(f'<rect x="{xx:.1f}" y="{top:.1f}" width="7" height="{bottom - top:.2f}" fill="{fill}" stroke="{ink}" stroke-width="0.4"/>')
    for lon in m.GRAT_LONS:
        out.append(f'<text x="{m.xy(0, lon)[0]:.1f}" y="{y0 - 19}" text-anchor="middle" font-size="12" fill="{ink}" font-family="{font}">{lon}</text>')
    for lat in GRAT_LATS:
        out.append(f'<text x="{x0 - 18}" y="{m.xy(lat, 0)[1] + 4:.1f}" text-anchor="end" font-size="12" fill="{ink}" font-family="{font}">{lat}</text>')
    return "\n".join(out)


def order(p):
    book, sec = p["first"].removeprefix("L").split(".")
    return int(book), int(sec), p["label"]


# the place today, shortened for the index
MODERN = {"Kyoto; and Honshu, which Maffei names from it": "Kyoto; also Honshu", "Zhangzhou (Portuguese Chincheo)?": "Zhangzhou",
          "Tamão, an island in the Pearl River’s mouth": "Tamão, in the Pearl River’s mouth"}


def index_of_places(st, pls, iy):
    """The index in three columns, below the insets."""
    ink, font, soft = st["key_ink"], st["font"], st["key_soft"]; x0 = INDEX_COLS[0]
    o = [f'<g font-family="{font}" fill="{ink}">', f'<text x="{x0}" y="{iy}" font-size="17" letter-spacing="3">INDEX LOCŌRUM</text>']
    for dx, fill, text in ((INDEX_COLS[1] + 4, ink, "locus certus"), (INDEX_COLS[1] + 130, st["paper"], "locus incertus")):
        o.append(f'<circle cx="{dx}" cy="{iy - 5}" r="2.9" fill="{fill}" stroke="{ink}"/><text x="{dx + 10}" y="{iy}" font-size="14.5">{text}</text>')
    rows = -(-len(pls) // len(INDEX_COLS))
    for i, p in enumerate(sorted(pls, key=order)):
        x = INDEX_COLS[i // rows]; y = iy + 34 + i % rows * INDEX_STEP; q = "?" if p["inferred"] == "1" else ""
        o.append(f'<text x="{x + 36:.1f}" y="{y:.1f}" font-size="13.5" text-anchor="end" fill="{soft}">{p["first"].removeprefix("L")}</text>'
                 f'<text x="{x + 46:.1f}" y="{y:.1f}" font-size="14.5"><tspan font-style="italic">{escape(p["label"].replace(chr(10), " "))}</tspan>'
                 f'<tspan fill="{soft}"> · {escape(MODERN.get(p["modern"], p["modern"]))}{q}</tspan></text>')
    return "\n".join(o + ["</g>"])


def cut(rings, ins, pad=1.0):
    """The rings cut to the inset's window and `pad` degrees round it: the fine land's rings run round whole continents, too much for the
    browser that prints the page. The cut edges lie outside the frame."""
    sides = ((0, ins["lon0"] - pad, 1), (0, ins["lon1"] + pad, -1), (1, ins["lat0"] - pad, 1), (1, ins["lat1"] + pad, -1)); out = []
    for ring in rings:
        P = [tuple(q[:2]) for q in ring]
        if P[0] == P[-1]:
            P.pop()
        for k, at, sign in sides:
            Q = []
            for a, b in zip(P[-1:] + P[:-1], P):
                ia, ib = (a[k] - at) * sign >= 0, (b[k] - at) * sign >= 0
                if ia != ib:
                    f = (at - a[k]) / (b[k] - a[k]); Q.append((a[0] + f * (b[0] - a[0]), a[1] + f * (b[1] - a[1])))
                if ib:
                    Q.append(b)
            P = Q
            if not P:
                break
        if len(P) > 2:
            out.append(P + P[:1])
    return out


def facing(rings, pls, dots, report):
    """The facing page: the two insets, and the index below them."""
    st = m.A4; paper, font = st["paper"], st["font"]; o_defs, o = [], []
    TW, TH = m.PAGE_W, m.PAGE_H; x, top = 17.0, 48.0
    for ins in INSETS:
        ins["box"] = (x, top, x + (ins["lon1"] - ins["lon0"]) * ins["s"], top + (ins["lat1"] - ins["lat0"]) * ins["s"])
        x = ins["box"][2] + 22
        o.append(m.draw_inset(ins, cut(rings, ins), dots, st, False, False, o_defs, report))
    print("insets end at", round(x - 22, 1), "of", TW, "; index from", round(ins["box"][3] + 38, 1))
    head = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {TW:.1f} {TH:.1f}" width="{TW * m.PT:.1f}pt" height="{TH * m.PT:.1f}pt">',
            "<defs>" + "\n".join(o_defs) + "</defs>", f'<rect width="100%" height="100%" fill="{paper}"/>',
            f'<text x="12" y="26" font-size="17" letter-spacing="3" font-family="{font}" fill="{st["key_ink"]}">PARTĒS AMPLIUS DĒPICTÆ</text>']
    return "\n".join(head + o + [index_of_places(st, pls, ins["box"][3] + 38), "</svg>"])


def place_labels(space, items, lines, fixed, base=m.place_labels):
    """map_base's placing, with leaders in the insets too (its fixed inset positions have none)."""
    return base(space, items, lines, {k: (*v[:3], v[3] or k in INSET_LEADERS) for k, v in fixed.items()})


m.neatline_a4 = neatline; m.place_labels = place_labels

if __name__ == "__main__":
    rings = m.raw_rings(sys.argv[1]); out = sys.argv[3]; m.FONT_DIR = sys.argv[4]
    pls = [dict(p, label=m.LABEL_FORMS.get(p["label"], p["label"])) for p in m.places(sys.argv[2])]
    dots = [p for p in pls if p["label"] not in AS_REGION]
    with open(f"{out}/E-map.tsv", "w", encoding="utf-8", newline="\n") as f:      # the key as text, for the EPUB
        f.write("kind\tkey\tname\tnote\n")
        for p in sorted(pls, key=order):
            f.write(f"place\t{p['first']}\t{p['label'].replace(chr(10), ' ')}\t{p['modern']}{'?' if p['inferred'] == '1' else ''}\n")
    r = {}
    fine = [g for name in FINE_LAND for g in m.raw_rings(pathlib.Path(sys.argv[1]).with_name(name))] or rings
    m.INSETS = [dict(ins, places=[n for n in ins["places"] if n not in ON_BOTH]) for ins in INSETS]
    open(f"{out}/E-map-print.svg", "w", encoding="utf-8").write(m.book_type(m.build_a4(rings, dots, report=r, route_names="roundels")))
    open(f"{out}/E-map-print-key.svg", "w", encoding="utf-8").write(m.book_type(facing(fine, pls, dots, r)))
    with open(f"{out}/E-report.txt", "w", encoding="utf-8") as f:
        for k, v in r.items():
            f.write(f"== {k} ==\n" + "\n".join(map(str, v)) + "\n")
