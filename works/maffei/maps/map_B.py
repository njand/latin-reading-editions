"""Regional map B (draft): Malacca and the Moluccas, from Sumatra to New Guinea, for books 5, 7-10, 12 and 15.

python -I map_B.py LAND.geojson places-B.tsv OUTDIR FONTS

map_base.py's drawing without voyages, since the map serves many books; what that needs (a neatline for these latitudes, a facing
page without a list of voyages, the index in the order of the books) is defined here, and map_base.py is left as it is."""

import importlib.util
import math
import pathlib
import sys
from xml.sax.saxutils import escape

spec = importlib.util.spec_from_file_location("map_base", pathlib.Path(__file__).resolve().parent / "map_base.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

# the frame: 50 by 37 degrees, on a page as wide as the other maps'
m.LON0, m.LON1, m.LAT0, m.LAT1 = 92.0, 142.0, -12.0, 25.0
m.S = 19.84
m.W, m.H = (m.LON1 - m.LON0) * m.S, (m.LAT1 - m.LAT0) * m.S
m.MAIN = m.View(m.LON0, m.LAT1, m.S, m.M, m.M, m.W, m.H)
m.GRAT_LONS = range(100, 145, 10)
GRAT_LATS = range(-10, 25, 10)
m.TROPIC_AT = {}

# no voyages
m.ROUTES = []; m.VOYAGES = []; m.ROUNDELS = []; m.CALLS = {}; m.CLOSE = {}; m.END_BAR = set(); m.INLAND = None; m.LAND_LEGS = {}
m.CHEV_INSETS = set(); m.INSET_ROUNDELS = {}; m.INSET_LANES = {}; m.INSET_ROUTE_W = {}; m.ENCLOSED = []

m.LABEL_FORMS = {"Sincapurānum fretum": "Sincapurānum\nfretum", "Gometiī Sequeriæ īnsula": "Gometiī Sequeriæ\nīnsula",
                 "Batochīna Muaris": "Batochīna\nMuaris", "Batochīna Maurica": "Batochīna\nMaurica", "Mauricæ īnsulæ": "Mauricæ\nīnsulæ"}
MOLUCCAS = ["Ternātes", "Tidōris", "Tolocum", "Maquiēnum"]   # labelled in inset III only
INSET_I = dict(num="I", lon0=100.0, lon1=105.8, lat0=-0.7, lat1=3.3, s=75.0, at=(0, 0), numside=0,
               places=["Malāca", "Muar", "Pāgus", "Sincapurānum\nfretum", "Bintānum", "Ugentāna", "Camparis", "Siacāna urbs", "Lingua"])
INSET_II = dict(num="II", lon0=125.6, lon1=131.6, lat0=-4.5, lat1=3.0, s=40.0, at=(0, 0), numside=1,
                places=["Baciānum", "Batochīna\nMaurica", "Mauricæ\nīnsulæ", "Amboīnum", "Batochīna\nMuaris", "Vaigeus", "Papuæ īnsulæ"])
INSET_III = dict(num="III", lon0=126.85, lon1=127.85, lat0=0.12, lat1=1.12, s=300.0, at=(0, 0), places=MOLUCCAS)
m.INSET_NUMS = "I–III"
m.INDEX_Y, m.INDEX_COLS = 398.0, (0, 290, 555, 795); m.INDEX_SHORT = {}

m.NO_DOT = {"Somatra", "Java", "Bornēum", "Mindanāum", "Celebes", "Molūcæ"}   # large islands, and the group: named where they lie, no dot
AS_REGION = {"Camboja", "Pegusia"}   # kingdoms: set as region names on the map, still in the index
# label positions from the mark: (dx, dy, anchor); those of A4_LEADER and INSET_LEADERS have a leader line
m.A4_POS = {"Somatra": (16.0, 52.0, "middle"), "Bornēum": (0.0, -16.0, "middle"), "Molūcæ": (-6.0, -126.0, "middle"), "Java": (8.0, 1.0, "middle"),
            "Mindanāum": (42.0, 14.0, "start"), "Celebes": (16.0, -75.0, "middle"), "Martabānum": (8.0, 4.0, "start"), "Acēnum": (7.0, -9.0, "start"),
            "Pedir": (-11.0, 18.0, "end"), "Agacīnum": (8.0, -12.0, "start"), "Sunda": (5.0, -8.0, "start"), "Bornēum urbs": (-10.0, -6.0, "end"),
            "Canton": (-7.0, 10.0, "end"), "Patanī": (8.0, 0.0, "start")}
m.A4_LEADER = {"Mathānus": (56.0, -5.0, "start"), "Camiguīnus rēx": (41.0, -7.0, "start"), "Butuanius rēx": (25.0, 9.0, "start"),
               "Subum": (-35.0, 16.0, "end"), "Macazar": (33.0, 20.0, "start")}
m.A4_POS_INSET = {
    "I": {"Malāca": (-10.0, 3.0, "end"), "Ugentāna": (-4.0, -11.0, "middle"), "Sincapurānum\nfretum": (38.0, -24.0, "start"), "Muar": (-5.0, 14.0, "end"), "Siacāna urbs": (-8.0, 5.0, "end"),
          "Camparis": (28.0, -7.0, "start"), "Lingua": (-8.0, 4.0, "end"), "Bintānum": (14.0, 5.0, "start")},
    "II": {"Mauricæ\nīnsulæ": (15.0, -2.0, "start"), "Batochīna\nMaurica": (46.0, -21.0, "start"), "Papuæ īnsulæ": (-5.0, -18.0, "middle"),
           "Vaigeus": (-27.0, 27.0, "end"), "Baciānum": (-8.0, 22.0, "middle"), "Batochīna\nMuaris": (-20.0, -36.0, "middle"), "Amboīnum": (-10.0, 21.0, "start")},
    "III": {"Tolocum": (8.0, -3.0, "start"), "Ternātes": (5.0, 9.0, "start"), "Tidōris": (-15.0, 5.0, "end"), "Maquiēnum": (-8.0, 4.5, "end")}}
INSET_LEADERS = {"Sincapurānum\nfretum", "Batochīna\nMaurica", "Vaigeus", "Camparis"}
m.INSET_REGIONS = {"I": [("CHERSONĒSUS", 2.95, 102.35, 12, 2), ("AUREA", 2.72, 102.35, 12, 2), ("SOMATRA", 0.0, 101.4, 14, 5)]}
m.REGIONS = [("PEGUSIA", 19.0, 96.4, 13, 3), ("SION", 18.0, 102.4, 15, 6), ("CAMBOJA", 12.6, 105.1, 12, 1.5), ("SĪNÆ", 24.0, 109.5, 16, 12),
             ("ŌCEANUS INDICUS", -10.0, 99.4, 16, 5)]
m.A4_REGION_MOVE = {}; m.REGION_ROT_A4 = {}; m.REGION_SIZE = {}; m.SEA_LABELS = (); m.SEA_FIT = {}
m.GULFS = {"SINUS GANGĒTICUS": [(94.6, 16.0), (95.3, 13.5), (95.8, 11.0), (96.2, 8.5), (96.6, 6.2)]}
m.CART_TOP = True
m.CART_TEXT = ("Malāca et Molūcæ", "ā Somatrā ad Papuās īnsulās", "ad librōs V, VII–X, XII, XV")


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


def index_of_places(st, pls, iy):
    ink, font, soft = st["key_ink"], st["font"], st["key_soft"]; x0 = 12.0
    o = [f'<g font-family="{font}" fill="{ink}">', f'<text x="{x0}" y="{iy}" font-size="17" letter-spacing="3">INDEX LOCŌRUM</text>']
    lx = x0 + 210
    for dx, fill, text in ((0, ink, "locus certus"), (130, st["paper"], "locus incertus")):
        o.append(f'<circle cx="{lx + dx}" cy="{iy - 5}" r="2.9" fill="{fill}" stroke="{ink}"/><text x="{lx + dx + 10}" y="{iy}" font-size="14.5">{text}</text>')
    o.append(f'<rect x="{lx + 270}" y="{iy - 12}" width="16" height="12" fill="none" stroke="{ink}" stroke-width="0.8"/>'
             f'<text x="{lx + 292}" y="{iy}" font-size="14.5">{m.INSET_NUMS} partēs amplius dēpictæ</text>')
    per = math.ceil(len(pls) / 4)
    for i, p in enumerate(sorted(pls, key=order)):
        c, r = divmod(i, per); x = x0 + m.INDEX_COLS[c]; y = iy + 30 + r * 25; q = "?" if p["inferred"] == "1" else ""
        o.append(f'<text x="{x + 40:.1f}" y="{y:.1f}" font-size="13.5" text-anchor="end" fill="{soft}">{p["first"].removeprefix("L")}</text>'
                 f'<text x="{x + 50:.1f}" y="{y:.1f}" font-size="14.5"><tspan font-style="italic">{escape(p["label"].replace(chr(10), " "))}</tspan>'
                 f'<tspan fill="{soft}"> · {escape(MODERN.get(p["modern"], p["modern"]))}{q}</tspan></text>')
    return "\n".join(o + ["</g>"])


# the place today, shortened for the index
MODERN = {"Pago, on the Muar river (Pagoh?)": "Pago (Pagoh)", "Toluko (Fort Tolukko), Ternate": "Toluko, on Ternate", "Sulawesi (the Makassar country)": "Makassar, Sulawesi",
          "Moro: Morotai and the coast of northern Halmahera": "Morotai, Halmahera", "Moluccas (Maluku Islands)": "Moluccas", "Brunei (the old capital)": "Brunei"}


def facing(rings, pls, report):
    """The facing page: the three insets, spread over its width, and the index below."""
    st = m.A4; ink, paper, font = st["ink"], st["paper"], st["font"]; o_defs, o = [], []
    TW, TH = m.PAGE_W, m.PAGE_H
    size = lambda ins: ((ins["lon1"] - ins["lon0"]) * ins["s"], (ins["lat1"] - ins["lat0"]) * ins["s"])
    gap = (TW - 34 - sum(size(i)[0] for i in m.INSETS)) / (len(m.INSETS) - 1); x, top = 17.0, 48.0
    for ins in m.INSETS:
        w, h = size(ins); ins["box"] = (x, top, x + w, top + h); x += w + gap
        o.append(m.draw_inset(ins, rings, pls, st, False, False, o_defs, report))
    # inset III's area, in inset II
    x0, y0, _, _ = INSET_II["box"]; v = m.View(INSET_II["lon0"], INSET_II["lat1"], INSET_II["s"], x0, y0, 0, 0)
    ax, ay = v.xy(INSET_III["lat1"], INSET_III["lon0"]); bx, by = v.xy(INSET_III["lat0"], INSET_III["lon1"])
    o.append(f'<rect x="{ax:.1f}" y="{ay:.1f}" width="{bx - ax:.1f}" height="{by - ay:.1f}" fill="none" stroke="{ink}" stroke-width="0.8"/>'
             f'<rect x="{ax - 24:.1f}" y="{ay:.1f}" width="24" height="18" fill="{paper}" stroke="{ink}" stroke-width="0.6"/>'
             f'<text x="{ax - 12:.1f}" y="{ay + 14:.1f}" text-anchor="middle" font-size="14" font-family="{font}" fill="{ink}">III</text>')
    head = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {TW:.1f} {TH:.1f}" width="{TW * m.PT:.1f}pt" height="{TH * m.PT:.1f}pt">',
            "<defs>" + "\n".join(o_defs) + "</defs>", f'<rect width="100%" height="100%" fill="{paper}"/>',
            f'<text x="12" y="26" font-size="17" letter-spacing="3" font-family="{font}" fill="{st["key_ink"]}">PARTĒS AMPLIUS DĒPICTÆ</text>']
    return "\n".join(head + o + [index_of_places(st, pls, m.INDEX_Y), "</svg>"])


