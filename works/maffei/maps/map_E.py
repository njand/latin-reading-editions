"""Regional map E (draft): China and Japan, from Canton to Miyako, for books 6, 8, 12, 14 and 15.

python -I map_E.py LAND.geojson places-E.tsv OUTDIR FONTS

Made as map_B.py is: map_base.py's drawing without voyages, and map_base.py left as it is. One inset, Kyushu, stands on the
facing page with the index beside it. For the provinces whose rows have no position (Bungum, Saxuma, Figēnse rēgnum, Tosa),
places-E.tsv gives only where the name stands in the province, not a point read in a source; they have no dot."""

import importlib.util
import math
import pathlib
import sys
from xml.sax.saxutils import escape

spec = importlib.util.spec_from_file_location("map_base", pathlib.Path(__file__).resolve().parent / "map_base.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

# the frame: 32 by 23.67 degrees, on a page as wide as the other maps'
m.LON0, m.LON1, m.LAT0, m.LAT1 = 110.0, 142.0, 18.0, 41.67
m.S = 31.0
m.W, m.H = (m.LON1 - m.LON0) * m.S, (m.LAT1 - m.LAT0) * m.S
m.MAIN = m.View(m.LON0, m.LAT1, m.S, m.M, m.M, m.W, m.H)
m.GRAT_LONS = range(110, 145, 5)
GRAT_LATS = range(20, 42, 5)
m.TROPIC_AT = {"Tropicus Cancrī": 129.0}   # in the open sea

# no voyages
m.ROUTES = []; m.VOYAGES = []; m.ROUNDELS = []; m.CALLS = {}; m.CLOSE = {}; m.END_BAR = set(); m.INLAND = None; m.LAND_LEGS = {}
m.CHEV_INSETS = set(); m.INSET_ROUNDELS = {}; m.INSET_LANES = {}; m.INSET_ROUTE_W = {}; m.ENCLOSED = []

m.LABEL_FORMS = {}
INSET_I = dict(num="I", lon0=128.45, lon1=132.35, lat0=30.9, lat1=34.6, s=180.0, at=(0, 0), numside=0,
               places=["Vosuquis", "Funajum", "Gotum", "Cangoxima", "Firandum", "Amangutium"])
m.INSET_NUMS = "I"
INDEX_X, INDEX_STEP = 744.0, 27.0; m.INDEX_SHORT = {}

m.NO_DOT = {"Ximum", "Xicocum"}   # large islands: named where they lie, no dot
AS_REGION = {"Sīnæ", "Japonia", "Cantōnia", "Bungum", "Saxuma", "Figēnse rēgnum", "Tosa"}   # set as region names, still in the index
# label positions from the mark: (dx, dy, anchor); those of A4_LEADER and INSET_LEADERS have a leader line
m.A4_POS = {"Canton": (-8.0, 6.0, "end"), "Sanctiānum": (9.0, 15.0, "start"), "Cinceus portus": (-8.0, -5.0, "end"), "Meacum": (6.0, -4.0, "start")}
m.A4_LEADER = {"Xicocum": (52.0, 28.0, "start"), "Amacānum": (31.0, 9.0, "start"), "Liampum": (30.0, 8.0, "start"), "Figenojama": (-10.0, 40.0, "middle"), "Ximum": (58.0, 38.0, "start")}
m.A4_POS_INSET = {"I": {"Vosuquis": (-4.0, 16.0, "end"), "Funajum": (-10.0, 8.0, "end"), "Gotum": (18.0, 14.0, "start"),
                        "Cangoxima": (-60.0, 4.0, "end"), "Firandum": (-9.0, -5.0, "end"), "Amangutium": (0.0, -11.0, "middle")}}
INSET_LEADERS = {"Cangoxima"}
m.INSET_REGIONS = {"I": [("XIMUM", 32.45, 130.98, 20, 8), ("BUNGUM", 32.83, 131.35, 13, 3), ("SAXUMA", 31.88, 130.52, 13, 3),
                         ("FIGĒNSE", 33.38, 130.14, 12, 1.5), ("RĒGNUM", 33.29, 130.14, 12, 1.5)]}
m.REGIONS = [("SĪNÆ", 30.0, 114.6, 26, 22), ("CANTŌNIA", 23.75, 113.6, 12, 3), ("JAPONIA", 36.4, 138.5, 14, 3), ("TOSA", 32.93, 133.68, 9, 0.5)]
m.A4_REGION_MOVE = {}; m.REGION_ROT_A4 = {}; m.REGION_SIZE = {}; m.SEA_LABELS = (); m.SEA_FIT = {}
m.GULFS = {}
m.CART_TOP = False
m.CART_TEXT = ("Sīnæ et Japonia", "ā Cantōne ad Meacum", "ad librōs VI, VIII, XII, XIV, XV")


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
    for lat in range(int(m.LAT0), int(m.LAT1), 2):
        top = max(m.xy(lat + 2, 0)[1], y0); bottom = m.xy(lat, 0)[1]; fill = ink if (lat // 2) % 2 else paper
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


def index_of_places(st, pls, x0, iy):
    """The index in one column, beside the inset."""
    ink, font, soft = st["key_ink"], st["font"], st["key_soft"]
    o = [f'<g font-family="{font}" fill="{ink}">', f'<text x="{x0}" y="{iy}" font-size="17" letter-spacing="3">INDEX LOCŌRUM</text>']
    for dx, fill, text in ((4, ink, "locus certus"), (130, st["paper"], "locus incertus")):
        o.append(f'<circle cx="{x0 + dx}" cy="{iy + 23}" r="2.9" fill="{fill}" stroke="{ink}"/><text x="{x0 + dx + 10}" y="{iy + 28}" font-size="14.5">{text}</text>')
    for i, p in enumerate(sorted(pls, key=order)):
        y = iy + 60 + i * INDEX_STEP; q = "?" if p["inferred"] == "1" else ""
        o.append(f'<text x="{x0 + 40:.1f}" y="{y:.1f}" font-size="13.5" text-anchor="end" fill="{soft}">{p["first"].removeprefix("L")}</text>'
                 f'<text x="{x0 + 50:.1f}" y="{y:.1f}" font-size="14.5"><tspan font-style="italic">{escape(p["label"].replace(chr(10), " "))}</tspan>'
                 f'<tspan fill="{soft}"> · {escape(MODERN.get(p["modern"], p["modern"]))}{q}</tspan></text>')
    return "\n".join(o + ["</g>"])


# the place today, shortened for the index
MODERN = {"Kyoto; and Honshu, which Maffei names from it": "Kyoto; also Honshu", "Zhangzhou (Portuguese Chincheo)?": "Zhangzhou"}


def facing(rings, pls, dots, report):
    """The facing page: the inset, and the index beside it."""
    st = m.A4; paper, font = st["paper"], st["font"]; o_defs, o = [], []
    TW, TH = m.PAGE_W, m.PAGE_H; x, top = 17.0, 48.0; ins = INSET_I
    ins["box"] = (x, top, x + (ins["lon1"] - ins["lon0"]) * ins["s"], top + (ins["lat1"] - ins["lat0"]) * ins["s"])
    o.append(m.draw_inset(ins, rings, dots, st, False, False, o_defs, report))
    head = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {TW:.1f} {TH:.1f}" width="{TW * m.PT:.1f}pt" height="{TH * m.PT:.1f}pt">',
            "<defs>" + "\n".join(o_defs) + "</defs>", f'<rect width="100%" height="100%" fill="{paper}"/>',
            f'<text x="12" y="26" font-size="17" letter-spacing="3" font-family="{font}" fill="{st["key_ink"]}">PARS AMPLIUS DĒPICTA</text>']
    return "\n".join(head + o + [index_of_places(st, pls, INDEX_X, 26.0), "</svg>"])


def place_labels(space, items, lines, fixed, base=m.place_labels):
    """map_base's placing, with leaders in the insets too (its fixed inset positions have none)."""
    return {k: (x, y, a, lead or k in INSET_LEADERS) for k, (x, y, a, lead) in base(space, items, lines, fixed).items()}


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
    m.INSETS = [INSET_I]
    open(f"{out}/E-map-print.svg", "w", encoding="utf-8").write(m.book_type(m.build_a4(rings, dots, report=r, route_names="roundels")))
    open(f"{out}/E-map-print-key.svg", "w", encoding="utf-8").write(m.book_type(facing(rings, pls, dots, r)))
    with open(f"{out}/E-report.txt", "w", encoding="utf-8") as f:
        for k, v in r.items():
            f.write(f"== {k} ==\n" + "\n".join(map(str, v)) + "\n")
