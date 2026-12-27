"""The map of Rougemont's history: China about 1660, with the provinces of the book's own folded map (p. 19 of 1673).

    python -I map_Hist.py LAND.geojson places-Hist.tsv OUTDIR FONTS

Drawn by Maffei's map E (works/maffei/maps/map_E.py and map_base.py, left as they are), with its own frame, names, borders and rivers
(borders.py). Three close-ups stand on the facing page with the index below them; in the index a place has the first section that names
it. The 1673 map can be read only at its edges, the scan showing it folded: it gives the style (dotted provinces, the two rivers) and
the names SVCHVEN and IVNNAN; the other names are the text's."""
import importlib.util
import json
import math
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
spec = importlib.util.spec_from_file_location("map_E", ROOT / "works" / "maffei" / "maps" / "map_E.py")
e = importlib.util.module_from_spec(spec); spec.loader.exec_module(e)
m = e.m
LINES = json.loads((ROOT / "sources" / "naturalearth" / "china-1673.json").read_text(encoding="utf-8"))

m.LON0, m.LON1, m.LAT0, m.LAT1 = 96.0, 128.0, 18.6, 40.8
m.S = 992.0 / (m.LON1 - m.LON0)
m.W, m.H = (m.LON1 - m.LON0) * m.S, (m.LAT1 - m.LAT0) * m.S
m.MAIN = m.View(m.LON0, m.LAT1, m.S, m.M, m.M, m.W, m.H)
m.GRAT_LONS = range(100, 128, 5); e.GRAT_LATS = range(20, 41, 5)
m.TROPIC_AT = {"Tropicus Cancrī": 124.3}
e.INSET_I = dict(num="I", lon0=118.35, lon1=121.95, lat0=29.95, lat1=32.6, s=98.0, at=(0, 0), numside=1,
                 places=["Nankīnum", "Chinkiam", "Qua-cheu", "Cúmmím", "Sú cheú", "Chám xó", "Hám chéu"])
e.INSET_II = dict(num="II", lon0=117.62, lon1=119.42, lat0=23.9, lat1=25.28, s=187.8, at=(0, 0), numside=2,
                  places=["Hiá múen só", "Chin-cheu"])
e.INSET_III = dict(num="III", lon0=112.15, lon1=114.35, lat0=21.85, lat1=23.5, s=157.4, at=(0, 0), numside=2,
                   places=["Quàm chéu fú", "Macāum", "Chaó Kím"])
e.INSETS = [e.INSET_I, e.INSET_II, e.INSET_III]
e.ON_BOTH = {"Nankīnum"}
m.INSET_NUMS = "I–III"
e.INDEX_COLS, e.INDEX_STEP = (17.0, 372.0, 727.0), 26.0
m.AREA_NAMES = set(); m.AREAS = []
e.AS_REGION = {"Yamzinkiam", "Hoám hó", "Mièn qué", "Fōrmōsa"}
# labels.py places the towns' names, but for Amoy and Macao: on small islands, with no clear place beside the dot, they
# take the nearest clear one (nearest). They are tested like the rest.
m.A4_POS = {}; m.A4_LEADER = {}
m.A4_POS_INSET = {"II": {}, "III": {}}                     # filled by nearest(): the shortest leader line that reaches a clear place
e.INSET_LEADERS.clear(); e.INSET_LEADERS.update({"Hiá múen só", "Macāum"}); m.PINS = {"Hiá múen só", "Macāum"}
m.INSET_REGIONS = {"I": [("NANKĪNĒNSIS", 31.95, 119.55, 12, 2), ("CHEKIAM", 30.12, 119.4, 11, 2)],
                   "II": [("FOKIEN", 24.78, 117.85, 12, 2)], "III": [("QUÀM TÚM", 22.75, 112.75, 13, 3)]}
