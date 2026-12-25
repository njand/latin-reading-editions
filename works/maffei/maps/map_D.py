"""Map D (book 8): Magellan's voyage of 1519-1522, on map_base.py's drawing.

python -I map_D.py LAND.geojson places-D.tsv OUTDIR FONTS

The frame runs from Sumatra (left) over the Pacific to Africa (right), so that the voyage out is one line westwards. The Indian Ocean is
left out, so that the map fills the page: only the Victoria's return crosses it (8.9), and close-up IV shows that crossing whole, with a
box "IV" where her line leaves the frame and where it comes in again. East longitudes above 30 are drawn as lon - 360. Mercator's
projection, so that the strait is large enough. Drawn: Magellan out (8.2-5), the ship that turned back in the strait (8.4), the two ships
from Cebu to the Moluccas (8.8), the Victoria home and the other ship out and back (8.9). The line between two places Maffei names is a
likely course, not his. The key gives his dates only (8.10): no year but 1519 is in the text."""

import html
import math
import pathlib
import re
import sys
import types


def Y(lat):
    """Mercator: the height of a parallel, in degrees of the equator."""
    return math.degrees(math.log(math.tan(math.pi / 4 + math.radians(lat) / 2)))


def lon_(lon):
    return lon - 360 if lon > 30 else lon


def ticks(ins, a, b):
    """The degrees marked on an inset's frame: every one, or every ins["tick"]."""
    t = ins.get("tick", 1)
    return range(math.ceil(ins[a] / t) * t, math.floor(ins[b]) + 1, t)


# map_base.py is read, not changed: these lines of it assume a plate carrée and a title in a right-hand corner
src = (pathlib.Path(__file__).resolve().parent / "map_base.py").read_text(encoding="utf-8")
for old, new, n in (
        ("M + (LAT1 - lat) * S", "M + (Y(LAT1) - Y(lat)) * S", 1),
        ("self.oy + (self.lat1 - lat) * self.s", "self.oy + (Y(self.lat1) - Y(lat)) * self.s", 1),
        ('(ins["lat1"] - ins["lat0"]) * ins["s"]', '(Y(ins["lat1"]) - Y(ins["lat0"])) * ins["s"]', 2),
        ("cx0 = M + W - cw - 12; cy0 = M + 14 if CART_TOP else M + H - ch - 14", "cx0, cy0 = CART_AT", 1),
        ('range(math.ceil(ins["lon0"]), math.floor(ins["lon1"]) + 1)', 'ticks(ins, "lon0", "lon1")', 1),
        ('range(math.ceil(ins["lat0"]), math.floor(ins["lat1"]) + 1)', 'ticks(ins, "lat0", "lat1")', 1),
        ('f"encl{num}", texture, 1.1)', 'f"encl{num}", texture, ins.get("coast", 1.1))', 1),
        ('"SINUS", "ARABICUS"))', '"SINUS", "ARABICUS", "INDICUS"))', 2)):
    assert src.count(old) == n, (old, src.count(old))
    src = src.replace(old, new)
assert "for lat in range(-40, 46, 10):" in src
src = src.replace("for lat in range(-40, 46, 10):", "for lat in LAT_LINES:")
m = types.ModuleType("map_base_D"); m.__file__ = str(pathlib.Path(__file__).resolve().parent / "map_base.py"); m.Y = Y; m.ticks = ticks; m.LAT_LINES = (-40, -20, 20, 40, 60); m.CART_AT = (0, 0)
exec(compile(src, "map_base.py", "exec"), m.__dict__)

WIDTH = m.W
m.LON0, m.LON1, m.LAT0, m.LAT1 = -266.0, 24.0, -61.0, 62.5
m.S = WIDTH / (m.LON1 - m.LON0); m.H = (Y(m.LAT1) - Y(m.LAT0)) * m.S
m.MAIN = m.View(m.LON0, m.LAT1, m.S, m.M, m.M, m.W, m.H)
m.GRAT_LONS = range(-240, 1, 30)
m.ENCLOSED = m.ENCLOSED + [[(x - 360, y) for x, y in P] for P in m.ENCLOSED]

