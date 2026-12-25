"""Map D (book 8): Magellan's voyage of 1519-1522, on map_base.py's drawing.

python -I map_D.py LAND.geojson places-D.tsv OUTDIR FONTS

The frame runs from the Indian Ocean (left) over the Pacific to Africa (right), so that the voyage out is one line westwards; only the
Victoria's return leaves the frame, south of Africa on the left, and comes in again on the right. East longitudes above 30 are drawn as
lon - 360. Mercator's projection, so that the strait is large enough. Drawn: Magellan out (8.2-5), the ship that turned back in the
strait (8.4), the two ships from Cebu to the Moluccas (8.8), the Victoria home and the other ship out and back (8.9). The line between
two places Maffei names is a likely course, not his."""

import math
import pathlib
import sys
import types


def Y(lat):
    """Mercator: the height of a parallel, in degrees of the equator."""
    return math.degrees(math.log(math.tan(math.pi / 4 + math.radians(lat) / 2)))


def lon_(lon):
    return lon - 360 if lon > 30 else lon


# map_base.py is read, not changed: these lines of it assume a plate carrée and a title in a right-hand corner
src = (pathlib.Path(__file__).resolve().parent / "map_base.py").read_text(encoding="utf-8")
for old, new, n in (
        ("M + (LAT1 - lat) * S", "M + (Y(LAT1) - Y(lat)) * S", 1),
        ("self.oy + (self.lat1 - lat) * self.s", "self.oy + (Y(self.lat1) - Y(lat)) * self.s", 1),
        ('(ins["lat1"] - ins["lat0"]) * ins["s"]', '(Y(ins["lat1"]) - Y(ins["lat0"])) * ins["s"]', 2),
        ("cx0 = M + W - cw - 12; cy0 = M + 14 if CART_TOP else M + H - ch - 14", "cx0, cy0 = CART_AT", 1),
        ('"SINUS", "ARABICUS"))', '"SINUS", "ARABICUS", "INDICUS"))', 2)):
    assert src.count(old) == n, (old, src.count(old))
    src = src.replace(old, new)
assert "for lat in range(-40, 46, 10):" in src
src = src.replace("for lat in range(-40, 46, 10):", "for lat in LAT_LINES:")
m = types.ModuleType("map_base_D"); m.Y = Y; m.LAT_LINES = (-40, -20, 20, 40, 60); m.CART_AT = (0, 0)
exec(compile(src, "map_base.py", "exec"), m.__dict__)

WIDTH = m.W
m.LON0, m.LON1, m.LAT0, m.LAT1 = -333.0, 30.0, -61.5, 63.5
m.S = WIDTH / (m.LON1 - m.LON0); m.H = (Y(m.LAT1) - Y(m.LAT0)) * m.S
m.MAIN = m.View(m.LON0, m.LAT1, m.S, m.M, m.M, m.W, m.H)
m.GRAT_LONS = range(-330, 31, 30)
m.ENCLOSED = m.ENCLOSED + [[(x - 360, y) for x, y in P] for P in m.ENCLOSED]

SEVILLE, TIDORE, CEBU = (36.78, -6.45), (0.6833, -232.6), (10.24, -236.1)   # CEBU: the harbour, beside the island's mark
STRAIT = [(-52.48, -68.4), (-52.46, -69.0), (-52.43, -69.4), (-52.59, -69.72), (-52.68, -70.1), (-52.83, -70.45), (-53.1, -70.75), (-53.55, -70.8), (-53.93, -71.2), (-53.77, -72.0), (-53.6, -72.4), (-53.48, -72.8), (-53.2, -73.2),
          (-53.0, -73.6), (-52.86, -74.0), (-52.68, -74.6)]
OUT = [SEVILLE, (33, -13.5), (29.6, -18.6), (25, -20.8), (18, -21), (9, -20.2), (0, -25), (-8, -33), (-16, -37.3), (-24, -42.6), (-34, -50.5), (-41, -60), (-45.5, -64.2), (-47.8, -65.2),
       (-49.4, -67.3), (-51.7, -67.8)]