m.REGIONS = [("PĒKĪNĒNSIS", 38.55, 115.75, 11.5, 1.2), ("XANSÍ", 36.9, 111.95, 11.5, 2), ("XENSÍ", 35.4, 108.3, 12.5, 3), ("XANTÚM", 35.45, 117.95, 11.5, 2),
             ("HONÁN", 33.75, 113.3, 12, 3), ("NANKĪNĒNSIS", 32.85, 117.75, 11, 0.8), ("SUCHUEN", 30.6, 103.6, 13, 4), ("HUQUÁM", 28.2, 111.55, 12.5, 3.5),
             ("KIAMSÍ", 27.6, 115.6, 11.5, 2), ("CHEKIAM", 29.0, 120.05, 10.5, 1), ("FOKIEN", 26.3, 117.95, 11.5, 1.6), ("QUAMTÚM", 23.95, 115.0, 11, 1.4),
             ("QUAMSÍ", 23.85, 108.35, 12, 3), ("QUEICHEU", 26.85, 106.85, 11.5, 2), ("YUNNÁN", 23.9, 101.2, 12, 3), ("FŌRMŌSA", 24.3, 121.22, 7, 0),
             ("TARTARIA", 39.9, 101.9, 14, 7), ("MIÈN QUÉ", 21.9, 97.6, 12, 2), ("CORĒA", 36.6, 127.25, 8, 0.4), ("ŌCEANUS SĪNICUS", 28.3, 124.9, 13, 2.5)]
m.CART_TEXT = ("Imperium Sīnārum", "in prōvinciās quīndecim dīvīsum", "loca historiæ Tartaro-Sīnicæ")
m.CART_TOP = False


def path(line, v, tol):
    pts, last = [], None
    for lon, lat in line:
        p = v.xy(lat, lon)
        if last and abs(p[0] - last[0]) + abs(p[1] - last[1]) < tol and (lon, lat) != tuple(line[-1]):
            continue
        pts.append(p); last = p
    near = [p for p in pts if v.ox - 300 < p[0] < v.ox + v.w + 300 and v.oy - 300 < p[1] < v.oy + v.h + 300]
    return "M" + "L".join(f"{x:.1f},{y:.1f}" for x, y in pts) if len(near) > 1 else ""


def layers(st, lid, v):
    """Rivers and dotted borders, cut to the land and to the view's own box."""
    ink, k = st["ink"], (v.s / m.S) ** 0.4
    riv = " ".join(path(l, v, 1.2) for lines in LINES["rivers"].values() for l in lines)
    bor = " ".join(path(l, v, 1.6) for l in LINES["borders"]); fro = " ".join(path(l, v, 1.6) for l in LINES["frontier"])
    return (f'<clipPath id="{lid}-box"><rect x="{v.ox}" y="{v.oy}" width="{v.w}" height="{v.h}"/></clipPath><g clip-path="url(#{lid}-box)" fill="none" stroke="{ink}" stroke-linejoin="round" stroke-linecap="round">'
            f'<path d="{riv}" stroke-width="{1.5 * k:.2f}" opacity="0.55"/>'
            f'<path d="{bor}" stroke-width="{0.95 * k:.2f}" stroke-dasharray="0.1 {3.4 * k:.2f}" opacity="0.9"/>'
            f'<path d="{fro}" stroke-width="{1.25 * k:.2f}" stroke-dasharray="0.1 {3.4 * k:.2f}"/></g>')


def pieces(v, kinds=("rivers", "borders", "frontier")):
    """The line pieces of the rivers and borders that fall in a view."""
    lines = [l for k in kinds for l in (sum(LINES["rivers"].values(), []) if k == "rivers" else LINES[k])]
    out = []
    for l in lines:
        d = path(l, v, 1.6)
        out += [(p, q) for p, q in (m.labels.segments(d) if d else ()) if -40 < p[0] - v.ox < v.w + 40 and -40 < p[1] - v.oy < v.h + 40]
    return out


def touched(box, segs, pad):
    x0, y0, x1, y1 = min(c[0] for c in box) - pad, min(c[1] for c in box) - pad, max(c[0] for c in box) + pad, max(c[1] for c in box) + pad
    return sum(m.labels.clipped(p, q, (x0, y0, x1, y1)) > 0 for p, q in segs)


SEA = {"ŌCEANUS SĪNICUS"}
FAULTS = []
TURNED = {"CORĒA": range(60, 116, 5)}                        # a name set along its narrow land: the angles tried, the largest letters that fit
LINE = 20                                                    # a name with a line stands so far off its dot that the line shows