SEVILLE, TIDORE, CEBU = (36.78, -6.45), (0.6833, -232.6), (10.24, -236.1)   # CEBU: the harbour, beside the island's mark
# the strait, read off the 1:10m coast: down the middle of the channel west of 71 W; east of it one lane for each way, side by side
STRAIT = [(-52.42, -68.25), (-52.4, -68.6), (-52.39, -69.0), (-52.36, -69.3), (-52.425, -69.5), (-52.51, -69.66), (-52.585, -69.79), (-52.62, -69.95),
          (-52.63, -70.1), (-52.665, -70.25), (-52.675, -70.36), (-52.73, -70.5), (-52.83, -70.58), (-52.92, -70.62), (-53.01, -70.73), (-53.17, -70.77),
          (-53.35, -70.79), (-53.52, -70.8), (-53.69, -70.85), (-53.774, -70.88), (-53.858, -70.98), (-53.935, -71.12), (-53.955, -71.25), (-53.904, -71.421),
          (-53.886, -71.563), (-53.858, -71.705), (-53.821, -71.847), (-53.783, -71.989), (-53.737, -72.131), (-53.653, -72.273), (-53.559, -72.494),
          (-53.522, -72.636), (-53.456, -72.778), (-53.4, -72.92), (-53.334, -73.062), (-53.268, -73.203), (-53.183, -73.33), (-53.098, -73.41),
          (-52.974, -73.661), (-52.965, -73.803), (-52.908, -73.945), (-52.822, -74.087), (-52.727, -74.371), (-52.65, -74.7)]
TURNED = [(-53.25, -70.62), (-53.09, -70.56), (-53.0, -70.53), (-52.9, -70.43), (-52.83, -70.43), (-52.765, -70.42), (-52.72, -70.3), (-52.71, -70.17), (-52.71, -70.03),
          (-52.7, -69.88), (-52.64, -69.71), (-52.545, -69.61), (-52.47, -69.47), (-52.43, -69.33), (-52.47, -69.1), (-52.49, -68.85), (-52.52, -68.5), (-52.5, -67.9)]
OUT = [SEVILLE, (35.4, -9.6), (32.7, -14.6), (29.2, -19.0), (24, -21.2), (17, -21.4), (9, -20.8), (0, -25), (-8, -33), (-16, -37.3), (-24, -42.6), (-34, -50.5), (-41, -60), (-45.5, -64.2), (-47.8, -65.2),
       (-49.4, -67.3), (-51.6, -67.9)]