PACIFIC = [(-50.5, -77.2), (-43, -79.5), (-34, -82.5), (-24, -91), (-16, -109), (-11.8, -132), (-6.0, -155), (2, -176), (9.0, -196), (12.3, -212), (11.9, -226), (10.75, -233.6)]
SURIGAO = [(10.35, -234.3), (10.0, -234.65), (9.9, -235.05), (10.05, -235.33), (10.23, -235.58), (10.25, -235.85), (10.21, -235.98), CEBU]
m.ROUTES = [
    ("Magaliānes", "1519–1521", "L8.2", "a", OUT + STRAIT + PACIFIC + SURIGAO),
    ("Alia nāvis", "1520–1521", "L8.4", "b", [(-53.15, -70.55), (-52.87, -70.38), (-52.71, -70.1), (-52.62, -69.71), (-52.47, -69.35), (-52.54, -68.6), (-52.2, -66.8), (-49, -61), (-40, -51), (-27, -36.5), (-12, -29), (3, -30),
        (17, -34), (28, -32.5), (35.0, -25.5), (37.7, -16), SEVILLE]),
    ("Reliquī", "1521", "L8.8", "c", [CEBU, (9.95, -236.25), (9.4, -236.2), (8.95, -236.45), (8.7, -237.4), (8.4, -239.4), (8.15, -240.5), (7.65, -241.2), (7.1, -240.9), (6.7, -239.9),
        (6.2, -238.5), (5.7, -236.9), (4.4, -234.6), (2.6, -233.3), TIDORE]),
    ("Victōria", "1521–1522", "L8.9", "d", [TIDORE, (-0.6, -233.1), (-1.9, -233.2), (-2.75, -232.85), (-3.4, -232.6), (-4.4, -232.8), (-6.3, -233.8), (-8.0, -234.7), (-8.7, -235.15), (-9.2, -236.2), (-10.2, -237.4),
        (-13, -241.5), (-24, -259), (-34, -280), (-39.5, -300), (-39.8, -318), (-37.6, -332), (-36.2, -340)]),
    ("Victōria", "1521–1522", "L8.9", "d", [(-39.0, 36), (-37.6, 28), (-36.2, 20), (-32, 13.5), (-22, 6), (-8, -6), (3, -15.5), (9.5, -22), (15, -26.6), (22, -28), (30, -23.5), (35, -15.5), SEVILLE]),
    ("Altera nāvis", "1521–1522", "L8.9", "e", [TIDORE, (0.1, -233.2), (-0.9, -234.0), (-1.25, -234.7), (-0.7, -235.1), (0.0, -234.6), (0.55, -233.6), TIDORE]),
]
m.A4_ROUTES = {0: ("#9a2a1c", None, 0.0), 1: ("#c07f14", "9 3 1.8 3", 0.0), 2: ("#3a6b34", "5.5 3.5", 0.0), 3: ("#2b5878", "13 3.5 3 3.5 3 3.5", 0.0),
               4: ("#2b5878", "13 3.5 3 3.5 3 3.5", 0.0), 5: ("#6b3a6b", "3.2 2.6", 0.0)}
m.ROUTE_NO = {0: 1, 1: 2, 2: 3, 3: 4, 4: 4, 5: 5}
m.VOYAGES = [(0, "Magaliānes", "1519–1521"), (1, "Alia nāvis, ex eurīpō", "1520–1521"), (2, "Reliquī ad Molūcās", "1521"), (3, "Victōria, reditus", "1521–1522"),
             (5, "Altera nāvis", "1521–1522")]
