"""Regional map B (draft): Malacca and the Moluccas, from Sumatra to New Guinea, for books 4, 5, 7-12, 15 and 16.

python -I map_B.py LAND.geojson places-B.tsv OUTDIR FONTS

map_base.py's drawing without voyages, since the map serves many books; what that needs (a neatline for these latitudes, a facing
page without a list of voyages, the index in the order of the books) is defined here, and map_base.py is left as it is.
In places-B.tsv, `first` is the first section of books 4-16 that names the place; a row without lat and lon is in the index only."""

import importlib.util
import math
import pathlib
import sys
from xml.sax.saxutils import escape

spec = importlib.util.spec_from_file_location("map_base", pathlib.Path(__file__).resolve().parent / "map_base.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

# The land of the close-ups, by file name beside LAND.geojson; () takes LAND.geojson itself, as the main map does (1:10m was tried there:
# the mouths of the Irrawaddy, the Mekong and Borneo's rivers close up into blots).
FINE_LAND = ("ne_10m_land.geojson",)

# the frame: 40.5 by 29.5 degrees, on a page as wide as the other maps'
m.LON0, m.LON1, m.LAT0, m.LAT1 = 93.5, 134.0, -9.9, 17.937
m.S = 24.5
m.W, m.H = (m.LON1 - m.LON0) * m.S, (m.LAT1 - m.LAT0) * m.S
m.MAIN = m.View(m.LON0, m.LAT1, m.S, m.M, m.M, m.W, m.H)
m.GRAT_LONS = range(100, 135, 10)
GRAT_LATS = (0, 10)
m.TROPIC_AT = {}

# no voyages
m.ROUTES = []; m.VOYAGES = []; m.ROUNDELS = []; m.CALLS = {}; m.CLOSE = {}; m.END_BAR = set(); m.INLAND = None; m.LAND_LEGS = {}
m.CHEV_INSETS = set(); m.INSET_ROUNDELS = {}; m.INSET_LANES = {}; m.INSET_ROUTE_W = {}; m.ENCLOSED = []

m.LABEL_FORMS = {"Sincapurānum fretum": "Sincapurānum\nfretum", "Batochīna Maurica": "Batochīna\nMaurica",
                 "Mauricæ īnsulæ": "Mauricæ\nīnsulæ", "Panēnsis urbs": "Panēnsis\nurbs", "Pacēnum rēgnum": "Pacēnum\nrēgnum"}
INSET_I = dict(num="I", lon0=101.5, lon1=105.4, lat0=-0.75, lat1=2.875, s=80.0, at=(0, 0), numside=0,
               places=["Malāca", "Muar", "Pāgus", "Sincapurānum\nfretum", "Bintānum", "Ugentāna", "Camparis", "Siacāna urbs", "Lingua"])
INSET_II = dict(num="II", lon0=125.0, lon1=132.0, lat0=-5.2, lat1=2.856, s=36.0, at=(0, 0), numside=0,
                places=["Baciānum", "Batochīna\nMaurica", "Mauricæ\nīnsulæ", "Batochīna Muaris", "Vaigeus", "Papuæ īnsulæ", "Vaigamānus",
                        "Banda", "Maquiēnum"])
INSET_III = dict(num="III", lon0=127.17, lon1=127.65, lat0=0.56, lat1=1.219, s=440.0, at=(0, 0),
                 places=["Ternātēs", "Tidōris", "Tolocum", "Tabona", "Mariacum", "Geilōlum"])
INSET_IV = dict(num="IV", lon0=127.77, lon1=128.37, lat0=-3.88, lat1=-3.0745, s=360.0, at=(0, 0), places=["Amboīnum", "Rucutellum", "Veranula"])
CLOSE_UPS = [INSET_I, INSET_II, INSET_III, INSET_IV]
# too near one another to be told apart outside their close-up: no dot in the wider maps
ONLY_CLOSE = {"Tolocum", "Tabona", "Mariacum", "Rucutellum", "Veranula"}
m.INSET_NUMS = "I–II"
m.INDEX_Y, m.INDEX_COLS = 388.0, (-8, 270, 515, 789); m.INDEX_SHORT = {}

m.NO_DOT = set()
m.AREAS_INSET = {"I": [("SINCAPURĀNUM\nFRETUM", 1.92, 104.81, 9, 0.2, 0, True, (1.24, 103.95))]}
m.AREA_NAMES = {"Sincapurānum\nfretum", "Somatra", "Java", "Bornēum", "Mindanāum", "Celebēs", "Molūcæ"}   # large islands, and the group: named where they lie, no dot
m.AREAS = [("SOMATRA", -2.0, 102.6, 12.5, 2, 0, False, None), ("JAVA", -7.35, 110.3, 12, 3, 0, False, None), ("BORNĒUM", 0.9, 114.2, 17, 6, 0, False, None), ("MINDANĀUM", 7.93, 125.24, 8.2, 0, 0, False, None),
           ("CELEBĒS", 1.95, 121.9, 12, 2, 0, False, None), ("MOLŪCÆ", 3.45, 127.4, 12, 2, 0, False, None)]
m.SHOWN = {"III": "IIa", "IV": "IIb"}   # these two enlarge parts of close-up II
AS_REGION = {"Camboja", "Pegusia", "Sion", "Chersonēsus Aurea"}   # region names (the peninsula's in inset I, for want of room), still in the index
OFF_MAP = {"Gometiī Sequeriæ īnsula"}   # east of the frame: an arrow at its latitude, drawn by neatline()
OFF_LAT = 9.97
UNPLACED = "situs ignōtus"   # the index's word for a row without a position
# label positions from the mark: (dx, dy, anchor); those of A4_LEADER and INSET_LEADERS have a leader line
m.A4_POS = {"Martabānum": (8.0, 4.0, "start"), "Acēnum": (-8.0, -9.0, "middle"),
            "Pedir": (5.0, -8.0, "start"), "Daja": (-7.0, 8.0, "end"), "Pacēnum\nrēgnum": (12.0, -12.0, "start"), "Agacīnum": (8.0, -12.0, "start"),
            "Sunda": (5.0, -8.0, "start"), "Bornēum urbs": (-10.0, -6.0, "end"), "Patanī": (8.0, 0.0, "start"), "Macazar": (-9.0, 4.0, "end"),
            "Panēnsis\nurbs": (9.0, -6.0, "start"), "Cosmī": (8.0, 5.0, "start"), "Solor": (0.0, 22.0, "middle"), "Cetigānum": (9.0, 8.0, "start")}
m.A4_LEADER = {"Mathānus": (64.0, -14.0, "start"), "Siligānum": (26.5, -4.0, "start"), "Butuanius rēx": (25.5, 2.0, "start"),
               "Subum": (-45.0, 12.0, "end"), "Camiguīnus rēx": (-58.0, 18.0, "end"), "Pimilarānus rēx": (-38.0, 8.0, "end")}
m.A4_POS_INSET = {
    "I": {"Malāca": (-10.0, 3.0, "end"), "Ugentāna": (-4.0, -11.0, "middle"), "Sincapurānum\nfretum": (32.0, -44.0, "start"), "Muar": (-5.0, 14.0, "end"),
          "Siacāna urbs": (1.0, 16.0, "middle"), "Camparis": (-7.0, 4.5, "end"), "Lingua": (-8.0, 4.0, "end"), "Bintānum": (12.0, -17.0, "middle")},
    "II": {"Mauricæ\nīnsulæ": (15.0, -2.0, "start"), "Batochīna\nMaurica": (46.0, -21.0, "start"), "Papuæ īnsulæ": (3.0, -17.0, "middle"),
           "Vaigeus": (-20.0, 27.0, "end"), "Baciānum": (-8.0, 22.0, "middle"), "Batochīna Muaris": (40.0, -28.0, "middle"),
           "Vaigamānus": (0.0, -9.0, "middle"), "Banda": (8.0, 5.0, "start"), "Maquiēnum": (-8.0, 5.0, "end")},
    "III": {"Tolocum": (9.0, -3.0, "start"), "Ternātēs": (8.0, 8.0, "start"), "Tidōris": (4.0, 43.0, "middle"), "Mariacum": (-9.0, 5.0, "end"),
            "Tabona": (-21.0, 5.0, "end"), "Geilōlum": (9.0, 5.0, "start")},
    "IV": {"Amboīnum": (-28.0, 66.0, "middle"), "Rucutellum": (5.0, -17.0, "middle"), "Veranula": (8.0, 4.5, "start")}}
INSET_LEADERS = {"Sincapurānum\nfretum", "Batochīna\nMaurica", "Vaigeus", "Tabona", "Tidōris", "Amboīnum", "Batochīna Muaris"}
m.PINS = {"Amboīnum", "Batochīna Muaris", "Mauricæ\nīnsulæ"}
m.INSET_REGIONS = {"I": [("CHERSONĒSUS", 2.6, 102.8, 12, 2), ("AUREA", 2.4, 102.8, 12, 2), ("SOMATRA", -0.15, 102.5, 14, 5)]}
m.REGIONS = [("PEGUSIA", 17.45, 95.9, 11, 1.5), ("SION", 15.9, 104.6, 16, 7), ("CAMBOJA", 12.6, 105.1, 13, 2), ("ŌCEANUS INDICUS", -8.9, 99.2, 17, 5)]
m.A4_REGION_MOVE = {}; m.REGION_ROT_A4 = {}; m.REGION_SIZE = {}; m.SEA_LABELS = (); m.SEA_FIT = {}
m.GULFS = {"SINUS GANGĒTICUS": [(94.6, 15.2), (95.3, 13.5), (95.8, 11.0), (96.2, 8.5), (96.6, 6.5)]}
m.CART_TOP = True
m.CART_TEXT = ("Malāca et Molūcæ", "ā Somatrā ad Papuās īnsulās", "loca librōrum IV, V, VII–XII, XV, XVI")


def neatline(st):
    """map_base's neatline, for these latitudes: the degree bar's cells cut at the frame; and the arrow to the island east of it."""
    ink, paper, font = st["ink"], st["paper"], st["font"]; M, W, H = m.M, m.W, m.H
    x0, y0, x1, y1 = M, M, M + W, M + H
    out = [f'<rect x="{x0 - 14}" y="{y0 - 14}" width="{W + 28}" height="{H + 28}" fill="none" stroke="{ink}" stroke-width="1.6"/>',
           f'<rect x="{x0}" y="{y0}" width="{W}" height="{H}" fill="none" stroke="{ink}" stroke-width="0.8"/>']
    for lon in range(2 * math.floor(m.LON0 / 2), math.ceil(m.LON1), 2):
        left = max(m.xy(0, lon)[0], x0); right = min(m.xy(0, lon + 2)[0], x1); fill = ink if (lon // 2) % 2 else paper
        for yy in (y0 - 7, y1):
            out.append(f'<rect x="{left:.1f}" y="{yy:.1f}" width="{right - left:.2f}" height="7" fill="{fill}" stroke="{ink}" stroke-width="0.4"/>')
    for lat in range(2 * math.floor(m.LAT0 / 2), math.ceil(m.LAT1), 2):
        top = max(m.xy(lat + 2, 0)[1], y0); bottom = min(m.xy(lat, 0)[1], y1); fill = ink if (lat // 2) % 2 else paper
        for xx in (x0 - 7, x1):
            out.append(f'<rect x="{xx:.1f}" y="{top:.1f}" width="7" height="{bottom - top:.2f}" fill="{fill}" stroke="{ink}" stroke-width="0.4"/>')
    for lon in m.GRAT_LONS:
        out.append(f'<text x="{m.xy(0, lon)[0]:.1f}" y="{y0 - 19}" text-anchor="middle" font-size="12" fill="{ink}" font-family="{font}">{lon}</text>')
    for lat in GRAT_LATS:
        out.append(f'<text x="{x0 - 18}" y="{m.xy(lat, 0)[1] + 4:.1f}" text-anchor="end" font-size="12" fill="{ink}" font-family="{font}">{lat}</text>')
    y = m.xy(OFF_LAT, 0)[1]; size = st["label_size"]
    out.append(f'<path d="M{x1 - 34:.1f},{y:.1f}H{x1 - 6:.1f}m-7,-4l7,4l-7,4" fill="none" stroke="{ink}" stroke-width="1"/>')
    for k, t in enumerate(("Gometiī Sequeriæ", "īnsula")):
        out.append(m.text_el(x1 - 6, y - 23 + k * m.LEAD * size, "end", size, t, ink, font, extra=f' stroke="{ink}" stroke-width="{st["label_stroke"]}"'))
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
        c, r = divmod(i, per); x = x0 + m.INDEX_COLS[c]; y = iy + 30 + r * 23.5; q = "?" if p["inferred"] == "1" else ""
        note = "" if p["lat"] else f' <tspan font-style="italic">({UNPLACED})</tspan>'
        o.append(f'<text x="{x + 40:.1f}" y="{y:.1f}" font-size="13.5" text-anchor="end" fill="{soft}">{p["first"].removeprefix("L")}</text>'
                 f'<text x="{x + 50:.1f}" y="{y:.1f}" font-size="14.5"><tspan font-style="italic">{escape(p["label"].replace(chr(10), " "))}</tspan>'
                 f'<tspan fill="{soft}"> · {escape(MODERN.get(p["modern"], p["modern"]))}{q}{note}</tspan></text>')
    return "\n".join(o + ["</g>"])


# the place today, shortened for the index
MODERN = {"Pago, on the Muar river (Pagoh?)": "Pago (Pagoh)", "Toluko (Fort Tolukko), Ternate": "Toluko, on Ternate",
          "Moro: Morotai and the coast of northern Halmahera": "Morotai, Halmahera", "Moluccas (Maluku Islands)": "Moluccas", "Brunei (the old capital)": "Brunei",
          "Siam (the Ayutthaya Kingdom)": "Siam", "Pasai (Samudera Pasai)": "Pasai", "Tobona (Foramadiahi), on Ternate": "Tobona, on Ternate",
          "Marieko (Mareku), on Tidore": "Marieko, on Tidore", "Tolo, a village on Halmahera": "Tolo, Halmahera", "Dumanquilas Bay, Mindanao": "Dumanquilas Bay",
          "Sunda Kelapa (Jakarta)": "Jakarta", "Mottama (Martaban)": "Mottama"}


def clip(rings, lon0, lon1, lat0, lat1):
    """The rings cut to a box: a continent's whole coast in every close-up makes the browser take minutes. The cut edges lie outside the frame."""
    out = []
    for ring in rings:
        if max(p[0] for p in ring) < lon0 or min(p[0] for p in ring) > lon1 or max(p[1] for p in ring) < lat0 or min(p[1] for p in ring) > lat1:
            continue
        P = ring[:-1] if ring[0] == ring[-1] else ring
        for axis, lim, keep in ((0, lon0, 1), (0, lon1, -1), (1, lat0, 1), (1, lat1, -1)):
            Q = []
            for a, b in zip(P[-1:] + P[:-1], P):
                ina, inb = (a[axis] - lim) * keep >= 0, (b[axis] - lim) * keep >= 0
                if ina != inb:
                    t = (lim - a[axis]) / (b[axis] - a[axis])
                    Q.append([a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])])
                if inb:
                    Q.append(b)
            P = Q
            if not P:
                break
        if len(P) > 2:
            out.append(P + [P[0]])
    return out


def facing(rings, pls, dots, report):
    """The facing page: the four close-ups, spread over its width, and the index below."""
    st = m.A4; ink, paper, font = st["ink"], st["paper"], st["font"]; o_defs, o = [], []
    TW, TH = m.PAGE_W, m.PAGE_H
    size = lambda ins: ((ins["lon1"] - ins["lon0"]) * ins["s"], (ins["lat1"] - ins["lat0"]) * ins["s"])
    gap = (TW - 34 - sum(size(i)[0] for i in m.INSETS)) / (len(m.INSETS) - 1); x, top = 17.0, 48.0
    for ins in m.INSETS:
        w, h = size(ins); ins["box"] = (x, top, x + w, top + h); x += w + gap
        o.append(m.draw_inset(ins, near(rings, ins), [p for p in dots if p["label"] in ins["places"] or p["label"] not in ONLY_CLOSE], st, False, False, o_defs, report))
    # the areas of insets III and IV, in inset II
    x0, y0, _, _ = INSET_II["box"]; v = m.View(INSET_II["lon0"], INSET_II["lat1"], INSET_II["s"], x0, y0, 0, 0)
    for ins in (INSET_III, INSET_IV):
        ax, ay = v.xy(ins["lat1"], ins["lon0"]); bx, by = v.xy(ins["lat0"], ins["lon1"])
        o.append(f'<rect x="{ax:.1f}" y="{ay:.1f}" width="{bx - ax:.1f}" height="{by - ay:.1f}" fill="none" stroke="{ink}" stroke-width="0.8"/>'
                 f'<rect x="{ax - 24:.1f}" y="{ay:.1f}" width="24" height="18" fill="{paper}" stroke="{ink}" stroke-width="0.6"/>'
                 f'<text x="{ax - 12:.1f}" y="{ay + 14:.1f}" text-anchor="middle" font-size="14" font-family="{font}" fill="{ink}">{m.SHOWN[ins["num"]]}</text>')
    head = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {TW:.1f} {TH:.1f}" width="{TW * m.PT:.1f}pt" height="{TH * m.PT:.1f}pt">',
            "<defs>" + "\n".join(o_defs) + "</defs>", f'<rect width="100%" height="100%" fill="{paper}"/>',
            f'<text x="12" y="26" font-size="17" letter-spacing="3" font-family="{font}" fill="{st["key_ink"]}">PARTĒS AMPLIUS DĒPICTÆ</text>']
    return "\n".join(head + o + [index_of_places(st, pls, m.INDEX_Y), "</svg>"])