def place_labels(space, items, lines, fixed, base=m.place_labels):
    """map_base's placing, with leaders in the insets too (its fixed inset positions have none)."""
    return {k: (x, y, a, lead or k in INSET_LEADERS) for k, (x, y, a, lead) in base(space, items, lines, fixed).items()}


m.neatline_a4 = neatline; m.place_labels = place_labels

if __name__ == "__main__":
    rings = m.raw_rings(sys.argv[1]); out = sys.argv[3]; m.FONT_DIR = sys.argv[4]
    pls = [dict(p, label=m.LABEL_FORMS.get(p["label"], p["label"])) for p in m.places(sys.argv[2])]
    dots = [p for p in pls if p["label"] not in AS_REGION]
    with open(f"{out}/B-map.tsv", "w", encoding="utf-8", newline="\n") as f:      # the key as text, for the EPUB
        f.write("kind\tkey\tname\tnote\n")
        for p in sorted(pls, key=order):
            f.write(f"place\t{p['first']}\t{p['label'].replace(chr(10), ' ')}\t{p['modern']}{'?' if p['inferred'] == '1' else ''}\n")
    r = {}
    # the main map frames insets I and II; what III shows is only marked there
    m.INSETS = [INSET_I, dict(INSET_II, places=INSET_II["places"] + MOLUCCAS)]
    open(f"{out}/B-map-print.svg", "w", encoding="utf-8").write(m.book_type(m.build_a4(rings, dots, report=r, route_names="roundels")))
    m.INSETS = [INSET_I, INSET_II, INSET_III]
    open(f"{out}/B-map-print-key.svg", "w", encoding="utf-8").write(m.book_type(facing(rings, pls, r)))
    with open(f"{out}/B-report.txt", "w", encoding="utf-8") as f:
        for k, v in r.items():
            f.write(f"== {k} ==\n" + "\n".join(map(str, v)) + "\n")