def turned(lab, lat, lon, size, v, segs):
    """The largest place for a name turned to run along its land, clear of its coast and of the frame: (lat, lon, size, spacing, angle)."""
    X, Y = v.xy(lat, lon)
    for s in (15, 14, 13, 12, 11, 10, 9):
        sp = 0.16 * s; w = m.est_w(lab, s, caps=True, spacing=sp)
        for dx, dy in sorted(((dx, dy) for dx in range(-40, 41, 2) for dy in range(-90, 91, 3)), key=lambda q: q[0] ** 2 + q[1] ** 2 / 4):
            for a in TURNED[lab]:
                x, y = X + dx, Y + dy; c, z = math.cos(math.radians(-a)), math.sin(math.radians(-a))
                corners = m.text_box(x, y, "middle", s, w, a)
                if max(q[0] for q in corners) > v.ox + v.w - 4:
                    continue
                back = lambda q: (x + (q[0] - x) * c - (q[1] - y) * z, y + (q[0] - x) * z + (q[1] - y) * c)
                if touched(m.text_box(x, y, "middle", s, w), [(back(p), back(q)) for p, q in segs], 3.0):
                    continue
                return v.lat1 - (y - v.oy) / v.s, v.lon0 + (x - v.ox) / v.s, s, sp, a
    return None


def settle(regions, v, rings, dots, sheet, taken=(), numeral=None):
    """Each region's name moved to the nearest spot to the one wanted (within 75 px) where it is clear of the coast, the rivers, the borders,
    the dots, the other names of regions and the frame. A name with no such spot is a fault, and the map is not finished (see the end)."""
    coast = m.labels.segments(m.land_d(rings, v, v.lon0 - 2, v.lon0 + v.w / v.s + 2, v.lat1 - v.h / v.s - 2, v.lat1 + 2, tol=1.0))
    segs = coast + pieces(v); marks = [v.xy(float(p["lat"]), float(p["lon"])) for p in dots]; boxes = [*taken]; out = []
    steps = sorted(((dx, dy) for dx in range(-75, 76, 3) for dy in range(-75, 76, 3)), key=lambda q: q[0] ** 2 + 1.6 * q[1] ** 2)
    if numeral:
        boxes.append(numeral)
    for lab, lat, lon, size, sp in regions:
        if lab in TURNED:
            place = turned(lab, lat, lon, size, v, segs)
            if place:
                *spot, angle = place; m.REGION_ROT_A4[lab] = angle; out.append((lab, *spot)); print(f"{lab}: size {spot[2]}, turned {angle} degrees")
            else:
                FAULTS.append(f"{sheet}: no clear place for {lab}"); out.append((lab, lat, lon, size, sp))
            continue
        X, Y = v.xy(lat, lon); w = m.est_w(lab, size, caps=True, spacing=sp)
        for dx, dy in steps:
            box = m.text_box(X + dx, Y + dy, "middle", size, w); xs, ys = [c[0] for c in box], [c[1] for c in box]
            if min(xs) < v.ox + 4 or max(xs) > v.ox + v.w - 4 or min(ys) < v.oy + 4 or max(ys) > v.oy + v.h - 4:
                continue
            if any(min(xs) - 7 < x < max(xs) + 7 and min(ys) - 7 < y < max(ys) + 7 for x, y in marks):
                continue
            if any(min(xs) < b[2] + 4 and max(xs) > b[0] - 4 and min(ys) < b[3] + 4 and max(ys) > b[1] - 4 for b in boxes):
                continue
            if touched(box, segs, 2.5):
                continue
            boxes.append((min(xs), min(ys), max(xs), max(ys)))
            out.append((lab, v.lat1 - (Y + dy - v.oy) / v.s, v.lon0 + (X + dx - v.ox) / v.s, size, sp)); break
        else:
            FAULTS.append(f"{sheet}: no clear place for {lab}"); out.append((lab, lat, lon, size, sp))
    return out


def nearest(name, v, rings, dots, taken):
    """The clear place nearest a dot for a name with a leader line: (dx, dy, anchor)."""
    segs = m.labels.segments(m.land_d(rings, v, v.lon0 - 2, v.lon0 + v.w / v.s + 2, v.lat1 - v.h / v.s - 2, v.lat1 + 2, tol=1.0)) + pieces(v)
    p = next(p for p in dots if p["label"] == name); x, y = v.xy(float(p["lat"]), float(p["lon"])); size = m.A4["label_size"]; w = m.est_w(name, size); best = None
    marks = [v.xy(float(q["lat"]), float(q["lon"])) for q in dots if q is not p]
    for a in ("start", "end", "middle"):
        for dx in range(-60, 61, 2):
            for dy in range(-60, 61, 2):
                b = m.text_box(x + dx, y + dy, a, size, w); x0, y0, x1, y1 = b[0][0], b[0][1], b[2][0], b[2][1]
                gap = ((max(x0 - x, 0, x - x1)) ** 2 + (max(y0 - y, 0, y - y1)) ** 2) ** 0.5
                if gap < LINE or best and gap >= best[0] or x0 < v.ox + 5 or x1 > v.ox + v.w - 5 or y0 < v.oy + 5 or y1 > v.oy + v.h - 5:
                    continue
                if touched(b, segs, 1.5) or any(x0 - 6 < q[0] < x1 + 6 and y0 - 6 < q[1] < y1 + 6 for q in marks) or any(x0 < t[2] and x1 > t[0] and y0 < t[3] and y1 > t[1] for t in taken):
                    continue
                best = (gap, dx, dy, a)
    if not best:
        FAULTS.append(f"no clear place near {name}"); return (8, 5, "start")
    return best[1:]