m.ROUNDELS = [(0, (-12, -132)), (1, (-14, -29.4)), (3, (-34, -280)), (4, (-15, 0))]
m.LAND_LEGS = {}; m.INLAND = None; m.CALLS = {}; m.END_BAR = {0, 1, 2, 4}
NARROW = {k: 0.3 for k in range(len(OUT) - 1, len(OUT) + len(STRAIT))}      # the strait's legs: the waypoints keep the course off the shores
P0 = len(OUT) + len(STRAIT); NARROW.update({k: 0.3 for k in range(P0, P0 + len(PACIFIC) + len(SURIGAO))}); NARROW[P0] = 3.5
m.CLOSE = {0: {"*": 3.5, **NARROW}, 1: {"*": 3.5, **{k: 0.3 for k in range(6)}}, 2: 0.3, 3: 1.0, 5: 0.3}
m.LABEL_FORMS = {"Bonæ Speī prōmunturium": "Bonæ Speī\nprōmunturium", "Sānctī Jūliānī flūmen": "Sānctī Jūliānī\nflūmen"}
m.INSETS = [
    dict(num="I", lon0=-77.5, lon1=-63.5, lat0=-56.2, lat1=-48.2, s=19.0, at=(0, 0), numside=2, places=["Sānctī Jūliānī\nflūmen", "Eurīpus"]),
    dict(num="II", lon0=-247.0, lon1=-228.0, lat0=-8.0, lat1=13.0, s=13.6, at=(0, 0), places=["Tidōris"]),
    dict(num="III", lon0=-237.4, lon1=-235.0, lat0=9.2, lat1=11.7, s=92.0, at=(0, 0), places=["Subum", "Mathānus"]),
]
m.INDEX_Y, m.INDEX_COLS, m.PAGE_H = 400.0, (0, 250, 550, 735), 520.0; m.INDEX_SHORT = {}
m.INSET_NUMS = "I–III"; m.CHEV_INSETS = {"I", "II", "III"}
m.INSET_LANES = {"I": {0: (0.0, {"*": 4.5, **NARROW}), 1: (0.0, {"*": 4.5, **{k: 0.3 for k in range(6)}})}, "II": {0: (0.0, {"*": 4.5, **NARROW}), 2: (0.0, 1.0), 3: (0.0, 2.0), 5: (0.0, 0.3)}, "III": {0: (0.0, 0.3), 2: (0.0, 3.0)}}
m.INSET_ROUTE_W = {"I": 1.6, "II": 1.6, "III": 1.6}
m.INSET_ROUNDELS = {"I": [(0, (-51.6, -75.9)), (1, (-51.6, -65.4))], "II": [(0, (11.6, -230.2)), (2, (8.3, -239.6)), (3, (-6.0, -233.7)), (5, (-0.7, -235.1))], "III": [(0, (10.08, -235.35)), (2, (9.5, -236.2))]}
m.A4_POS_INSET = {"I": {}, "II": {"Tidōris": (8.0, 5.0, "start")}, "III": {"Mathānus": (8.0, -7.0, "start")}}
m.A4_POS = {"Canāriæ": (9.0, 5.0, "start"), "Hispalis": (7.0, 3.0, "start")}; m.A4_LEADER = {"Hesperidēs": (-46.0, 4.0, "end"), "Molūcæ": (27.0, -13.0, "start")}; m.BIG_POS = {}
m.NO_DOT = {"Canāriæ", "Molūcæ"}
m.REGIONS = [("ASIA", 47, -270, 26, 14), ("ĀFRICA", 14, 12, 17, 3), ("EURŌPA", 49, 17.5, 10.5, 1), ("INDIA", 25.6, -281, 10.5, 1), ("PERUĀNA TERRA", -7.5, -63.5, 8.5, 0.5),
             ("BRASĪLIA", -16, -53, 11.5, 1.2), ("ŌCEANUS", 36.5, -53.5, 13, 2.5), ("ATLANTICUS", 31.5, -53.5, 13, 2.5), ("ŌCEANUS ", -11, -281, 14, 4), ("INDICUS", -17.5, -281, 14, 4)]
m.A4_REGION_MOVE = {}; m.REGION_ROT_A4 = {}; m.REGION_SIZE = {}; m.SEA_LABELS = (); m.SEA_FIT = {}; m.GULFS = {}
m.TROPIC_AT = {"Tropicus Cancrī": -190, "Æquātor": -150, "Tropicus Capricornī": -170}
m.CART_AT = (m.MAIN.xy(0, -207)[0], m.MAIN.xy(57, 0)[1])
m.CART_TEXT = ("Liber Octāvus", "Magaliānis nāvigātiō", "ab Hispalī circum tōtum orbem")