PACIFIC = [(-50.5, -77.2), (-43, -79.5), (-34, -82.5), (-24, -91), (-16, -109), (-11.8, -132), (-6.0, -155), (2, -176), (9.0, -196), (12.3, -212), (11.9, -226), (10.75, -233.6)]
SURIGAO = [(10.35, -234.3), (10.0, -234.65), (9.9, -235.05), (10.06, -235.31), (10.25, -235.45), (10.32, -235.64), (10.26, -235.82), (10.21, -235.97), CEBU]
m.ROUTES = [
    ("Magaliānēs", "1519", "L8.2", "a", OUT + STRAIT + PACIFIC + SURIGAO),
    ("Alia nāvis", "", "L8.4", "b", TURNED + [(-52.0, -66.4), (-49, -61), (-40, -51), (-27, -36.5), (-12, -29), (3, -30),
        (17, -34), (28, -32.5), (35.0, -25.5), (37.7, -16), SEVILLE]),
    ("Reliquī", "", "L8.8", "c", [CEBU, (9.95, -236.27), (9.62, -236.37), (9.33, -236.22), (8.95, -236.4), (8.7, -237.4), (8.4, -239.4), (8.2, -240.45), (7.8, -240.95), (7.35, -240.8), (7.0, -240.0), (6.65, -239.2),
        (5.98, -238.41), (5.35, -237.2), (4.3, -234.9), (2.6, -233.3), TIDORE]),
    ("Victōria", "", "L8.9", "d", [TIDORE, (-0.6, -233.1), (-1.7, -233.2), (-2.45, -233.45), (-2.85, -234.2), (-3.8, -234.85), (-5.2, -235.0), (-6.6, -234.9), (-8.0, -234.7), (-8.7, -235.15), (-9.2, -236.2), (-10.2, -237.4),
        (-13, -241.5), (-24, -259), (-34, -280), (-39.5, -300), (-39.8, -318), (-37.6, -332), (-36.2, -340), (-34.6, -343.3), (-32, -346.5), (-22, -354)]),
    ("Victōria", "", "L8.9", "d", [(-39.0, 36), (-37.6, 28), (-36.2, 20), (-32, 13.5), (-22, 6), (-8, -6), (2, -14.2), (9, -20.0), (15.3, -23.7), (22, -25.6), (29, -23.4), (35, -15.5), SEVILLE]),
    ("Altera nāvis", "", "L8.9", "e", [TIDORE, (0.1, -233.2), (-0.9, -234.0), (-1.25, -234.7), (-0.7, -235.1), (0.0, -234.6), (0.55, -233.6), TIDORE]),
]
m.A4_ROUTES = {0: ("#9a2a1c", None, 0.0), 1: ("#c07f14", "9 3 1.8 3", 0.0), 2: ("#3a6b34", "5.5 3.5", 0.0), 3: ("#2b5878", "13 3.5 3 3.5 3 3.5", 0.0),
               4: ("#2b5878", "13 3.5 3 3.5 3 3.5", 0.0), 5: ("#6b3a6b", "3.2 2.6", 0.0)}
m.ROUTE_NO = {0: 1, 1: 2, 2: 3, 3: 4, 4: 4, 5: 5}
m.VOYAGES = [(0, "Magaliānēs", "Septembrī 1519"), (1, "Alia nāvis, ex eurīpō Hispalim", ""), (2, "Reliquī, duābus nāvibus", ""),
             (3, "Victōria, reditus", ""), (5, "Altera nāvis recurrit", "")]