def near(rings, ins):
    """The land of a close-up and 30 units round it."""
    d = 30 / ins["s"]
    return clip(rings, ins["lon0"] - d, ins["lon1"] + d, ins["lat0"] - d, ins["lat1"] + d)


def place_labels(space, items, lines, fixed, base=m.place_labels):
    """map_base's placing, with leaders in the insets too (its fixed inset positions have none)."""
    return base(space, items, lines, {k: (*v[:3], v[3] or k in INSET_LEADERS) for k, v in fixed.items()})


m.neatline_a4 = neatline; m.place_labels = place_labels

if __name__ == "__main__":
    rings = m.raw_rings(sys.argv[1]); out = sys.argv[3]; m.FONT_DIR = sys.argv[4]
    pls = [dict(p, label=m.LABEL_FORMS.get(p["label"], p["label"])) for p in m.places(sys.argv[2])]
    dots = [p for p in pls if p["lat"] and p["label"] not in AS_REGION and p["label"] not in OFF_MAP]
    fine = [q for name in FINE_LAND for q in m.raw_rings(pathlib.Path(sys.argv[1]).with_name(name))] or rings
    with open(f"{out}/B-map.tsv", "w", encoding="utf-8", newline="\n") as f:      # the key as text, for the EPUB
        f.write("kind\tkey\tname\tnote\n")
        for p in sorted(pls, key=order):
            f.write(f"place\t{p['first']}\t{p['label'].replace(chr(10), ' ')}\t{p['modern']}{'?' if p['inferred'] == '1' else ''}\n")
    r = {}
    # the main map frames insets I and II; what III and IV show is only marked there
    m.INSETS = [INSET_I, dict(INSET_II, places=INSET_II["places"] + INSET_III["places"] + INSET_IV["places"])]
    main_dots = [p for p in dots if p["label"] not in ONLY_CLOSE]
    open(f"{out}/B-map-print.svg", "w", encoding="utf-8").write(m.book_type(m.build_a4(rings, main_dots, report=r, route_names="roundels")))
    m.INSETS = CLOSE_UPS
    open(f"{out}/B-map-print-key.svg", "w", encoding="utf-8").write(m.book_type(facing(fine, pls, dots, r)))
    with open(f"{out}/B-report.txt", "w", encoding="utf-8") as f:
        for k, v in r.items():
            f.write(f"== {k} ==\n" + "\n".join(map(str, v)) + "\n")