base_land, base_lines, base_check = m.sea_and_land, m.area_lines, m.Space.check
m.sea_and_land = lambda st, lid, v, *a: base_land(st, lid, v, *a) + layers(st, lid, v)
m.area_lines = lambda v, areas: base_lines(v, areas) + pieces(v)          # the towns' names keep off the rivers and the borders too
e.order = lambda p: (int(p["first"]), p["label"])
e.MODERN = {}

if __name__ == "__main__":
    rings = m.raw_rings(sys.argv[1]); out = sys.argv[3]; m.FONT_DIR = sys.argv[4]
    pls = m.places(sys.argv[2]); dots = [p for p in pls if p["label"] not in e.AS_REGION]
    with open(f"{out}/Hist-map.tsv", "w", encoding="utf-8", newline="\n") as f:
        f.write("kind\tkey\tname\tnote\n")
        for p in sorted(pls, key=e.order):
            f.write(f"place\tHist.{p['first']}\t{p['label']}\t{p['modern']}{'?' if p['inferred'] == '1' else ''}\n")
    r = {}; fine = m.raw_rings(pathlib.Path(sys.argv[1]).with_name("ne_10m_land.geojson"))
    frames = []
    for i in e.INSETS:                                                    # the close-ups' frames on the main map
        (x0, y1), (x1, y0) = m.MAIN.xy(i["lat0"], i["lon0"]), m.MAIN.xy(i["lat1"], i["lon1"]); frames.append((x0, y0, x1, y1))
    cart = (m.MAIN.ox + m.W - 270, m.MAIN.oy + m.H - 105, m.MAIN.ox + m.W, m.MAIN.oy + m.H)
    main_dots = [p for p in dots if not any(p["label"] in i["places"] for i in e.INSETS) or p["label"] in e.ON_BOTH]
    m.REGIONS = settle(m.REGIONS, m.MAIN, rings, main_dots, "main map", [*frames, cart])
    x = 17.0
    for i in e.INSETS:                                                    # where map E's facing page puts them
        v = m.View(i["lon0"], i["lat1"], i["s"], x, 48.0, (i["lon1"] - i["lon0"]) * i["s"], (i["lat1"] - i["lat0"]) * i["s"]); x += v.w + 22
        near = [p for p in dots if i["lon0"] <= float(p["lon"]) <= i["lon1"] and i["lat0"] <= float(p["lat"]) <= i["lat1"]]
        m.INSET_REGIONS[i["num"]] = settle(m.INSET_REGIONS[i["num"]], v, e.cut(fine, i), near, "close-up " + i["num"], numeral=(v.ox, v.oy, v.ox + 32, v.oy + 26))
        for name in sorted(e.INSET_LEADERS & set(i["places"])):
            m.A4_POS_INSET[i["num"]][name] = nearest(name, v, e.cut(fine, i), near, [(v.ox, v.oy, v.ox + 32, v.oy + 26)])
    m.INSETS = [dict(i, places=[n for n in i["places"] if n not in e.ON_BOTH]) for i in e.INSETS]
    open(f"{out}/Hist-map-print.svg", "w", encoding="utf-8").write(m.book_type(m.build_a4(rings, dots, report=r, route_names="roundels")))
    m.INSETS = e.INSETS
    open(f"{out}/Hist-map-print-key.svg", "w", encoding="utf-8").write(m.book_type(e.facing(fine, pls, dots, r)))
    FAULTS += [f"{k}: {x}" for k, v in r.items() for x in map(str, v) if "wholly on land False" in x or k.startswith(("LABELS", "inset")) and "coast" not in k and "region" not in k and x.strip()]
    with open(f"{out}/Hist-report.txt", "w", encoding="utf-8") as f:
        for k, v in r.items():
            f.write(f"== {k} ==\n" + "\n".join(map(str, v)) + "\n")
    if FAULTS:
        raise SystemExit("map_Hist: names that touch a line or another name:\n  " + "\n  ".join(FAULTS))