SECTIONS = {0: "8.2–6", 1: "8.4", 2: "8.8", 3: "8.9", 5: "8.9"}     # where the text tells it
m.ROUNDELS = [(0, (-12, -132)), (1, (-14, -29.4)), (3, (-18, -250)), (4, (-15, 0))]
m.LAND_LEGS = {}; m.INLAND = None; m.CALLS = {}; m.END_BAR = {0, 1, 2, 4}
NARROW = {k: 0.3 for k in range(len(OUT) - 1, len(OUT) + len(STRAIT))}      # the strait's legs: the waypoints keep the course off the shores
P0 = len(OUT) + len(STRAIT); NARROW.update({k: 0.3 for k in range(P0, P0 + len(PACIFIC) + len(SURIGAO))}); NARROW[P0] = 3.5
m.CLOSE = {0: {"*": 3.5, **NARROW}, 1: {"*": 3.5, **{k: 0.3 for k in range(len(TURNED))}}, 2: 0.3, 3: 1.0, 4: {"*": 3.5, 7: 0.0, 8: 0.0}, 5: 0.3}
m.LABEL_FORMS = {"Bonæ Speī prōmunturium": "Bonæ Speī\nprōmunturium", "Sānctī Jūliānī flūmen": "Sānctī Jūliānī\nflūmen"}
m.INSETS = [
    dict(num="I", lon0=-75.5, lon1=-66.0, lat0=-54.73, lat1=-48.9, s=37.8, coast=0.75, at=(0, 0), numside=2, places=["Sānctī Jūliānī\nflūmen", "Eurīpus"]),
    dict(num="II", lon0=-247.0, lon1=-228.0, lat0=-8.0, lat1=13.0, s=16.9, coast=0.9, at=(0, 0), places=["Tidōris"]),
    dict(num="III", lon0=-237.4, lon1=-235.0, lat0=9.2, lat1=11.7, s=140.0, coast=0.95, at=(0, 0), places=["Subum", "Mathānus"]),
    dict(num="IV", lon0=-346.5, lon1=-228.0, lat0=-43.0, lat1=26.0, s=4.3, at=(0, 0), tick=10, places=["Bonæ Speī\nprōmunturium", "Tidōris"]),
]
m.SHOWN = {"III": "IIa", "IV": "III"}; m.RING = {"Tidōris"}   # III enlarges a part of II
m.INSET_NUMS = "I–III"; m.CHEV_INSETS = {"I", "II", "III", "IV"}
m.INSET_LANES = {"I": {0: (0.0, {"*": 4.5, **NARROW}), 1: (0.0, {"*": 4.5, **{k: 0.3 for k in range(len(TURNED))}})}, "II": {0: (0.0, {"*": 4.5, **NARROW}), 2: (0.0, 1.0), 3: (0.0, 2.0), 5: (0.0, 0.3)}, "III": {0: (0.0, 0.3), 2: (0.0, 3.0)}, "IV": {3: (0.0, 1.0)}}
m.INSET_ROUTE_W = {"I": 1.6, "II": 1.6, "III": 1.6, "IV": 1.6}
m.INSET_ROUNDELS = {"I": [(0, (-52.4, -75.0)), (1, (-52.2, -66.85))], "II": [(0, (11.6, -230.2)), (2, (8.3, -239.6)), (3, (-5.9, -235.0)), (5, (-0.7, -235.1))], "III": [(0, (10.32, -235.64)), (2, (9.36, -236.24))], "IV": [(3, (-34, -280))]}
m.A4_POS_INSET = {"I": {}, "II": {"Tidōris": (27.0, 4.5, "start")}, "III": {"Mathānus": (5.0, -17.0, "start")}, "IV": {"Bonæ Speī\nprōmunturium": (36.0, -4.0, "start"), "Tidōris": (-8.0, -10.0, "middle")}}
m.INSET_REGIONS = {"IV": [("ĀFRICA", 4, -334, 13, 2), ("INDIA", 21.5, -281, 11, 1), ("ŌCEANUS", -10, -289, 13, 3), ("INDICUS", -16, -289, 13, 3)]}
m.A4_POS = {"Hispalis": (3.0, 17.0, "start"), "Olisīpō": (-6.0, -6.0, "end")}; m.INSET_LEADERS = {"Tidōris", "Bonæ Speī\nprōmunturium"}; m.PINS = {"Tidōris", "Hispalis", "Hesperidēs", "Bonæ Speī\nprōmunturium"}; m.A4_LEADER = {"Hesperidēs": (30.0, 4.5, "start")}; m.BIG_POS = {}
m.NO_DOT = set(); m.AREA_NAMES = {"Canāriæ", "Molūcæ", "Eurīpus"}
m.AREAS_INSET = {"I": [("EURĪPUS", -53.95, -68.95, 10.5, 1.2, 0, True, (-53.8, -70.8))]}
m.AREAS = [("CANĀRIÆ", 27.3, -2.5, 9.5, 0.6, 0, False, None), ("MOLŪCÆ", 5.0, -216.5, 9.5, 0.6, 0, False, None)]
m.REGIONS = [("ASIA", 45, -250, 22, 7), ("ĀFRICA", 9.0, 12.5, 14, 1.8), ("EURŌPA", 49.5, 13, 10.5, 1), ("PERUĀNA TERRA", -7.5, -63.5, 8.5, 0.5),
             ("BRASĪLIA", -16, -53, 11.5, 1.2), ("ŌCEANUS", 36.5, -53.5, 13, 2.5), ("ATLANTICUS", 31.5, -53.5, 13, 2.5)]