def neatline(st):
    """The frame, with scales of ten degrees and longitudes counted from Greenwich both ways."""
    ink, paper, font = st["ink"], st["paper"], st["font"]; M, W, H, xy = m.M, m.W, m.H, m.xy
    x0, y0, x1, y1 = M, M, M + W, M + H
    o = [f'<rect x="{x0 - 14}" y="{y0 - 14}" width="{W + 28}" height="{H + 28:.1f}" fill="none" stroke="{ink}" stroke-width="1.6"/>',
         f'<rect x="{x0}" y="{y0}" width="{W}" height="{H:.1f}" fill="none" stroke="{ink}" stroke-width="0.8"/>']
    for k in range(-34, 3):
        a, b = max(k * 10, m.LON0), min(k * 10 + 10, m.LON1)
        if a < b:
            for yy in (y0 - 7, y1):
                o.append(f'<rect x="{xy(0, a)[0]:.1f}" y="{yy:.1f}" width="{(b - a) * m.S:.1f}" height="7" fill="{ink if k % 2 else paper}" stroke="{ink}" stroke-width="0.4"/>')
    for k in range(-7, 7):
        a, b = max(k * 10, m.LAT0), min(k * 10 + 10, m.LAT1)
        if a < b:
            for xx in (x0 - 7, x1):
                o.append(f'<rect x="{xx:.1f}" y="{xy(b, 0)[1]:.1f}" width="7" height="{xy(a, 0)[1] - xy(b, 0)[1]:.1f}" fill="{ink if k % 2 else paper}" stroke="{ink}" stroke-width="0.4"/>')
    for lon in m.GRAT_LONS:
        n = lon + 360 if lon <= -180 else lon
        o.append(f'<text x="{xy(0, lon)[0]:.1f}" y="{y0 - 19}" text-anchor="middle" font-size="12" fill="{ink}" font-family="{font}">{n}</text>')
    for lat in sorted(set(m.LAT_LINES) | {0}):
        o.append(f'<text x="{x0 - 18}" y="{xy(lat, 0)[1] + 4:.1f}" text-anchor="end" font-size="12" fill="{ink}" font-family="{font}">{lat}</text>')
    return "\n".join(o)


m.neatline_a4 = neatline
base_inset = m.draw_inset


def draw_inset(ins, rings, pls, st, *rest):
    """map_base's inset; on inset II the area of inset III is outlined."""
    s = base_inset(ins, rings, pls, st, *rest)
    if ins["num"] == "II":
        c = m.INSETS[2]; v = m.View(ins["lon0"], ins["lat1"], ins["s"], *ins["box"][:2], 0, 0); ink = st["ink"]
        (ax, ay), (bx, by) = v.xy(c["lat1"], c["lon0"]), v.xy(c["lat0"], c["lon1"])
        s += (f'<rect x="{ax:.1f}" y="{ay:.1f}" width="{bx - ax:.1f}" height="{by - ay:.1f}" fill="none" stroke="{ink}" stroke-width="0.8"/>'
              f'<rect x="{ax - 30:.1f}" y="{ay:.1f}" width="26" height="18" fill="{st["paper"]}" stroke="{ink}" stroke-width="0.6"/>'
              f'<text x="{ax - 17:.1f}" y="{ay + 14:.1f}" text-anchor="middle" font-size="14" font-family="{st["font"]}" fill="{ink}">III</text>')
    return s


if __name__ == "__main__":
    rings = m.raw_rings(sys.argv[1]); rings += [[(p[0] - 360, p[1]) for p in r] for r in rings]
    out = sys.argv[3]; m.FONT_DIR = sys.argv[4]
    pls = [dict(p, label=m.LABEL_FORMS.get(p["label"], p["label"]), lon=str(lon_(float(p["lon"])))) for p in m.places(sys.argv[2])]
    with open(f"{out}/D-map.tsv", "w", encoding="utf-8", newline="\n") as f:      # the key as text, for the EPUB
        f.write("kind\tkey\tname\tnote\n")
        for i, nm, yrs in m.VOYAGES:
            f.write(f"voyage\t{m.ROUTE_NO[i]} {m.A4_ROUTES[i][0]}\t{nm}\t{yrs}\n")
        for p in sorted(pls, key=lambda p: (int(p["first"].split(".")[1]), p["label"])):
            f.write(f"place\t{p['first']}\t{p['label'].replace(chr(10), ' ')}\t{p['modern']}{'?' if p['inferred'] == '1' else ''}\n")
    r = {}
    # Cebu's inset is marked in inset II, and the other ship's short course is drawn only there: too small for the main map
    routes, insets = m.ROUTES, m.INSETS
    m.ROUTES = routes[:5]; m.INSETS = [insets[0], dict(insets[1], places=["Tidōris", "Subum", "Mathānus"])]
    open(f"{out}/D-map-print.svg", "w", encoding="utf-8").write(m.book_type(m.build_a4(rings, pls, report=r, route_names="roundels")))
    m.ROUTES, m.INSETS = routes, insets; m.draw_inset = draw_inset
    open(f"{out}/D-map-print-key.svg", "w", encoding="utf-8").write(m.book_type(m.build_facing(rings, pls, report=r)))
    with open(f"{out}/D-report.txt", "w", encoding="utf-8") as f:
        for k, v in r.items():
            f.write(f"== {k} ==\n" + "\n".join(map(str, v)) + "\n")