m.A4_REGION_MOVE = {}; m.REGION_ROT_A4 = {}; m.REGION_SIZE = {}; m.SEA_LABELS = (); m.SEA_FIT = {}; m.GULFS = {}
m.TROPIC_AT = {"Tropicus Cancrī": -190, "Æquātor": -150, "Tropicus Capricornī": -170}
m.CART_AT = (-3000, -3000)     # no title on the map itself: band() sets it above
m.CART_TEXT = ("Liber Octāvus", "Magaliānis nāvigātiō", "ab Hispalī circum tōtum orbem")


def neatline(st):
    """The frame, with scales of ten degrees and longitudes counted from Greenwich both ways."""
    ink, paper, font = st["ink"], st["paper"], st["font"]; M, W, H, xy = m.M, m.W, m.H, m.xy
    x0, y0, x1, y1 = M, M, M + W, M + H
    o = [f'<rect x="{x0 - 14}" y="{y0 - 14}" width="{W + 28}" height="{H + 28:.1f}" fill="none" stroke="{ink}" stroke-width="1.6"/>',
         f'<rect x="{x0}" y="{y0}" width="{W}" height="{H:.1f}" fill="none" stroke="{ink}" stroke-width="0.8"/>']
    for k in range(-27, 3):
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
    for lat, x, anchor in (SEAM_L, x0, 0), (SEAM_R, x1, -26):     # where the Victoria's line goes on in close-up IV
        yy = xy(lat, 0)[1]
        o.append(f'<rect x="{x + anchor}" y="{yy:.1f}" width="26" height="18" fill="{paper}" stroke="{ink}" stroke-width="0.6"/>'
                 f'<text x="{x + anchor + 13}" y="{yy + 14:.1f}" text-anchor="middle" font-size="14" font-family="{font}" fill="{ink}">III</text>')
    return "\n".join(o)


SEAM_L, SEAM_R = -30.0, -44.0
m.neatline_a4 = neatline
base_inset = m.draw_inset


def draw_inset(ins, rings, pls, st, *rest):
    """map_base's inset; on inset II the area of inset III is outlined, and inset IV counts the Cape's longitude westwards."""
    if ins["num"] == "IV":
        pls = [dict(p, lon=str(float(p["lon"]) - 360)) if float(p["lon"]) > 0 else p for p in pls if p["label"] in ins["places"]]
        routes, m.ROUTES = m.ROUTES, [r if i == 3 else r[:4] + ([(70, 0), (71, 0)],) for i, r in enumerate(m.ROUTES)]     # only the Victoria
    s = base_inset(ins, rings, pls, st, *rest)
    if ins["num"] == "IV":
        m.ROUTES = routes
        s = re.sub(r'(font-family="[^"]*")( opacity="0.85">(?:ŌCEANUS|INDICUS)<)', r'\1 font-style="italic"\2', s)
    if ins["num"] == "II":
        c = m.INSETS[2]; v = m.View(ins["lon0"], ins["lat1"], ins["s"], *ins["box"][:2], 0, 0); ink = st["ink"]
        (ax, ay), (bx, by) = v.xy(c["lat1"], c["lon0"]), v.xy(c["lat0"], c["lon1"])
        s += (f'<rect x="{ax:.1f}" y="{ay:.1f}" width="{bx - ax:.1f}" height="{by - ay:.1f}" fill="none" stroke="{ink}" stroke-width="0.8"/>'
              f'<rect x="{ax - 30:.1f}" y="{ay:.1f}" width="26" height="18" fill="{st["paper"]}" stroke="{ink}" stroke-width="0.6"/>'
              f'<text x="{ax - 17:.1f}" y="{ay + 14:.1f}" text-anchor="middle" font-size="14" font-family="{st["font"]}" fill="{ink}">IIa</text>')
    return s


INSET_LAND = "ne_10m_land.geojson"     # the finer coast (land and minor islands), beside the 1:50m file: for close-ups I-III


def facing(rings, fine, pls, rep):
    """The facing page: close-ups I, II and IIa above; III and the index of places below."""
    st = m.A4; ink, soft, paper, font = st["key_ink"], st["key_soft"], st["paper"], st["font"]; defs, o = [], []; esc = html.escape
    by = {i["num"]: i for i in m.INSETS}; TW, TH = m.PAGE_W, m.PAGE_H

    def put(num, x, y):
        i = by[num]; w = (i["lon1"] - i["lon0"]) * i["s"]; h = (Y(i["lat1"]) - Y(i["lat0"])) * i["s"]
        i["box"] = (x, y, x + w, y + h); o.append(draw_inset(i, m.crop(rings if num == "IV" else fine, i, 60 / i["s"]), pls, st, False, False, defs, rep)); return x + w, y + h

    def head(x, y, t):
        o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="17" letter-spacing="3">{t}</text>')

    o.append(f'<g font-family="{font}" fill="{ink}">'); head(TOP["I"][0], 22, "PARTĒS AMPLIUS DĒPICTÆ"); o.append("</g>")
    for num, (x, y) in TOP.items():
        print(num, [round(t) for t in put(num, x, y)])
    o.append(f'<g font-family="{font}" fill="{ink}">')
    x, y = INDEX_AT; head(x, y, "INDEX LOCŌRUM")
    ordered = sorted(pls, key=lambda p: (int(p["first"].split(".")[1]), p["label"])); per = math.ceil(len(ordered) / 2)
    for k, p in enumerate(ordered):
        c, r = divmod(k, per); xx = x + (0, INDEX_COL)[c]; yy = y + 32 + r * 24
        o.append(f'<text x="{xx + 24}" y="{yy}" font-size="13.5" text-anchor="end" fill="{soft}">{p["first"][1:]}</text>'
                 f'<text x="{xx + 30}" y="{yy}" font-size="13.5"><tspan font-style="italic">{esc(p["label"].replace(chr(10), " "))}</tspan>'
                 f'<tspan fill="{soft}"> · {esc(p["modern"])}{"?" if p["inferred"] == "1" else ""}</tspan></text>')
    o.append("</g>")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {TW:.1f} {TH:.1f}" width="{TW * m.PT:.1f}pt" height="{TH * m.PT:.1f}pt"><defs>'
            + "\n".join(defs) + f'</defs><rect width="100%" height="100%" fill="{paper}"/>' + "\n".join(o) + "</svg>")


BAND = 141.0     # the map is this much less high than the other maps' frame: above it stand the title and the voyages


def band(svg):
    """The map page: the map moved down by BAND, and the title and the key of voyages above it, in the box all the maps have."""
    st = m.A4; ink, soft, paper, font = st["key_ink"], st["key_soft"], st["paper"], st["font"]; esc = html.escape; o = []
    x0, x1, y0, h = m.M - 14, m.M + m.W + 14, m.M - 14, BAND - 24; mx = x0 + 165
    o.append(f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{h}" fill="{paper}" stroke="{ink}" stroke-width="1.3"/>'
             f'<path d="M{x0 + 330},{y0 + 12}v{h - 24}" stroke="{ink}" stroke-width="0.6"/><g font-family="{font}" fill="{ink}" text-anchor="middle">')
    for t, dy, size, style in zip(m.CART_TEXT, (46, 72, 92), (25, 15.5, 14.5), ("normal", "italic", "italic")):
        o.append(f'<text x="{mx}" y="{y0 + dy}" font-size="{size}" font-style="{style}">{esc(t)}</text>')
    o.append(f'</g><g font-family="{font}" fill="{ink}"><text x="{x0 + 352}" y="{y0 + 25}" font-size="15" letter-spacing="2.5">ITINERA ADUMBRĀTA</text>')
    for k, (i, nm, when) in enumerate(m.VOYAGES):
        x = x0 + 352 + k // 3 * 345; yy = y0 + 50 + k % 3 * 26; col, dash, _ = m.A4_ROUTES[i]; da = ""
        if dash:      # a whole number of repeats and a closing dash, as in map_base's key
            pat = [float(t) for t in dash.split()]; per = sum(pat); n = min(range(1, 8), key=lambda q: abs(54 / (q * per + pat[0]) - 1))
            da = ' stroke-dasharray="' + " ".join(f"{t * 54 / (n * per + pat[0]):.3f}" for t in pat) + '"'
        o.append(f'<circle cx="{x + 9}" cy="{yy - 5}" r="9" fill="{paper}" stroke="{col}" stroke-width="1.6"/>'
                 f'<text x="{x + 9}" y="{yy - 0.4:.1f}" text-anchor="middle" font-size="13" font-weight="600" fill="{col}">{m.ROUTE_NO[i]}</text>'
                 f'<path d="M{x + 24},{yy - 5}h54" stroke="{col}" stroke-width="{m.ROUTE_W}"{da} fill="none"/>'
                 f'<text x="{x + 120}" y="{yy}" font-size="13.5" text-anchor="end" fill="{soft}">{SECTIONS[i]}</text>'
                 f'<text x="{x + 128}" y="{yy}" font-size="14.5"><tspan font-style="italic">{esc(nm)}</tspan><tspan fill="{soft}">{", " + when if when else ""}</tspan></text>')
    o.append("</g>")
    cut, end = svg.index("</defs>") + 7, svg.rindex("</svg>"); W1, H1 = m.W + 54, m.H + 54 + BAND
    return (re.sub(r'<svg[^>]*>', f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="8 8 {W1:.1f} {H1:.1f}" width="{W1 * m.PT:.1f}pt" height="{H1 * m.PT:.1f}pt">', svg[:cut], count=1)
            + f'<rect x="8" y="8" width="{W1:.1f}" height="{H1:.1f}" fill="{paper}"/><g transform="translate(0,{BAND})">{svg[cut:end]}</g>' + "".join(o) + "</svg>")


TOP = {"I": (12, 40), "II": (393, 40), "III": (736, 40), "IV": (12, 437)}
INDEX_AT, INDEX_COL = (556, 450), 262


if __name__ == "__main__":
    def world(path):
        r = m.raw_rings(path); return r + [[(p[0] - 360, p[1]) for p in q] for q in r]

    rings = world(sys.argv[1]); fine = world(pathlib.Path(sys.argv[1]).with_name(INSET_LAND))
    out = sys.argv[3]; m.FONT_DIR = sys.argv[4]
    pls = [dict(p, label=m.LABEL_FORMS.get(p["label"], p["label"]), lon=str(lon_(float(p["lon"])))) for p in m.places(sys.argv[2])]
    with open(f"{out}/D-map.tsv", "w", encoding="utf-8", newline="\n") as f:      # the key as text, for the EPUB
        f.write("kind\tkey\tname\tnote\n")
        for i, nm, yrs in m.VOYAGES:
            f.write(f"voyage\t{m.ROUTE_NO[i]} {m.A4_ROUTES[i][0]}\t{nm}\t{SECTIONS[i]}{", " + yrs if yrs else ""}\n")
        for p in sorted(pls, key=lambda p: (int(p["first"].split(".")[1]), p["label"])):
            f.write(f"place\t{p['first']}\t{p['label'].replace(chr(10), ' ')}\t{p['modern']}{'?' if p['inferred'] == '1' else ''}\n")
    r = {}
    # Cebu's inset is marked in inset II, and the other ship's short course is drawn only there: too small for the main map
    routes, insets = m.ROUTES, m.INSETS
    m.ROUTES = routes[:5]; m.INSETS = [insets[0], dict(insets[1], places=["Tidōris", "Subum", "Mathānus"])]
    open(f"{out}/D-map-print.svg", "w", encoding="utf-8").write(m.book_type(band(m.build_a4(rings, pls, report=r, route_names="roundels"))))
    m.ROUTES, m.INSETS = routes, insets
    open(f"{out}/D-map-print-key.svg", "w", encoding="utf-8").write(m.book_type(facing(rings, fine, pls, r)))
    with open(f"{out}/D-report.txt", "w", encoding="utf-8") as f:
        for k, v in r.items():
            f.write(f"== {k} ==\n" + "\n".join(map(str, v)) + "\n")
