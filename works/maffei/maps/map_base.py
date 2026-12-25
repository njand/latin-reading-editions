"""Map mockups for Maffei book 1: three styles from one set of data. Stdlib only.

python -I mock.py <land.geojson> <places.tsv> <outdir>
"""
import json, math, re, sys
import importlib.util
import pathlib
from xml.sax.saxutils import escape

_spec = importlib.util.spec_from_file_location("labels", pathlib.Path(__file__).resolve().parent / "labels.py")
labels = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(labels)

LON0, LON1, LAT0, LAT1 = -36.0, 92.0, -42.0, 46.0
S = 7.75                     # px per degree (plate carrée, as many 16th-century regional maps)
M = 44                       # margin outside the neatline
W = (LON1 - LON0) * S
PT = 0.4828
PAGE_W, PAGE_H = 1110.0, 781.0      # the facing page; in the proportion of the map page (1046 x 736)
H = (LAT1 - LAT0) * S


def xy(lat, lon):
    return M + (lon - LON0) * S, M + (LAT1 - lat) * S


# ---------- data ----------
def land_paths(path):
    d = json.load(open(path, encoding="utf-8"))
    out = []
    for f in d["features"]:
        g = f["geometry"]
        polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
        for poly in polys:
            for ring in poly:
                lons = [p[0] for p in ring]; lats = [p[1] for p in ring]
                if max(lons) < LON0 - 8 or min(lons) > LON1 + 8 or max(lats) < LAT0 - 8 or min(lats) > LAT1 + 8:
                    continue
                pts, last = [], None
                for lon, lat in ring:
                    x, y = xy(lat, lon)
                    if last and abs(x - last[0]) + abs(y - last[1]) < 1.3:
                        continue
                    pts.append((x, y)); last = (x, y)
                if len(pts) < 4:
                    continue
                out.append("M" + "L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + "Z")
    return " ".join(out)


def places(path):
    rows = [l.rstrip("\n").split("\t") for l in open(path, encoding="utf-8")]
    head = rows[0]
    return [dict(zip(head, r)) for r in rows[1:] if r and r[0]]


REGIONS = [  # label, lat, lon, size, letter-spacing
    ("ĀFRICA", 8, 20, 30, 14), ("ÆTHIOPIA", -12.9, 25.0, 17, 6.5), ("GUINĒA", 9.6, -0.5, 14, 5),
    ("CONGUM", -9.4, 20.8, 13, 4), ("ARABIA", 22, 45, 17, 8), ("INDIA", 22.2, 80.2, 17, 7),
    ("ÆGYPTUS", 25, 29.5, 12.5, 3), ("LŪSĪTĀNIA", 41.45, -17.0, 14, 4), ("PERSIS", 32, 56, 14, 5),
    ("SINUS ARABICUS", 19, 39.5, 9, 2), ("SINUS PERSICUS", 26.5, 52, 9, 2),
]
REGION_ROT = {"SINUS ARABICUS": -58, "SINUS PERSICUS": -35}

def bow(a, b, deg=2.0, n=3):
    """A10: interior points of a gentle bow from a to b (lat, lon), bulging deg degrees northward at the middle."""
    dla, dlo = b[0] - a[0], b[1] - a[1]; L = (dla * dla + dlo * dlo) ** 0.5
    nla, nlo = dlo / L, -dla / L          # a unit normal; flipped to point north
    if nla < 0:
        nla, nlo = -nla, -nlo
    out = []
    for k in range(1, n + 1):
        t = k / (n + 1); h = deg * 4 * t * (1 - t)
        out.append((a[0] + t * dla + h * nla, a[1] + t * dlo + h * nlo))
    return out


ROUTES = [  # name, years, first section, style, waypoints (lat, lon)
    ("Cānus, iter prīmum", "1482–1484", "L1.19", "a", [(38.7, -9.4), (28.5, -15), (15, -18.5), (6, -14.5), (2.5, 2), (-1, 8.5), (-6.1, 12.1)]),
    ("Diazius", "1487–1488", "L1.44", "b", [(38.7, -9.4), (28.5, -15.5), (14.5, -18.8), (5, -15.5), (1, 0), (-2.4, 5.2), (-6.8, 8.2), (-12, 9.1), (-17, 9.7), (-28, 13.8), (-34.5, 16.6), (-36.6, 19.2), (-35.9, 21.2), (-35.1, 22.3), (-34.5, 24.2), (-33.8333, 25.8333)]),
    ("Gamma, iter", "1497–1498", "L1.56", "c", [(38.7, -9.4), (28.6, -16.3), (15.5, -23.2), (5, -25.5), (-6, -27.5), (-15, -26.5), (-23, -20), (-29.5, -10), (-33.3, 3), (-36.4, 12), (-37.9, 17), (-37.2, 19.8), (-35.4, 21.1), (-34.3, 22.13), (-34.9, 23.5), (-35.0, 25.8), (-34.1, 28.2), (-32.1, 30.5), (-29.8, 31.8), (-27.2, 33.7), (-24.3, 36.0), (-18.3, 37.4), (-15, 41.2), (-4.1, 40.1), (-3.3, 40.6), (-1.9, 41.2), (-0.9, 42.4), (-0.2, 44.0)] + bow((-0.2, 44.0), (11.25, 75.4)) + [(11.25, 75.4)]),
    ("Gamma, reditus", "1498–1499", "L1.75", "d", [(11.25, 75.4), (14.7, 73.7)] + bow((14.7, 73.7), (2.1, 46.2)) + [(2.1, 46.2), (-3.4, 41.0), (-6.3, 40.4), (-15.3, 41.5), (-27, 36.0), (-30.8, 33.8), (-33.8, 31.6), (-36.0, 28.6), (-36.6, 25.8), (-35.9, 23.6), (-34.6, 22.13), (-35.1, 21.0), (-35.6, 19.6), (-35.3, 17.6), (-32.5, 13), (-24, 7), (-15, 0.8), (-6, -6.6), (2, -14.6), (9, -21), (15.2, -24.2), (24.5, -22.6), (32, -24.8), (36.0, -26.3), (37.8, -26.7), (38.55, -25.7), (38.6, -23.5), (38.4, -13), (38.7, -9.4)]),
    ("Covillānius et Paiva", "1487–1491", "L1.48", "e", [(38.7, -9.4), (36.3, -6), (35.9, -5.4), (37.3, 2), (37.5, 10), (36, 18), (34, 26), (31.3, 29.9), (30.0, 31.2), (28.4, 33.4), (24, 36.4), (17, 40.6), (12.6, 43.4), (12.7, 45.0)]),
    ("Covillānius", "", "L1.49", "e", [(12.7, 45.0), (13.6, 55)] + bow((13.6, 55), (11.9, 75.2)) + [(11.9, 75.2), (11.25, 75.6), (11.6, 74.9), (13.2, 73.95), (15.5, 73.6)] + bow((15.5, 73.6), (-9.0, 48.3)) + [(-9.0, 48.3), (-13.0, 46.2), (-16.4, 42.8), (-18.9, 38.8), (-20.15, 34.75), (-18.7, 37.6), (-15.6, 41.75), (-10.5, 42.7), (-4.0, 43.6), (1.5, 48.2), (7.0, 51.3), (11.0, 52.2), (12.35, 51.3), (12.25, 48.0), (12.7, 45.1)]),
    # second voyage (L1.20-21): from Lisbon again, to the Congo, and on to the farther of his two columns (Cape Cross)
    ("Cānus, iter alterum", "1484–1486", "L1.20", "a", [(38.7, -9.4), (28.5, -15), (15, -18.5), (6, -14.5), (2.0, 1.0), (0.4, 4.2), (-1.4, 6.5), (-3.1, 8.4), (-4.8, 10.4), (-6.1, 12.1), (-9.0, 12.2), (-13.4, 11.6), (-17, 10.9), (-19.6, 11.9), (-21.7728, 13.9508)]),
]


# ---------- drawing helpers ----------
def poly(pts):
    return "M" + "L".join("%.1f,%.1f" % xy(*p) for p in pts)


def smooth(pts):
    """Catmull-Rom through the waypoints, as a cubic path."""
    P = [xy(*p) for p in pts]
    d = "M%.1f,%.1f" % P[0]
    for i in range(len(P) - 1):
        p0 = P[i - 1] if i else P[i]; p1 = P[i]; p2 = P[i + 1]; p3 = P[i + 2] if i + 2 < len(P) else P[i + 1]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += " C%.1f,%.1f %.1f,%.1f %.1f,%.1f" % (c1 + c2 + p2)
    return d


def ship(x, y, ang, ink, fill, k=1.0):
    """A small carrack, drawn in ink: hull, three masts, square sails."""
    flip = -1 if math.cos(math.radians(ang)) < 0 else 1
    return f'''<g transform="translate({x:.1f},{y:.1f}) scale({k * flip},{k})" stroke="{ink}" stroke-width="0.9" fill="{fill}" stroke-linejoin="round">
<path d="M-15,2 Q-13,9 -5,10 L9,10 Q15,8 17,1 L11,3 L-11,3 Z"/>
<path d="M-15,2 L-17,-2 L-11,3" fill="none"/>
<line x1="-6" y1="3" x2="-6" y2="-14"/><line x1="3" y1="3" x2="3" y2="-19"/><line x1="11" y1="3" x2="11" y2="-10"/>
<path d="M-11,-12 Q-6,-8 -1,-12 L-1,-3 Q-6,0 -11,-3 Z"/>
<path d="M-3,-17 Q3,-12 9,-17 L9,-6 Q3,-2 -3,-6 Z"/>
<path d="M11,-9 L16,-1 L11,-1 Z"/>
<path d="M3,-19 L3,-24 L8,-22 Z" fill="{ink}"/>
<path d="M-12,8 q3,2 6,0 t6,0 t6,0 t6,0" fill="none" stroke-width="0.6"/>
</g>'''


def rose(cx, cy, r, ink, fill, accent, n_lines, line_col, line_op, extent):
    out = []
    # rhumb lines: 32 directions, out to the frame
    for i in range(n_lines):
        a = math.radians(i * 360 / n_lines)
        col = line_col[i % len(line_col)] if isinstance(line_col, list) else line_col
        out.append(f'<line x1="{cx:.1f}" y1="{cy:.1f}" x2="{cx + extent * math.sin(a):.1f}" y2="{cy - extent * math.cos(a):.1f}" stroke="{col}" stroke-width="0.6" opacity="{line_op}"/>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{r * 1.08:.1f}" fill="{fill}" stroke="{ink}" stroke-width="0.9"/>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{r * 0.98:.1f}" fill="none" stroke="{ink}" stroke-width="0.5"/>')
    for i in range(32):  # ticks
        a = math.radians(i * 360 / 32); t = r * (0.9 if i % 4 else 0.84)
        out.append(f'<line x1="{cx + t * math.sin(a):.1f}" y1="{cy - t * math.cos(a):.1f}" x2="{cx + r * 0.98 * math.sin(a):.1f}" y2="{cy - r * 0.98 * math.cos(a):.1f}" stroke="{ink}" stroke-width="0.5"/>')
    for i, (L, w) in enumerate([(0.55, 0.07)] * 8 + [(0.9, 0.12)] * 4):  # 8 minor then 4 major points
        ang = (i * 45 + 22.5) if i < 8 else (i - 8) * 90
        if i < 8 and (i % 2):
            ang = i * 45 + 22.5
        if i < 8:
            ang = 45 * i + 0 if i % 2 == 0 else 45 * i
            ang = 45 + 90 * (i // 2) if i < 4 else ang
        a = math.radians(ang); b = math.radians(ang + 90)
        tip = (cx + r * L * math.sin(a), cy - r * L * math.cos(a))
        s1 = (cx + r * w * math.sin(b), cy - r * w * math.cos(b))
        s2 = (cx - r * w * math.sin(b), cy + r * w * math.cos(b))
        out.append(f'<path d="M{cx},{cy} L{s1[0]:.1f},{s1[1]:.1f} L{tip[0]:.1f},{tip[1]:.1f} Z" fill="{ink}" stroke="{ink}" stroke-width="0.5"/>')
        out.append(f'<path d="M{cx},{cy} L{s2[0]:.1f},{s2[1]:.1f} L{tip[0]:.1f},{tip[1]:.1f} Z" fill="{fill}" stroke="{ink}" stroke-width="0.5"/>')
    # the north point: a fleur-de-lis-like flourish
    out.append(f'<path d="M{cx},{cy - r * 0.9} q-5,-6 0,-13 q5,7 0,13 M{cx - 6},{cy - r * 0.95} q6,2 6,-6 q0,8 6,6" fill="{accent}" stroke="{ink}" stroke-width="0.6"/>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{r * 0.06:.1f}" fill="{fill}" stroke="{ink}" stroke-width="0.6"/>')
    return "\n".join(out)


def finehills(ink, fill):
    """The Western Ghats as small pointed hills, shaded by a few strokes on the east side."""
    out = []
    for i in range(14):
        lat = 20.4 - i * 0.92; lon = 73.75 + i * 0.27
        x, y = xy(lat, lon); x += 7 + (3 if i % 2 else 0)
        out.append(f'<path d="M{x - 3.2:.1f},{y:.1f} L{x - 0.4:.1f},{y - 6.5:.1f} L{x + 3.4:.1f},{y:.1f}" fill="none" stroke="{ink}" stroke-width="0.55" stroke-linejoin="round"/>')
        for j in range(3):
            out.append(f'<line x1="{x + 0.3 + j * 0.9:.1f}" y1="{y - 5 + j * 1.6:.1f}" x2="{x + 0.6 + j * 0.9:.1f}" y2="{y - 0.6:.1f}" stroke="{ink}" stroke-width="0.35"/>')
    return "\n".join(out)


def molehills(ink, fill):
    """The Western Ghats (Gatēs, L1.64), drawn as a row of hills in profile."""
    out = []
    for i in range(9):
        lat = 20.2 - i * 1.4; lon = 73.6 + i * 0.45
        x, y = xy(lat, lon); x += 6
        out.append(f'<path d="M{x - 7:.1f},{y:.1f} Q{x - 2:.1f},{y - 11:.1f} {x:.1f},{y - 10:.1f} Q{x + 2:.1f},{y - 11:.1f} {x + 7:.1f},{y:.1f}" fill="{fill}" stroke="{ink}" stroke-width="0.8"/>')
        for j in range(3):
            out.append(f'<line x1="{x + 1 + j * 1.7:.1f}" y1="{y - 8 + j * 2.5:.1f}" x2="{x + 1.5 + j * 1.7:.1f}" y2="{y - 1:.1f}" stroke="{ink}" stroke-width="0.5"/>')
    return "\n".join(out)


def neatline(st):
    ink = st["ink"]; out = []
    x0, y0, x1, y1 = M, M, M + W, M + H
    out.append(f'<rect x="{x0 - 14}" y="{y0 - 14}" width="{W + 28}" height="{H + 28}" fill="none" stroke="{ink}" stroke-width="1.6"/>')
    out.append(f'<rect x="{x0}" y="{y0}" width="{W}" height="{H}" fill="none" stroke="{ink}" stroke-width="0.8"/>')
    if st["bars"]:  # the alternating degree bar of period maps, one cell per 2 degrees
        for lon in range(int(LON0), int(LON1), 2):
            x = xy(0, lon)[0]
            fill = ink if (lon // 2) % 2 else st["paper"]
            for yy in (y0 - 7, y1):
                out.append(f'<rect x="{x:.1f}" y="{yy:.1f}" width="{2 * S}" height="7" fill="{fill}" stroke="{ink}" stroke-width="0.4"/>')
        for lat in range(int(LAT0), int(LAT1), 2):
            y = xy(lat + 2, 0)[1]
            fill = ink if (lat // 2) % 2 else st["paper"]
            for xx in (x0 - 7, x1):
                out.append(f'<rect x="{xx:.1f}" y="{y:.1f}" width="7" height="{2 * S}" fill="{fill}" stroke="{ink}" stroke-width="0.4"/>')
    for lon in GRAT_LONS:
        x = xy(0, lon)[0]
        out.append(f'<text x="{x:.1f}" y="{y0 - 18}" text-anchor="middle" font-size="10" fill="{ink}" font-family="{st["font"]}">{lon + 0 if lon >= 0 else lon}</text>')
    for lat in range(-40, 46, 10):
        y = xy(lat, 0)[1]
        out.append(f'<text x="{x0 - 18}" y="{y + 3:.1f}" text-anchor="end" font-size="10" fill="{ink}" font-family="{st["font"]}">{lat}</text>')
    return "\n".join(out)


def graticule(st):
    out = []
    for lon in GRAT_LONS:
        out.append(f'<path d="{poly([(LAT0, lon), (LAT1, lon)])}" stroke="{st["grat"]}" stroke-width="0.5" fill="none"/>')
    for lat in range(-40, 46, 10):
        out.append(f'<path d="{poly([(lat, LON0), (lat, LON1)])}" stroke="{st["grat"]}" stroke-width="0.5" fill="none"/>')
    for lat, nm in ((23.44, "Tropicus Cancrī"), (0, "Æquātor"), (-23.44, "Tropicus Capricornī")):
        out.append(f'<path d="{poly([(lat, LON0), (lat, LON1)])}" stroke="{st["ink"]}" stroke-width="{st["tropic_w"]}" stroke-dasharray="{st["tropic_dash"]}" fill="none" opacity="0.7"/>')
        x, y = xy(lat, LON0 + 1)
        out.append(f'<text x="{x:.1f}" y="{y - 4:.1f}" font-size="10" font-style="italic" fill="{st["ink"]}" font-family="{st["font"]}">{nm}</text>')
    return "\n".join(out)


# ---------- the styles ----------
STYLES = {
    "a-ortelius": dict(
        name="A · after Ortelius", paper="#efe2c3", ink="#4b311c", land="#e7d09c", grat="#b89d73",
        waterlines=[(20, 0.10), (14, 0.16), (9, 0.24), (5, 0.38), (2.2, 0.6)], coast_w=1.1,
        font="'EB Garamond','Garamond','Palatino Linotype','Book Antiqua',Georgia,serif",
        label_style="italic", region_col="#6b4a2a", red=None, bars=True, tropic_w=0.8, tropic_dash="5 3",
        route_cols=["#7a2e1a", "#7a2e1a", "#7a2e1a", "#7a2e1a", "#3d4d2a", "#3d4d2a"], route_w=1.4,
        rose=dict(n=32, col="#4b311c", op=0.18), ships=True, hills=True, place_fill="#f3e6c8",
        background_wash=True),
    "a2-ortelius-light": dict(
        name="A2 · after Ortelius, quieter", paper="#f1e6cb", ink="#4b311c", land="#e9d6aa", grat="#c9b38e",
        waterlines=[(8, 0.10), (4, 0.20), (1.6, 0.42)], coast_w=1.0,
        font="'EB Garamond','Garamond','Palatino Linotype','Book Antiqua',Georgia,serif",
        label_style="italic", region_col="#7a5a3a", red=None, bars=True, tropic_w=0.6, tropic_dash="5 3",
        route_cols=["#7a2e1a", "#7a2e1a", "#7a2e1a", "#7a2e1a", "#3d4d2a", "#3d4d2a"], route_w=1.3,
        rose=dict(n=16, col="#4b311c", op=0.07), ships=True, hills="fine", place_fill="#f3e6c8",
        background_wash=False, one_rose=True, ship_list=[(-26, -2, 120)], cart_scale=0.72),
    "a3-ortelius-plain": dict(
        name="A3 · after Ortelius, clearer", paper="#f2e8cf", ink="#3a2614", land="#eadab0", grat="#cdb994",
        waterlines=[(7, 0.10), (3.5, 0.20), (1.4, 0.40)], coast_w=1.0,
        font="'EB Garamond','Garamond','Palatino Linotype','Book Antiqua',Georgia,serif",
        label_style="italic", region_col="#5e4026", red=None, bars=True, tropic_w=0.6, tropic_dash="5 3",
        route_cols=["#b07a12", "#3f6e3a", "#9a2a1c", "#9a2a1c", "#2f5d7c", "#2f5d7c"], route_w=1.9,
        route_dash={"a": "7 4", "b": "2 3", "c": "9 3 2 3", "d": "2 5", "e": "12 4"},
        rose=dict(n=16, col="#3a2614", op=0.06), ships=False, hills=False, place_fill="#f3e6c8",
        background_wash=False, one_rose=True, cart_scale=0.72, label_size=14.5, halo=4,
        route_labels=True),
    "b-portolan": dict(
        name="B · after the portolan charts", paper="#f2e7cf", ink="#2e2218", land="#f2e7cf", grat=None,
        waterlines=[], coast_w=1.3, inner_wash="#c9b27a",
        font="'EB Garamond','Garamond','Palatino Linotype','Book Antiqua',Georgia,serif",
        label_style="italic", region_col="#2e2218", red="#a3261b", bars=False, tropic_w=0.8, tropic_dash="1 3",
        route_cols=["#2e2218"] * 4 + ["#55622f"] * 2, route_w=1.3,
        rose=dict(n=32, col=["#2e2218", "#2e2218", "#a3261b", "#a3261b", "#3f6b3a", "#3f6b3a", "#3f6b3a", "#3f6b3a"], op=0.35),
        ships=True, hills=False, place_fill="#f2e7cf", background_wash=False),
    "c-plain": dict(
        name="C · plain", paper="#f8f5ee", ink="#3a3a38", land="#e6e2d6", grat="#d7d3c8",
        waterlines=[(3, 0.25)], coast_w=0.8,
        font="'Palatino Linotype','Book Antiqua',Georgia,serif",
        label_style="normal", region_col="#8a857a", red=None, bars=False, tropic_w=0.6, tropic_dash="4 3",
        route_cols=["#9a5b2a", "#6b6f2d", "#2d5f8a", "#2d5f8a", "#8a3d5f", "#8a3d5f"], route_w=1.6,
        rose=None, ships=False, hills=False, place_fill="#f8f5ee", background_wash=False),
}


def render(style_key, land, pls):
    st = STYLES[style_key]
    ink, paper, font = st["ink"], st["paper"], st["font"]
    key_h = 420
    TW, TH = W + 2 * M, H + 2 * M + key_h
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {TW:.0f} {TH:.0f}" width="{TW:.0f}" height="{TH:.0f}">']
    o.append(f'<defs><clipPath id="frame"><rect x="{M}" y="{M}" width="{W}" height="{H}"/></clipPath>')
    if st["background_wash"]:
        o.append(f'<radialGradient id="wash" cx="50%" cy="45%" r="75%"><stop offset="0" stop-color="{paper}"/><stop offset="1" stop-color="#e3d1a8"/></radialGradient>')
    o.append('</defs>')
    o.append(f'<rect width="100%" height="100%" fill="{paper}"/>')
    if st["background_wash"]:
        o.append(f'<rect x="{M}" y="{M}" width="{W}" height="{H}" fill="url(#wash)"/>')
    o.append('<g clip-path="url(#frame)">')
    if st["grat"]:
        o.append(graticule(st))
    # water lines: the coast drawn several times, widest first, each overpainted in paper
    for w, op in st["waterlines"]:
        o.append(f'<path d="{land}" fill="none" stroke="{ink}" stroke-width="{2 * w + 0.9}" opacity="{op}" stroke-linejoin="round"/>')
        o.append(f'<path d="{land}" fill="none" stroke="{paper if not st["background_wash"] else "#ecdcb8"}" stroke-width="{2 * w}" stroke-linejoin="round"/>')
    if st.get("inner_wash"):  # the portolan's coloured band just inside the coast
        o.append(f'<path d="{land}" fill="{paper}" stroke="{st["inner_wash"]}" stroke-width="7" stroke-linejoin="round" opacity="0.7"/>')
    o.append(f'<path d="{land}" fill="{st["land"]}" stroke="none" fill-rule="evenodd"/>')
    if st.get("inner_wash"):
        o.append(f'<path d="{land}" fill="none" stroke="{st["inner_wash"]}" stroke-width="5" opacity="0.55" stroke-linejoin="round" clip-path="url(#frame)"/>')
    if st["rose"]:
        cx, cy = xy(-30, 63)
        o.append(rose(cx, cy, 46, ink, paper, st["red"] or "#9b6a2f", st["rose"]["n"], st["rose"]["col"], st["rose"]["op"], 1800))
        cx2, cy2 = xy(25, -26)
        if not st.get("one_rose"): o.append(rose(cx2, cy2, 26, ink, paper, st["red"] or "#9b6a2f", st["rose"]["n"], st["rose"]["col"], st["rose"]["op"] * 0.7, 1800))
        o.append(f'<path d="{land}" fill="{st["land"]}" stroke="none" opacity="0.92"/>')  # rhumbs stay at sea
    o.append(f'<path d="{land}" fill="none" stroke="{ink}" stroke-width="{st["coast_w"]}" stroke-linejoin="round"/>')
    if st["hills"] == "fine":
        o.append(finehills(ink, st["land"]))
    elif st["hills"]:
        o.append(molehills(ink, st["land"]))
    # regions
    for lab, lat, lon, size, sp in REGIONS:
        x, y = xy(lat, lon)
        rot = REGION_ROT.get(lab)
        tr = f' transform="rotate({rot} {x:.1f} {y:.1f})"' if rot else ""
        sea = lab.startswith(("ŌCEANUS", "ATLANTICUS", "MARE", "SINUS", "ARABICUS"))
        o.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="middle" font-size="{size}" letter-spacing="{sp}" fill="{st["region_col"]}" font-family="{font}" font-style="{"italic" if sea and st["label_style"] == "italic" else "normal"}" opacity="0.85"{tr}>{lab}</text>')
    # routes
    dash = st.get("route_dash", {"a": "2 4", "b": "2 4", "c": "2 4", "d": "1 4", "e": "6 3 1 3"})
    for i, (nm, yrs, sec, s, pts) in enumerate(ROUTES):
        col = st["route_cols"][i]
        o.append(f'<path d="{smooth(pts)}" fill="none" stroke="{col}" stroke-width="{st["route_w"]}" stroke-dasharray="{dash[s]}" stroke-linecap="round" opacity="0.9"/>')
    if st.get("route_labels"):
        for (nm, lat, lon, rot, i) in (("Cānus 1482", 0.5, 3.5, -38, 0), ("Diazius 1487", -21, 9.6, 72, 1),
                                      ("Gamma 1497", -21, -29.2, 78, 2), ("Gamma, reditus 1499", -25.2, 5.5, -40, 3),
                                      ("Covillānius 1487", 36.9, 13.5, -8, 4)):
            x, y = xy(lat, lon)
            o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="12.5" font-style="italic" fill="{st["route_cols"][i]}" font-family="{font}" transform="rotate({rot} {x:.1f} {y:.1f})" stroke="{paper}" stroke-width="3.5" paint-order="stroke">{nm}</text>')
    if st["ships"]:
        for lat, lon, ang in st.get("ship_list", ((-10, -26.5, 200), (6, 63, 20), (-26, -2, 120))):
            x, y = xy(lat, lon)
            o.append(ship(x, y, ang, ink, st["land"], 1.05))
    o.append('</g>')
    # places
    for p in pls:
        lat, lon = float(p["lat"]), float(p["lon"]); x, y = xy(lat, lon)
        inferred = p["inferred"] == "1"
        big = p["kind"] in ("isles",) and p["label"] in ("Madagascar", "Ceilānum")
        if not big:
            if p["kind"] == "town":
                o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.8" fill="{paper if inferred else ink}" stroke="{ink}" stroke-width="1"/>')
                if style_key != "c-plain" and not inferred:
                    o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.6" fill="none" stroke="{ink}" stroke-width="0.6"/>')
            else:
                o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.3" fill="{paper if inferred else (st["red"] or ink)}" stroke="{ink}" stroke-width="0.9"/>')
        dx, dy = float(p["dx"]), float(p["dy"])
        anchor = "end" if dx < 0 else ("middle" if dx == 0 else "start")
        col = st["red"] if (st["red"] and p["kind"] in ("town",) and p["label"] in ("Olisīpō", "Cālecūtum", "Mosambīcum", "Melinde", "Quiloa", "Sofāla", "Alexandrīa", "Adenum", "Gōa", "Septa")) else ink
        size = (st.get("label_size", 12.5) + 2.5) if big else st.get("label_size", 12.5)
        lab = escape(p["label"] + ("?" if inferred else ""))
        o.append(f'<text x="{x + dx:.1f}" y="{y + dy:.1f}" text-anchor="{anchor}" font-size="{size}" font-style="{st["label_style"]}" fill="{col}" font-family="{font}" stroke="{st["land"] if style_key != "b-portolan" else paper}" stroke-width="{st.get("halo", 3)}" paint-order="stroke" stroke-linejoin="round">{lab}</text>')
    o.append(neatline(st))
    # cartouche
    cx, cy = xy(40.5, 64)
    k = st.get("cart_scale", 1)
    o.append(f'<g font-family="{font}" fill="{ink}" text-anchor="middle" transform="translate({cx * (1 - k) + (170 * (1 - k)):.1f},{cy * (1 - k) - 44 * (1 - k):.1f}) scale({k})">')
    if style_key in ("a-ortelius", "a2-ortelius-light"):
        o.append(f'<path d="M{cx - 170},{cy - 44} h340 q14,0 14,14 v58 q0,14 -14,14 h-340 q-14,0 -14,-14 v-58 q0,-14 14,-14 Z" fill="{paper}" stroke="{ink}" stroke-width="1.4"/>')
        o.append(f'<path d="M{cx - 162},{cy - 37} h324 q9,0 9,9 v54 q0,9 -9,9 h-324 q-9,0 -9,-9 v-54 q0,-9 9,-9 Z" fill="none" stroke="{ink}" stroke-width="0.6"/>')
        for sx in (-1, 1):  # scrolls at the ends
            o.append(f'<path d="M{cx + sx * 184},{cy - 30} q{sx * 22},-6 {sx * 18},14 q{-sx * 4},16 {-sx * 18},8 q{sx * 10},-4 {sx * 6},-12" fill="none" stroke="{ink}" stroke-width="1"/>')
    elif style_key == "b-portolan":
        o.append(f'<rect x="{cx - 170}" y="{cy - 44}" width="340" height="86" fill="{paper}" stroke="{st["red"]}" stroke-width="1.2"/>')
    else:
        o.append(f'<rect x="{cx - 170}" y="{cy - 44}" width="340" height="86" fill="{paper}" stroke="{ink}" stroke-width="0.6"/>')
    o.append(f'<text x="{cx}" y="{cy - 12}" font-size="22" letter-spacing="4">LIBER PRĪMUS</text>')
    o.append(f'<text x="{cx}" y="{cy + 12}" font-size="14" font-style="italic">Lūsītānōrum nāvigātiōnēs</text>')
    o.append(f'<text x="{cx}" y="{cy + 30}" font-size="12" font-style="italic">ā Septā captā ad Gammæ reditum</text>')
    o.append('</g>')
    # ---- the key, below the map ----
    ky = M + H + 2 * M - 6
    o.append(f'<g font-family="{font}" fill="{ink}">')
    o.append(f'<text x="{M}" y="{ky}" font-size="15" letter-spacing="3">INDEX LOCŌRUM</text>')
    o.append(f'<text x="{M + 190}" y="{ky}" font-size="11.5" font-style="italic">Latin name, as on the map · modern name · section where Maffei first names it. '
             f'A name with “?” and a hollow mark is an identification inferred, not stated by a source.</text>')
    ordered = sorted(pls, key=lambda p: (int(p["first"].split(".")[1]), p["label"]))
    cols, per = 4, math.ceil(len(ordered) / 4)
    cw = (W) / cols
    for i, p in enumerate(ordered):
        c, r = divmod(i, per)
        x = M + c * cw; y = ky + 24 + r * 17.5
        q = "?" if p["inferred"] == "1" else ""
        o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="12"><tspan font-style="italic">{escape(p["label"])}{q}</tspan>'
                 f'<tspan fill="{st["region_col"]}"> · {escape(p["modern"])}</tspan><tspan x="{x + cw - 18:.1f}" text-anchor="end" font-size="11">{p["first"]}</tspan></text>')
    # route legend
    ry = ky + 24 + per * 17.5 + 22
    o.append(f'<text x="{M}" y="{ry}" font-size="13" letter-spacing="2">ITINERA</text>')
    o.append(f'<text x="{M + 90}" y="{ry}" font-size="11.5" font-style="italic">Routes are drawn schematically between the places Maffei names; their open-sea courses are not known and are shown dotted.</text>')
    for i, (nm, yrs, sec, s, pts) in enumerate(r for r in ROUTES if r[0] != "Covillānius"):
        x = M + (i % 3) * (W / 3); y = ry + 22 + (i // 3) * 20
        col = st["route_cols"][i]
        o.append(f'<path d="M{x:.1f},{y - 4} h38" stroke="{col}" stroke-width="{st["route_w"]}" stroke-dasharray="{dash[s]}" stroke-linecap="round"/>')
        o.append(f'<text x="{x + 46:.1f}" y="{y:.1f}" font-size="12"><tspan font-style="italic">{escape(nm)}</tspan> {yrs} · {sec}</text>')
    o.append(f'<text x="{M}" y="{TH - 14}" font-size="10" fill="{st["region_col"]}">Mockup, style {escape(st["name"])}. Coast: Natural Earth 1:50m (public domain). Places: Wikipedia/Wikidata coordinates. Latin label forms provisional.</text>')
    o.append('</g></svg>')
    return "\n".join(o)

# =====================================================================================
# A4: A3's look, with two insets, offset routes, dash patterns that work in grey,
# one kind of place mark, labels placed by a collision check, and a larger key.
# =====================================================================================

A4 = dict(
    name="A6, plain", paper="#ffffff", ink="#262626", land="#e9e6df", grat="#d4d4d4",
    font="'EB Garamond','Garamond','Palatino Linotype','Book Antiqua',Georgia,serif",
    region_col="#666666", key_ink="#111111", key_soft="#444444",
    label_size=14.5, label_stroke=0.12, halo=2.6,  # Sitka italic is heavier than Palatino: less stroke
    waterlines=[],
)

# Five routes: colour, dash (butt caps), offset in px (+ = left of the direction of travel).
# Gama out is solid: the voyage the book ends with. Covilhã's overland stretches are dots.
A4_ROUTES = {  # index into ROUTES -> (colour, dash, offset)
    0: ("#8a5606", "15 5", 6.8),            # Cānus, first voyage: long dash
    6: ("#c07f14", "9 3 1.8 3", 3.4),       # Cānus, second voyage: lighter, dash and dot
    1: ("#3a6b34", "5.5 3.5", 0.0),         # Diazius: short dash
    2: ("#9a2a1c", None, -3.4),             # Gamma, iter: solid
    3: ("#c8553a", "10.5 3.5", -3.4),            # Gamma, reditus: Gama's red, lighter, dashed (A10)
    4: ("#2b5878", "13 3.5 3 3.5 3 3.5", 0.0),  # Covillānius et Paiva: dash-dot-dot
    5: ("#2b5878", "13 3.5 3 3.5 3 3.5", 3.0),  # Covillānius (from Aden)
}
ROUTE_NO = {0: 1, 6: 2, 1: 3, 2: 4, 3: 5, 4: 6, 5: 6}   # numbers on the map and in the key, by date
LAND_DOTS = "0.01 4.4"  # overland stretches, round caps
LAND_LEGS = {4: {7, 8}}  # route 4: legs 7 (Alexandria-Cairo) and 8 (Cairo-El Tor) went overland
ROUTE_W = 2.0
COAST_C, COAST_C_INSET = 3.5, 4.5   # px between a sea route's centre line and any coast

# Labels without abbreviations, in the reading text's forms (text/draft/L1.xml); "\n" breaks a long one.
LABEL_FORMS = {
    "Sacrum prōm.": "Sacrum\nprōmunturium",          # L1.10 "ad Sacrum prōmunturium" (spelling decided 2026-12-22)
    "Nōn prōm.": "Caput Nōn",                          # L1.8 "caput Nōn"
    "Ganaria prōm.": "Ganaria\nprōmunturium",        # "Ganariam prōmunturium"
    "Zanāga fl.": "Zanāga",                            # "Gambea et Zanāga"
    "Gambea fl.": "Gambea",
    "Zaire fl.": "Zairēs",                             # L1.19 "Zairēs ab incolīs dīcitur"
    "Bonæ Speī prōm.": "Bonæ Speī\nprōmunturium",     # "Bonæ Speī prōmunturium"
    "Aquātiō S. Blasiī": "Aquātiō\nSānctī Blasiī",    # "ad aquātiōnem, quæ dīcitur, Sānctī Blasiī"
    "Bonōrum signōrum fl.": "Bona signa",              # L1.58 "flūminī, Bona signa, nōmen impositum"
    "Tāprobana": "Ceilānum",                           # L1.46 "īnsula Ceilanum, quam ... Tāprobanam ōlim fuisse contendit"
    "Comorīnī prōm.": "Comorīnī caput",                # L1.46 "Corī prōmunturium, quod Comorīnī caput incolæ vocant"
    "Caput Viride": "Viride caput",                    # "ad Arsinarium (quod recentiōrēs Viride caput vocārunt)"
    "Crucis īnsula": "Īnsula\nsānctæ Crucis",
    "Hesperides": "Hesperidēs",                       # third-declension nom. pl. (Morpheus -ēs)          # L1.44 "ad īnsulam, quam sānctæ Crucis ā columnā ibīdem positā nōminārunt"
}

# The insets: places shown there are only marks on the main map.
INSETS = [
    dict(num="I", lon0=-10.4, lon1=-4.5, lat0=33.3, lat1=40.55, s=40.0, at=(33.5, -4.0),
         places=["Olisīpō", "Ebora", "Hispalis", "Sacrum\nprōmunturium", "Septa", "Tingis"]),
    dict(num="II", lon0=29.5, lon1=35.7, lat0=26.0, lat1=34.05, s=36.0, numside=1, at=(44.2, 39.0),
         places=["Alexandrīa", "Memphis", "Suēzium", "Elāna (Tōrum)", "Hierosolyma"]),
    dict(num="III", lon0=70.6, lon1=78.6, lat0=7.4, lat1=16.2, s=33.0, at=(-14.5, 61.0),
         places=["Gōa", "Anchedīva", "Cananor", "Cālecūtum", "Panāne", "Cocīnum", "Comorīnī caput"]),
]

# Enclosed seas: only the innermost water line is drawn there (lon, lat polygons).
ENCLOSED = [
    [(-5.45, 29.5), (43, 29.5), (43, 48), (-5.45, 48)],                       # Mediterranean, Black Sea
    [(32, 12.45), (43.55, 12.45), (43.55, 30.6), (32, 30.6)],                  # Red Sea
    [(47, 31.5), (54, 31.5), (56.6, 27.3), (56.25, 26.6), (56.1, 25.5), (55.6, 23.8), (51, 23.2), (47, 28)],  # Persian Gulf
    [(46.2, 36.3), (55.5, 36.3), (55.5, 48), (46.2, 48)],                     # Caspian
]

# Route names set along the line (textPath): route index, start (fraction of length), length of the stretch
# to use, side ("above"/"below" the line as read), text.
ROUTE_NAMES = [
    (0, 0.555, "below", "Cānus 1482"),
    (1, 0.53, "above", "Diazius 1487"),
    (2, 0.47, "below", "Gamma 1497"),
    (3, 0.66, "above", "Gamma, reditus 1499"),
    (5, 0.07, "above", "Covillānius 1487–1491"),
]
ROUNDELS = [(0, (3.6, 5.6)), (6, (2.6, 1.2)), (1, (2.6, -5.0)), (2, (3.5, -24.0)), (3, (7.5, 63.0)), (4, (38.15, 5.0))]  # route index, near (lat, lon)

# Manual label positions where the automatic placement reads poorly: label -> (dx, dy, anchor), from the mark.
A4_POS = {"Īnsula\nsānctæ Crucis": (4.5, 13.5, "start"), "Ganaria\nprōmunturium": (7.0, 4.0, "start"), "Zairēs": (-6.0, 4.0, "end"), "Caput Nōn": (7.0, 4.5, "start"), "Adenum": (-13.0, -18.0, "start"),
          "Aquātiō\nSānctī Blasiī": (6.0, -27.0, "middle"), "Gambea": (7.5, 10.5, "start"), "Tertiæ": (-8.0, -9.0, "middle"), "Mombāza": (-7.0, 3.0, "end"), "Zanzibar": (-7.0, 6.0, "end"), "Quiloa": (-7.0, 5.5, "end"), "Mosambīcum": (-7.0, 4.5, "end"),
          "Canāriæ": (-29.5, -14.0, "middle"), "Hesperidēs": (-18.0, 2.0, "end"), "Ambasse": (6.0, 4.0, "start"), "Guardafu": (-9.0, 20.0, "end")}
NO_DOT = {"Tertiæ", "Hesperidēs", "Canāriæ"}   # island groups: the islands are drawn, so no dot
# Places whose label sits further off with a leader line: label -> (dx, dy, anchor)
A4_LEADER = {"Melinde": (36.0, 4.5, "start"), "Bonæ Speī\nprōmunturium": (-4.0, -66.0, "start")}   # A10: up on land, leaving room for Aquātiō   # A10: on land, clear of the approaches at sea
A4_REGION_MOVE = {"ARABIA": (21.0, 48.6), "ÆGYPTUS": (25.4, 23.6), "PERSIS": (31.4, 65.0), "MARE INDICUM": (-31.0, 66.0), "ŌCEANUS ATLANTICUS": (-7.5, -15.0), "SINUS ARABICUS": (21.0, 38.9), "SINUS PERSICUS": (27.0, 51.6)}
REGION_ROT_A4 = {"SINUS ARABICUS": 56, "SINUS PERSICUS": 27}  # along each gulf (A3 had them across)
REGION_SIZE = {"SINUS PERSICUS": (10, 1.2), "SINUS ARABICUS": (10, 1.5)}
BIG_UP = {"Madagascar": 2.5}   # A11: Ceilānum at the size of the other places
SEA_SKEW = 9.0   # A11: extra slant on the sea names, degrees, beyond the font's own italic


def shear(P, back=False):
    """The matrix that slants letters set along P by SEA_SKEW, about P's middle; back: P moved so that it lands where it was."""
    c = P[len(P) // 2]; th = math.atan2(P[-1][1] - P[0][1], P[-1][0] - P[0][0]); k = -math.tan(math.radians(SEA_SKEW))
    cs, sn = math.cos(th), math.sin(th)
    def mat(k):
        a, b, c_, d = 1 - k * cs * sn, -k * sn * sn, k * cs * cs, 1 + k * cs * sn
        return a, b, c_, d, c[0] - a * c[0] - c_ * c[1], c[1] - b * c[0] - d * c[1]
    if back:
        a, b, c_, d, e, f = mat(-k)
        return [(a * p[0] + c_ * p[1] + e, b * p[0] + d * p[1] + f) for p in P]
    return "matrix(" + " ".join(f"{v:.5f}" for v in mat(k)) + ")"


BIG_POS = {"Ceilānum": (-5.0, 27.0)}  # big labels moved off their centre: (dx, dy)
A4_POS_INSET = {"I": {"Olisīpō": (5.0, -5.0, "start"), "Ebora": (8.0, 5.0, "start"), "Hispalis": (7.0, 5.0, "start"),
                      "Sacrum\nprōmunturium": (11.0, -29.0, "start"), "Septa": (-6.0, 24.0, "middle")},
                "II": {"Alexandrīa": (7.0, 10.0, "start"), "Suēzium": (10.0, -2.0, "start")}, "III": {"Panāne": (7.0, 7.0, "start")}}
# Inset III: the routes that share the Malabar coast run in lanes: route -> (offset px, coast clearance px); thinner
INSET_LANES = {"III": {2: (0.0, 4.5), 3: (0.0, 7.5), 5: (0.0, {"*": 9.0, 2: 3.0})}}  # A10: Cananor-Cālecūtum inshore
INSET_ROUTE_W = {"III": 1.6}  # inset -> label -> (dx, dy, anchor)  # region label -> (lat, lon)


class View:
    def __init__(self, lon0, lat1, s, ox, oy, w, h):
        self.lon0, self.lat1, self.s, self.ox, self.oy, self.w, self.h = lon0, lat1, s, ox, oy, w, h

    def xy(self, lat, lon):
        return self.ox + (lon - self.lon0) * self.s, self.oy + (self.lat1 - lat) * self.s


MAIN = View(LON0, LAT1, S, M, M, W, H)


def raw_rings(path):
    d = json.load(open(path, encoding="utf-8"))
    out = []
    for f in d["features"]:
        g = f["geometry"]
        polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
        for poly_ in polys:
            for ring in poly_:
                out.append(ring)
    return out


def land_d(rings, v, lon0, lon1, lat0, lat1, tol=1.3):
    out = []
    for ring in rings:
        lons = [p[0] for p in ring]; lats = [p[1] for p in ring]
        if max(lons) < lon0 or min(lons) > lon1 or max(lats) < lat0 or min(lats) > lat1:
            continue
        pts, last = [], None
        for lon, lat in ring:
            x, y = v.xy(lat, lon)
            if last and abs(x - last[0]) + abs(y - last[1]) < tol:
                continue
            pts.append((x, y)); last = (x, y)
        if len(pts) < 4:
            continue
        out.append("M" + "L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + "Z")
    return " ".join(out)


# ---------- routes as sampled, offset polylines ----------
def sharp(a, b, c):
    """A turn of more than 100 degrees at b: drawn as a corner, so the curve does not loop."""
    u = (b[0] - a[0], b[1] - a[1]); w = (c[0] - b[0], c[1] - b[1])
    nu, nw = math.hypot(*u), math.hypot(*w)
    if not nu or not nw:
        return False
    return (u[0] * w[0] + u[1] * w[1]) / (nu * nw) < math.cos(math.radians(100))


def clamp(t, m):
    """A tangent no longer than m, so a short leg between long ones does not loop."""
    n = math.hypot(*t)
    return t if n <= m or not n else (t[0] * m / n, t[1] * m / n)


def sample_route(pts, v, n=30):
    """Catmull-Rom through the waypoints, sampled: [(x, y, leg)]."""
    P = [v.xy(*p) for p in pts]
    out = [(P[0][0], P[0][1], 0)]
    for i in range(len(P) - 1):
        p0 = P[i - 1] if i else P[i]; p1 = P[i]; p2 = P[i + 1]; p3 = P[i + 2] if i + 2 < len(P) else P[i + 1]
        k1 = 0 if sharp(p0, p1, p2) else 1; k2 = 0 if sharp(p1, p2, p3) else 1
        seg = math.hypot(p2[0] - p1[0], p2[1] - p1[1])
        t1 = clamp(((p2[0] - p0[0]) / 6, (p2[1] - p0[1]) / 6), 0.4 * seg)
        t2 = clamp(((p3[0] - p1[0]) / 6, (p3[1] - p1[1]) / 6), 0.4 * seg)
        c1 = (p1[0] + k1 * t1[0], p1[1] + k1 * t1[1])
        c2 = (p2[0] - k2 * t2[0], p2[1] - k2 * t2[1])
        for k in range(1, n + 1):
            t = k / n; u = 1 - t
            x = u ** 3 * p1[0] + 3 * u * u * t * c1[0] + 3 * u * t * t * c2[0] + t ** 3 * p2[0]
            y = u ** 3 * p1[1] + 3 * u * u * t * c1[1] + 3 * u * t * t * c2[1] + t ** 3 * p2[1]
            out.append((x, y, i))
    return out


def arclen(P):
    s = [0.0]
    for a, b in zip(P, P[1:]):
        s.append(s[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
    return s


def offset(P, off, taper=28.0):
    """Shift a sampled line sideways by off px (left of travel), tapering to 0 at both ends."""
    if not off:
        return list(P)
    s = arclen(P); L = s[-1]; out = []
    for i, p in enumerate(P):
        a = P[max(i - 1, 0)]; b = P[min(i + 1, len(P) - 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]; n = math.hypot(dx, dy) or 1
        nx, ny = dy / n, -dx / n          # left of travel, in screen coordinates (y down)
        k = off * min(1.0, s[i] / taper, (L - s[i]) / taper)
        out.append((p[0] + nx * k, p[1] + ny * k) + tuple(p[2:]))
    return out


class CoastIndex:
    """The coast's segments in a view, in a grid, each knowing which side is land."""
    def __init__(self, rings, v, lon0, lon1, lat0, lat1, cell=8.0):
        self.cell = cell; self.grid = {}; self.segs = []
        for ring in rings:
            lons = [p[0] for p in ring]; lats = [p[1] for p in ring]
            if max(lons) < lon0 or min(lons) > lon1 or max(lats) < lat0 or min(lats) > lat1:
                continue
            P = [v.xy(lat, lon) for lon, lat in ring]
            area = sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(P, P[1:] + P[:1]))
            sgn = 1 if area > 0 else -1
            base = len(self.segs); n = len(P)
            for i, (p, q) in enumerate(zip(P, P[1:] + P[:1])):
                k = len(self.segs); self.segs.append((p, q, sgn, base + (i - 1) % n, base + (i + 1) % n))
                for gx in range(int(min(p[0], q[0]) // cell), int(max(p[0], q[0]) // cell) + 1):
                    for gy in range(int(min(p[1], q[1]) // cell), int(max(p[1], q[1]) // cell) + 1):
                        self.grid.setdefault((gx, gy), []).append(k)

    def nearest(self, x, y, r):
        """(distance, nearest point, on land?) for the nearest coast within r, else None."""
        best = None; c = self.cell
        for gx in range(int((x - r) // c), int((x + r) // c) + 1):
            for gy in range(int((y - r) // c), int((y + r) // c) + 1):
                for k in self.grid.get((gx, gy), ()):
                    (ax, ay), (bx, by), sgn, _, _ = self.segs[k]
                    dx, dy = bx - ax, by - ay; L2 = dx * dx + dy * dy or 1e-9
                    t = max(0.0, min(1.0, ((x - ax) * dx + (y - ay) * dy) / L2))
                    qx, qy = ax + t * dx, ay + t * dy
                    d = math.hypot(x - qx, y - qy)
                    if best is None or d < best[0]:
                        best = (d, (qx, qy), k, t)
        if best is None:
            return None
        d, q, k, t = best
        return (d, q, self.on_land(x, y, k, t))

    def side(self, k, x, y):
        (ax, ay), (bx, by), sgn, _, _ = self.segs[k]
        return ((bx - ax) * (y - ay) - (by - ay) * (x - ax) > 0) == (sgn > 0)

    def on_land(self, x, y, k, t):
        """Which side of the coast (x, y) lies on; at a vertex, decided by both of its segments."""
        if 0.0 < t < 1.0:
            return self.side(k, x, y)
        s1, s2 = (self.segs[k][3], k) if t <= 0.0 else (k, self.segs[k][4])
        (ux, uy), (vx, vy), sgn, _, _ = self.segs[s1]
        wx, wy = self.segs[s2][1]
        turn = (vx - ux) * (wy - vy) - (vy - uy) * (wx - vx)
        a, b = self.side(s1, x, y), self.side(s2, x, y)
        return (a and b) if (turn > 0) == (sgn > 0) else (a or b)


def clear_coast(P, idx, c, ports, exempt=frozenset(), taper=None):
    cl = c if isinstance(c, dict) else {"*": c}
    """Push a sea route at least c px off every coast (less near the ports it calls at)."""
    P = [list(p) for p in P]

    def push(i):
        x, y = P[i][0], P[i][1]
        dport = min((math.hypot(x - px, y - py) for px, py in ports), default=1e9)
        cc = cl.get(P[i][2], cl["*"])
        need = cc * min(1.0, dport / (taper or max(14.0, 3.0 * cc)))
        if need < 0.4:
            return False
        nb = idx.nearest(x, y, need + 6)
        if not nb:
            return False
        d, (qx, qy), land = nb
        if not land and d >= need:
            return False
        ux, uy = (x - qx, y - qy) if not land else (qx - x, qy - y)
        n = math.hypot(ux, uy) or 1.0
        P[i][0], P[i][1] = qx + ux / n * need, qy + uy / n * need
        return True

    # push, then relax the pushed stretches (and their neighbours) so they bend smoothly instead of in steps
    near = set()
    for _ in range(12):
        moved = [i for i in range(1, len(P) - 1) if P[i][2] not in exempt and push(i)]
        if not moved:
            break
        for i in moved:
            near.update(range(max(1, i - 6), min(len(P) - 1, i + 7)))
        for _ in range(2):
            Q = [p[:] for p in P]
            for i in near:
                if P[i][2] in exempt or P[i - 1][2] in exempt or P[i + 1][2] in exempt:
                    continue
                if min((math.hypot(P[i][0] - px, P[i][1] - py) for px, py in ports), default=1e9) < 3:
                    continue
                Q[i][0] = (P[i - 1][0] + 2 * P[i][0] + P[i + 1][0]) / 4
                Q[i][1] = (P[i - 1][1] + 2 * P[i][1] + P[i + 1][1]) / 4
            P = Q
    for i in range(1, len(P) - 1):
        if P[i][2] not in exempt:
            push(i)
    return [tuple(p) for p in P]


def coast_report(P, idx, c, ports, exempt=frozenset(), box=None):
    """Samples still closer than c/2 to a coast, away from ports, or on land (only those inside box, if given)."""
    bad = 0; where = []
    for x, y, leg in P:
        if leg in exempt:
            continue
        if box and not (box[0] <= x <= box[2] and box[1] <= y <= box[3]):
            continue
        if min((math.hypot(x - px, y - py) for px, py in ports), default=1e9) < 14:
            continue
        nb = idx.nearest(x, y, c)
        if nb and (nb[2] or nb[0] < c / 2):
            bad += 1; where.append(f"{x:.0f},{y:.0f}{' land' if nb[2] else ''}")
    return f"{bad}" + (f" (at {'; '.join(where)})" if where else "")


def ports_of(pts, v, idx):
    out = []
    for k, (lat, lon) in enumerate(pts):
        x, y = v.xy(lat, lon)
        nb = idx.nearest(x, y, 0.6 * v.s)
        if k in (0, len(pts) - 1) or (nb and nb[0] <= 0.6 * v.s):
            out.append((x, y))
    return out


def bow(pts, land_legs, idx, k=0.07, min_deg=7.0):
    """Long open-water legs as gentle arcs: extra waypoints pushed sideways by about k x the leg's length,
    to the side with more open water. Returns (points, land legs renumbered, legs curved)."""
    out = [pts[0]]; legs = []; new_land = set(); curved = []
    for j, (p, q) in enumerate(zip(pts, pts[1:])):
        dlat, dlon = q[0] - p[0], q[1] - p[1]; L = math.hypot(dlat, dlon)
        if j in land_legs or L < min_deg:
            if j in land_legs:
                new_land.add(len(out) - 1)
            out.append(q); continue
        n = 2 if L > 18 else 1
        nlat, nlon = -dlon / L, dlat / L          # a perpendicular, in degrees
        def openness(sgn):
            tot = 0.0
            for t in [(i + 1) / (n + 1) for i in range(n)]:
                f = k * L * math.sin(math.pi * t) * sgn
                lat, lon = p[0] + dlat * t + nlat * f, p[1] + dlon * t + nlon * f
                x, y = MAIN.xy(lat, lon)
                nb = idx.nearest(x, y, 120)
                if nb and nb[2]:
                    return -1.0
                tot += nb[0] if nb else 120.0
            return tot
        sgn = 1 if openness(1) >= openness(-1) else -1
        for t in [(i + 1) / (n + 1) for i in range(n)]:
            f = k * L * math.sin(math.pi * t) * sgn
            out.append((p[0] + dlat * t + nlat * f, p[1] + dlon * t + nlon * f))
        out.append(q)
        curved.append(f"({p[0]:g}, {p[1]:g}) → ({q[0]:g}, {q[1]:g}), {L:.0f}°")
    return out, new_land, curved


def red_sea_axis(rings):
    """The middle of the Red Sea's water, every degree of latitude from 27 N to 13 N (lat, lon)."""
    R = []
    for ring in rings:
        lons = [p[0] for p in ring]; lats = [p[1] for p in ring]
        if max(lons) < 31 or min(lons) > 45 or max(lats) < 12 or min(lats) > 29:
            continue
        R.append(ring)
    def land(lon, lat):
        return any(in_poly((lon, lat), r) for r in R)
    out = []
    lat = 27.0
    while lat >= 13.0:
        runs, cur = [], None
        lon = 32.0
        while lon <= 44.5:
            if not land(lon, lat):
                cur = [lon, lon] if cur is None else [cur[0], lon]
            elif cur:
                runs.append(cur); cur = None
            lon += 0.05
        if cur:
            runs.append(cur)
        w = max(runs, key=lambda r: r[1] - r[0])
        out.append((lat, (w[0] + w[1]) / 2))
        lat -= 1.0
    return out


def red_sea_bounds(rings):
    """(lat, west shore, east shore) of the widest water across the Red Sea, every half degree, 27.5-13 N."""
    R = [r for r in rings if not (max(p[0] for p in r) < 28 or min(p[0] for p in r) > 45 or max(p[1] for p in r) < 11 or min(p[1] for p in r) > 32)]
    out = []; lat = 27.5
    while lat >= 13.0:
        runs, cur, lon = [], None, 32.0
        while lon <= 44.5:
            if not any(in_poly((lon, lat), r) for r in R):
                cur = [lon, lon] if cur is None else [cur[0], lon]
            elif cur:
                runs.append(cur); cur = None
            lon += 0.02
        if cur:
            runs.append(cur)
        w = max(runs, key=lambda r_: r_[1] - r_[0])
        out.append((lat, w[0], w[1])); lat -= 0.5
    return out


def route_lines(v):
    """{route index: sampled offset polyline [(x, y, leg)]} in a view."""
    return {i: offset(sample_route(r[4], v), A4_ROUTES[i][2] * (v.s / S) ** 0.0) for i, r in enumerate(ROUTES)}


def split_runs(P, land_legs):
    runs, cur, mode = [], [], None
    for p in P:
        m = "land" if p[2] in land_legs else "sea"
        if mode is None:
            mode = m
        if m != mode:
            cur.append(p); runs.append((mode, cur)); cur = [p]; mode = m
        else:
            cur.append(p)
    if cur:
        runs.append((mode, cur))
    return runs


def pl(P):
    return "M" + "L".join(f"{p[0]:.1f},{p[1]:.1f}" for p in P)


END_BAR = {0, 1, 2, 3, 5}   # routes that end (route 4 runs on as route 5 at Adenum)


def end_bars(lines, grey, avoid, bounds, width=None):
    """A10: a short bar across each route's last point, where it ends."""
    o = []
    for i in END_BAR:
        P = lines[i]; x, y = P[-1][0], P[-1][1]
        if not (bounds[0] <= x <= bounds[2] and bounds[1] <= y <= bounds[3]) or any(a[0] - 4 <= x <= a[2] + 4 and a[1] - 4 <= y <= a[3] + 4 for a in avoid):
            continue
        q = P[-4]; ux, uy = x - q[0], y - q[1]; n_ = math.hypot(ux, uy) or 1; ux, uy = ux / n_, uy / n_
        col = "#000" if grey else A4_ROUTES[i][0]
        o.append(f'<path d="M{x - 4.5 * uy:.1f},{y + 4.5 * ux:.1f}L{x + 4.5 * uy:.1f},{y - 4.5 * ux:.1f}" stroke="{col}" stroke-width="{(width or ROUTE_W) + 0.4:.1f}" stroke-linecap="butt"/>')
    return "\n".join(o)


CHEV_APART = 34.0
CHEV_EVERY = 250.0   # A11: one interval for every route on the main map


def chevrons(lines, grey, avoid, bounds, boxes=(), dots=(), notes=None):
    """A11: chevrons at one even interval along each whole route (about CHEV_EVERY px, adjusted so the route
    holds a whole number). One slides along the line, up to 40 px, off a label, roundel, dot or crossing."""
    o = []; placed = []   # heads on neighbouring routes stay CHEV_APART px apart
    for i, P in lines.items():
        col = "#000" if grey else A4_ROUTES[i][0]
        s = arclen(P); L = s[-1]; n = max(1, round(L / CHEV_EVERY)); step = L / n
        others = [q for k, Q in lines.items() if k != i for q in Q]
        last = [None]
        def bad(j, strict):
            if last[0] is not None and s[j] - last[0] < 0.75 * step:   # never two bunched on one route
                return True
            x, y = P[j][0], P[j][1]
            if any(a[0] - 8 <= x <= a[2] + 8 and a[1] - 8 <= y <= a[3] + 8 for a in avoid):
                return True
            if any(a[0] - 9 <= x <= a[2] + 9 and a[1] - 7 <= y <= a[3] + 7 for a in boxes):
                return True
            if any(math.hypot(x - d[0], y - d[1]) < 10 for d in dots):
                return True
            if any(math.hypot(x - q[0], y - q[1]) < CHEV_APART for q in placed):
                return True
            return strict and any(abs(x - q[0]) < 7 and abs(y - q[1]) < 7 for q in others)
        for k in range(n):
            t = (k + 0.5) * step
            cand = sorted((j for j in range(1, len(P) - 1) if abs(s[j] - t) <= 60), key=lambda j: abs(s[j] - t))
            if i == 4:   # A11: none on the Red Sea stretch, which Covilhã sails both ways
                cand = [j for j in cand if P[j][1] < MAIN.xy(29.0, 0)[1]]
            if i == 6:   # none south of Zairēs, which Cānus sails both ways
                cand = [j for j in cand if P[j][1] < MAIN.xy(-5.0, 0)[1]]
            cand = [j for j in cand if P[j][2] not in LAND_LEGS.get(i, ())
                    and bounds[0] + 10 <= P[j][0] <= bounds[2] - 10 and bounds[1] + 10 <= P[j][1] <= bounds[3] - 10]
            j = next((j for j in cand if not bad(j, True)), None)
            if j is None:
                j = next((j for j in cand if not bad(j, False)), None)
            if notes is not None:
                notes.append(f"route {i + 1} arrow {k + 1}/{n} (every {step:.0f}): " + ("left out" if j is None else f"moved {s[j] - t:+.0f}"))
            if j is None:
                continue
            x, y = P[j][0], P[j][1]; placed.append((x, y)); last[0] = s[j]
            ux, uy = P[j + 1][0] - P[j - 1][0], P[j + 1][1] - P[j - 1][1]; n_ = math.hypot(ux, uy) or 1; ux, uy = ux / n_, uy / n_
            o.append(f'<path class="chev" d="M{x - 3.5 * ux + 3.6 * uy:.1f},{y - 3.5 * uy - 3.6 * ux:.1f}L{x + 2.5 * ux:.1f},{y + 2.5 * uy:.1f}L{x - 3.5 * ux - 3.6 * uy:.1f},{y - 3.5 * uy + 3.6 * ux:.1f}" fill="none" stroke="{col}" stroke-width="1.6" stroke-linejoin="miter"/>')
    return "\n".join(o)


def draw_routes(lines, colour_override=None, width=None):
    o = []
    rw = width or ROUTE_W
    for i, P in lines.items():
        col, dash, _ = A4_ROUTES[i]
        col = colour_override or col
        for mode, run in split_runs(P, LAND_LEGS.get(i, set())):
            if mode == "land":
                o.append(f'<path d="{pl(run)}" fill="none" stroke="{col}" stroke-width="{rw + 0.9}" stroke-dasharray="{LAND_DOTS}" stroke-linecap="round"/>')
            else:
                da = f' stroke-dasharray="{dash}"' if dash else ""
                if i == 3 and width is None:   # A11: a dash, not a gap, through the turn at Tertiæ
                    tx, ty = MAIN.xy(38.35, -26.4); s_ = arclen(run)
                    j = min(range(len(run)), key=lambda j: math.hypot(run[j][0] - tx, run[j][1] - ty))
                    da += f' stroke-dashoffset="{(5.25 - s_[j]) % 14:.2f}"'
                o.append(f'<path d="{pl(run)}" fill="none" stroke="{col}" stroke-width="{rw}"{da} stroke-linecap="butt" stroke-linejoin="round"/>')
    return "\n".join(o)


# ---------- label geometry and the collision check ----------
ITALIC_FONT = "'Sitka Text','Sitka Small','Palatino Linotype',serif"  # its italic æ has a two-storey a
ITALIC_W = 0.50  # Gentium Book italic, measured on the rendered labels: mean 0.45 em, widest 0.54


def est_w(text, size, caps=False, spacing=0.0):
    if FONT_DIR:
        return labels.width(text, size, FONT_DIR, not caps, spacing)
    n = max(len(t) for t in text.split("\n"))
    return n * size * (0.7 if caps else ITALIC_W) + n * spacing


CART = dict(h=80.0, base=(28.0, 49.0, 66.0))  # box height; baselines from its top (tuned on rendered glyphs)
# The two gulfs' names run along a line down the middle of the water (lon, lat), placed where no coast and
# no route crosses them: the search below tries sizes, letter-spacings and sideways shifts.
GULFS = {
    "SINUS ARABICUS": [(34.6, 27.2), (36.0, 24.6), (37.6, 21.6), (39.2, 18.8), (40.8, 16.2), (42.3, 14.2)],
    "SINUS PERSICUS": [(48.7, 29.4), (50.0, 28.4), (51.4, 27.1), (52.9, 26.4), (54.5, 26.2), (56.0, 26.4)],
}
CAPS_W = 0.68   # Gentium capitals, em per letter (checked against the rendered boxes)


def land_polys(rings, v, lon0, lon1, lat0, lat1):
    out = []
    for ring in rings:
        lons = [p[0] for p in ring]; lats = [p[1] for p in ring]
        if max(lons) < lon0 or min(lons) > lon1 or max(lats) < lat0 or min(lats) > lat1:
            continue
        out.append([v.xy(lat, lon) for lon, lat in ring])
    return out


def in_poly(pt, P):
    x, y = pt; c = False
    for (x1, y1), (x2, y2) in zip(P, P[1:] + P[:1]):
        if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1):
            c = not c
    return c


def on_land(box, polys):
    """A box (convex quad) touches land: a coast vertex inside it, or a corner of it on land."""
    xs = [p[0] for p in box]; ys = [p[1] for p in box]
    bx0, bx1, by0, by1 = min(xs), max(xs), min(ys), max(ys)
    for P in polys:
        for q in P:
            if bx0 <= q[0] <= bx1 and by0 <= q[1] <= by1 and in_poly(q, box):
                return True
    return any(in_poly(c, P) for c in box for P in polys)


def gulf_text(pts, size, sp, off, text, along=0.0):
    P = sample_route([(lat, lon) for lon, lat in pts], MAIN, 20)
    P = offset(P, off, taper=1e-6)
    s = arclen(P); L = s[-1]
    w = len(text) * (CAPS_W * size + sp)
    if w + 4 > L:
        return None, []
    a0 = L / 2 - w / 2 + along
    if a0 < 2 or a0 + w > L - 2:
        return None, []
    seg = [p for p, si in zip(P, s) if a0 - 2 <= si <= a0 + w + 2]
    boxes = []
    for i in range(0, len(seg) - 1, 2):
        p, q = seg[i], seg[min(i + 2, len(seg) - 1)]
        dx, dy = q[0] - p[0], q[1] - p[1]; n = math.hypot(dx, dy) or 1
        ux, uy = dy / n, -dx / n
        lo, hi = -0.06 * size - 1, 0.74 * size + 1
        boxes.append([(p[0] + ux * hi, p[1] + uy * hi), (q[0] + ux * hi, q[1] + uy * hi),
                      (q[0] + ux * lo, q[1] + uy * lo), (p[0] + ux * lo, p[1] + uy * lo)])
    return P, boxes


# Sea names fitted where the water is open: no land and no route under them; nearest the preferred spot.
SEA_FIT = {  # label: (preferred lat, lon), search box (lat0, lat1, lon0, lon1), sizes, spacings
    "ŌCEANUS INDICUS": ((-13.6, 67.5), (-17.5, -11.5, 52.0, 84.0), (17,), (6,)),
}
# Lūsītānia on land, across about 39-40 N from Portugal into Extremadura.
LAND_FIT = {}
# A10: Lūsītānia in inset I, on Portugal north of Olisīpō: (lat, lon of the centre), size, letter-spacing
INSET_REGIONS = {}   # A10: Lūsītānia moved to the main map, in the sea


def box_near_lines(box, lines, d):
    xs = [q[0] for q in box]; ys = [q[1] for q in box]
    bx0, bx1, by0, by1 = min(xs) - d, max(xs) + d, min(ys) - d, max(ys) + d
    return any(bx0 <= p[0] <= bx1 and by0 <= p[1] <= by1 and near_poly(p[:2], box, d) for L_ in lines for p in L_)


def box_hits_lines(boxes, lines):
    return sum(1 for b in boxes for L_ in lines for p in L_ if in_poly(p[:2], b))


def fit_flat(lab, pref, area, sizes, sps, polys, lines, space, want_land):
    best = None
    lat0, lat1, lon0, lon1 = area
    for size in sizes:
        for sp in sps:
            w = est_w(lab, size, caps=True, spacing=sp)
            lat = lat0
            while lat <= lat1:
                lon = lon0
                while lon <= lon1:
                    x, y = MAIN.xy(lat, lon)
                    box = text_box(x, y, "middle", size, w)
                    d = math.hypot(lat - pref[0], lon - pref[1])
                    if best is None or (-size, -sp, d) < best[0]:
                        ok = inside(box, space.bounds) and not space.hits([box])
                        if ok:
                            if want_land:
                                ok = all(any(in_poly(c, P) for P in polys) for c in box) and not on_coast(box, polys)
                            else:
                                ok = not on_land(box, polys)
                        if ok and not box_near_lines(box, lines, 3.0):
                            best = ((-size, -sp, d), lab, x, y, size, sp, box, lat, lon)
                    lon += 0.25
                lat += 0.25
    return best


def on_coast(box, polys):
    xs = [p[0] for p in box]; ys = [p[1] for p in box]
    return any(min(xs) <= q[0] <= max(xs) and min(ys) <= q[1] <= max(ys) for P in polys for q in P)


def near_poly(p, P, d):
    """p inside the polygon P or within d px of its edge."""
    if in_poly(p, P):
        return True
    for a, b in zip(P, P[1:] + P[:1]):
        dx, dy = b[0] - a[0], b[1] - a[1]; L2 = dx * dx + dy * dy or 1e-9
        t = max(0.0, min(1.0, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / L2))
        if math.hypot(p[0] - a[0] - t * dx, p[1] - a[1] - t * dy) < d:
            return True
    return False


def fit_gulf(lab, polys, lines, space):
    xs = [MAIN.xy(la, lo) for lo, la in GULFS[lab]]
    gx0, gx1 = min(p[0] for p in xs) - 40, max(p[0] for p in xs) + 40
    gy0, gy1 = min(p[1] for p in xs) - 40, max(p[1] for p in xs) + 40
    near_pts = [p[:2] for L_ in lines for p in L_ if gx0 <= p[0] <= gx1 and gy0 <= p[1] <= gy1]
    best = None
    for size in (12, 11.5, 11, 10.5):   # A10: 10 wanted; a smaller size is reported
        for sp in (1.5, 1.0, 0.6, 0.3):
          if best is not None:
              return best   # the largest size and spacing that fits wins; nearest the middle within it
          for along in (0, -15, 15, -30, 30, -45, 45):
            for off in [x / 2 for x in range(-32, 33)]:
                P, boxes = gulf_text(GULFS[lab], size, sp, off, lab, along)
                if not P or space.hits(boxes):
                    continue
                rh = 0
                for b in boxes:
                    bx0 = min(q[0] for q in b) - 3; bx1 = max(q[0] for q in b) + 3
                    by0 = min(q[1] for q in b) - 3; by1 = max(q[1] for q in b) + 3
                    if any(bx0 <= p[0] <= bx1 and by0 <= p[1] <= by1 and near_poly(p, b, 3.0) for p in near_pts):
                        rh = 1; break
                if rh:
                    continue
                score = (rh, -size, -sp, abs(along), abs(off))
                if best is None or score < best[0]:
                    best = (score, size, sp, off, P, boxes, along)
    return best


FONT_DIR = None   # set in __main__: the folder holding EBGaramond-*.otf (OFL), the book's typeface
FAMILY = "'EB Garamond',serif"
SIZE_ADJUST = 103   # percent: EB Garamond is smaller on its body than Gentium, for which the sizes and widths here were set


def font_style():
    import base64
    faces = []
    for fn, style, weight in (("Regular", "normal", 400), ("Italic", "italic", 400), ("SemiBold", "normal", 600)):
        b = base64.b64encode(open(f"{FONT_DIR}/EBGaramond-{fn}.otf", "rb").read()).decode("ascii")
        faces.append(f"@font-face{{font-family:'EB Garamond';font-style:{style};font-weight:{weight};"
                     f"size-adjust:{SIZE_ADJUST}%;src:url(data:font/otf;base64,{b}) format('opentype')}}")
    return "<style>" + "\n".join(faces) + "</style>"


def book_type(svg):
    """Every text in the book's typeface; the faces embedded, since an SVG shown as an image loads no external font."""
    svg = re.sub(r'font-family="[^"]*"', f'font-family="{FAMILY}"', svg)
    return svg.replace("<defs>", "<defs>" + font_style(), 1)


def sitka_italics(svg):
    """Every element set in italic gets the italic face's own family."""
    def fix(m):
        tag = re.sub(r' font-family="[^"]*"', "", m.group(0))
        return tag[:-1] + f' font-family="{ITALIC_FONT}">'
    return re.sub(r'<(?:text|tspan)\b[^>]*font-style="italic"[^>]*>', fix, svg)


def rect(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


LEAD = 1.08  # line spacing of two-line labels, in font sizes


def text_box(x, y, anchor, size, w, rot=0.0, pad=1.0, nl=1):
    """The box of a text drawn at (x, y) baseline (of its first line) with the anchor; rotated about (x, y)."""
    x0 = x if anchor == "start" else (x - w if anchor == "end" else x - w / 2)
    box = rect(x0 - pad, y - 0.75 * size - pad, x0 + w + pad, y + 0.25 * size + LEAD * size * (nl - 1) + pad)
    if not rot:
        return box
    a = math.radians(rot); c, s_ = math.cos(a), math.sin(a)
    return [(x + (px - x) * c - (py - y) * s_, y + (px - x) * s_ + (py - y) * c) for px, py in box]


def _axes(P):
    for i in range(len(P)):
        a, b = P[i], P[(i + 1) % len(P)]
        yield (b[1] - a[1], a[0] - b[0])


def overlap(P, Q):
    """Separating-axis test for two convex polygons."""
    for ax in list(_axes(P)) + list(_axes(Q)):
        pa = [p[0] * ax[0] + p[1] * ax[1] for p in P]; qa = [q[0] * ax[0] + q[1] * ax[1] for q in Q]
        if max(pa) <= min(qa) or max(qa) <= min(pa):
            return False
    return True


def inside(P, box):
    x0, y0, x1, y1 = box
    return all(x0 <= p[0] <= x1 and y0 <= p[1] <= y1 for p in P)


class Space:
    """Everything that a label may not overlap, in one coordinate space."""
    def __init__(self, bounds):
        self.items = []   # (kind, name, [polygons])
        self.bounds = bounds

    def add(self, kind, name, polys):
        self.items.append((kind, name, polys))

    def hits(self, polys, skip=None, kinds=None):
        out = []
        for kind, name, qs in self.items:
            if (kind, name) == skip or (kinds and kind not in kinds):
                continue
            if any(overlap(p, q) for p in polys for q in qs):
                out.append((kind, name))
        return out

    def check(self, text_kinds=("place", "region", "route", "tropic", "numeral", "cartouche")):
        """Every pair (text, anything) that overlaps, and texts outside the frame."""
        res = []
        for i, (k1, n1, p1) in enumerate(self.items):
            if k1 not in text_kinds:
                continue
            for k2, n2, p2 in self.items[i + 1:]:
                if k1 == "cartouche" and k2 == "cartouche":
                    continue
                if any(overlap(a, b) for a in p1 for b in p2):
                    res.append(f"{k1} “{n1}” × {k2} “{n2}”")
            if self.bounds and not all(inside(p, self.bounds) for p in p1):
                res.append(f"{k1} “{n1}” runs outside the frame")
        # marks hidden under an inset
        for k1, n1, p1 in self.items:
            if k1 == "mark":
                for k2, n2, p2 in self.items:
                    if k2 == "inset" and any(overlap(a, b) for a in p1 for b in p2):
                        res.append(f"mark “{n1}” under inset “{n2}”")
        # marks hit by texts listed later in items
        for i, (k1, n1, p1) in enumerate(self.items):
            if k1 in text_kinds:
                continue
            for k2, n2, p2 in self.items[i + 1:]:
                if k2 in text_kinds and k2 != "cartouche" and any(overlap(a, b) for a in p1 for b in p2):
                    res.append(f"{k2} “{n2}” × {k1} “{n1}”")
        return res


def mark_poly(x, y, r=3.2):
    return [rect(x - r, y - r, x + r, y + r)]


def line_hits(box, lines, step=1):
    x0 = min(p[0] for p in box); x1 = max(p[0] for p in box); y0 = min(p[1] for p in box); y1 = max(p[1] for p in box)
    n = 0
    for P in lines:
        for p in P[::step]:
            if x0 <= p[0] <= x1 and y0 <= p[1] <= y1:
                n += 1
    return n


def candidates(x, y, size, w, default, nl=1):
    """(pref, text x, baseline y, anchor, leader) around a mark at (x, y)."""
    r = 3.5; g = 3.0; asc = 0.75 * size; mid = 0.33 * size - LEAD * size * (nl - 1) / 2
    out = []
    if default:
        out.append((0, x + default[0], y + default[1], default[2], False))
    up = LEAD * size * (nl - 1)
    ring = [("start", r + g, mid), ("end", -(r + g), mid), ("start", r + 1, -r - 1 - up), ("start", r + 1, r + 1 + asc),
            ("end", -(r + 1), -r - 1 - up), ("end", -(r + 1), r + 1 + asc), ("middle", 0, -r - g - 1 - up), ("middle", 0, r + g + asc)]
    for k, (a, dx, dy) in enumerate(ring):
        out.append((1 + k, x + dx, y + dy, a, False))
    for k, (a, dx, dy) in enumerate(ring):  # further off, with a leader
        f = 1 + 16 / max(abs(dx), abs(dy), 1)
        out.append((20 + k, x + dx * f if dx else x, y + (dy - (mid if a != "middle" else 0)) * f + (mid if a != "middle" else 0) if dy else y, a, True))
    for k, (a, dx, dy) in enumerate(ring):  # further still
        f = 1 + 34 / max(abs(dx), abs(dy), 1)
        out.append((40 + k, x + dx * f if dx else x, y + (dy - (mid if a != "middle" else 0)) * f + (mid if a != "middle" else 0) if dy else y, a, True))
    return out


INSET_LEADERS = set()    # names in the close-ups that have a line to their dot


PINS = set()             # names whose position in the tables is kept
PANEL = {"coast": [], "frames": [], "lines": [], "arrows": []}     # the coastline and the close-ups' frames as drawn, for the placing


def place_labels(space, items, lines, fixed):
    """The best set of positions (labels.py). items: [(name, x, y, size, text, _)]; returns {name: (tx, ty, anchor, with a line)}."""
    PANEL["report"] = []
    return labels.place(space, items, lines, fixed, PINS, PANEL["coast"], PANEL["frames"], PANEL["lines"], PANEL["arrows"], FONT_DIR, overlap, PANEL["report"])


def default_pos(p):
    dx, dy = float(p["dx"]), float(p["dy"])
    return (dx, dy, "end" if dx < 0 else ("middle" if dx == 0 else "start"))


text_nl = [0]


AREAS = []          # names of islands, groups and gulfs, in capitals and without a dot: (text, lat, lon of its middle, size, spacing, rotation, italic, (lat, lon) a line runs to or None)
AREAS_INSET = {}    # the same, in the close-ups: number -> list
AREA_NAMES = set()  # the places named so: they get no dot and no label of their own
SHOWN = {}          # a close-up's number -> the number shown
RING = set()        # places whose dot has a white ring, to stand out from the routes
FINE = []           # the finer coast for the close-ups; empty: the main map's


def spaced(text, size):
    """Spaced capitals with Æ drawn nearer to the letter before it, since its slope leaves a gap there."""
    t = escape(text)
    return t[0] + t[1:].replace("Æ", f'<tspan dx="{-0.17 * size:.1f}">Æ</tspan>')


def crop(rings, ins, margin):
    """The rings cut to a close-up and a margin round it; the cut edges fall outside its frame."""
    out = []
    for ring in rings:
        P = [tuple(q[:2]) for q in ring]
        for k, lim, sign in ((0, ins["lon0"] - margin, 1), (0, ins["lon1"] + margin, -1), (1, ins["lat0"] - margin, 1), (1, ins["lat1"] + margin, -1)):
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


def draw_areas(st, lid, v, areas, space=None):
    """The names of AREAS, with a halo like the places' and a line to what they name where it is given."""
    ink, col, font = st["ink"], st["region_col"], st["font"]; marks, texts = [], []
    for text, lat, lon, size, sp, rot, italic, to in areas:
        x, y = v.xy(lat, lon); rows = text.split("\n"); step = LEAD * size; w = max(est_w(t, size, caps=True, spacing=sp) for t in rows)
        y0 = y + 0.33 * size - step * (len(rows) - 1) / 2
        if space:
            space.add("region", text, [text_box(x, y0, "middle", size, w, rot, nl=len(rows))])
        body = "".join(f'<tspan x="{x:.1f}" dy="{step if k else 0:.1f}">{spaced(t, size)}</tspan>' for k, t in enumerate(rows))
        turn = f' transform="rotate({rot} {x:.1f} {y:.1f})"' if rot else ""
        texts.append(f'<text x="{x:.1f}" y="{y0:.1f}" text-anchor="middle" font-size="{size}" letter-spacing="{sp}"{turn}{" font-style=" + chr(34) + "italic" + chr(34) if italic else ""}>{body}</text>')
        if to:
            tx, ty = v.xy(*to); marks.append(line_to_box(tx, ty, x - w / 2, y - step * len(rows) / 2, x + w / 2, y + step * len(rows) / 2, ink, 0.0))
    g = lambda c, extra="": f'<g font-family="{font}" fill="{c}" stroke="{c}" stroke-width="{st["halo"]}" stroke-linejoin="round"{extra}>' + "".join(texts) + "</g>"
    return "\n".join(marks + [g(st["paper"]), g(st["land"], f' clip-path="url(#{lid}-clip)"'), f'<g font-family="{font}" fill="{col}">' + "".join(texts) + "</g>"])


def area_lines(v, areas):
    """The lines drawn from the names of AREAS, roughly: the places' names keep off them."""
    out = []
    for text, lat, lon, size, sp, _, _, to in areas:
        if to:
            (x, y), (tx, ty) = v.xy(lat, lon), v.xy(*to); w = max(est_w(t, size, caps=True, spacing=sp) for t in text.split("\n")) / 2 + 3
            f = min(1, w / abs(tx - x)) if tx != x else 0; out.append(((x + (tx - x) * f, y + (ty - y) * f), (tx, ty)))
    return out


def line_to_box(x, y, x0, y0, x1, y1, ink, gap=4.6):
    """A thin line from a mark towards the middle of a label's box, ending just short of it."""
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; dx, dy = cx - x, cy - y; d = math.hypot(dx, dy) or 1
    f = max(min((x0 - x) / dx, (x1 - x) / dx) if dx else 0, min((y0 - y) / dy, (y1 - y) / dy) if dy else 0)   # where the line enters the box
    end = max(d * f - 3.0, 0)
    if end <= gap + 5:      # a line so short is only a speck
        return ""
    return f'<line x1="{x + dx * gap / d:.1f}" y1="{y + dy * gap / d:.1f}" x2="{x + dx * end / d:.1f}" y2="{y + dy * end / d:.1f}" stroke="{ink}" stroke-width="0.7"/>'


def leader(x, y, tx, ty, a, size, w, ink, nl=1):
    """The line from a mark to its label: it aims at the label's middle."""
    x0 = tx if a == "start" else (tx - w if a == "end" else tx - w / 2)
    return line_to_box(x, y, x0, ty - 0.68 * size, x0 + w, ty + 0.12 * size + LEAD * size * (nl - 1), ink)


def text_el(x, y, a, size, text, ink, font, italic=True, extra=""):
    st = ' font-style="italic"' if italic else ""
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{a}" font-size="{size}"{st} font-family="{font}" fill="{ink}"{extra}>{escape(text)}</text>'


# ---------- textPath route names ----------
def along(P, s0, length):
    s = arclen(P)
    return [p for p, si in zip(P, s) if s0 <= si <= s0 + length]


def route_name_path(P, frac, side, text, size):
    """A smooth stretch of the route, upright, shifted to one side; returns (points, boxes)."""
    s = arclen(P); L = s[-1]; w = est_w(text, size) * 1.12 + 6
    seg = along(P, frac * L, w * 1.3 + 40)
    if len(seg) < 2:
        return None, []
    if seg[-1][0] < seg[0][0]:      # keep the text upright
        seg = seg[::-1]
    shift = 5.0 if side == "above" else -(5.0 + 0.72 * size)
    # "above" = up-normal of the reading direction: (ty, -tx)
    sh = []
    for i, p in enumerate(seg):
        a = seg[max(i - 1, 0)]; b = seg[min(i + 1, len(seg) - 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]; n = math.hypot(dx, dy) or 1
        ux, uy = dy / n, -dx / n
        sh.append((p[0] + ux * shift, p[1] + uy * shift))
    # boxes: one per ~size px of text, each a rotated box from the baseline up
    boxes, ss = [], arclen(sh)
    k = 0
    while k < len(sh) - 1 and ss[k] < w:
        j = k
        while j < len(sh) - 1 and ss[j] - ss[k] < size:
            j += 1
        a, b = sh[k], sh[j]
        dx, dy = b[0] - a[0], b[1] - a[1]; n = math.hypot(dx, dy) or 1
        ux, uy = dy / n, -dx / n
        lo, hi = -0.25 * size - 1, 0.75 * size + 1
        boxes.append([(a[0] + ux * hi, a[1] + uy * hi), (b[0] + ux * hi, b[1] + uy * hi),
                      (b[0] + ux * lo, b[1] + uy * lo), (a[0] + ux * lo, a[1] + uy * lo)])
        k = j
    return sh, boxes


def point_at(P, frac):
    s = arclen(P); t = frac * s[-1]
    for p, si in zip(P, s):
        if si >= t:
            return p
    return P[-1]


# ---------- the A4 drawing ----------
def stipple_defs(ink):
    return (f'<pattern id="stip" width="5" height="5" patternUnits="userSpaceOnUse">'
            f'<circle cx="1.2" cy="1.4" r="0.5" fill="{ink}" opacity="0.45"/><circle cx="3.9" cy="3.6" r="0.45" fill="{ink}" opacity="0.35"/><circle cx="2.6" cy="0.2" r="0.35" fill="{ink}" opacity="0.25"/></pattern>'
            f'<pattern id="stip2" width="7" height="7" patternUnits="userSpaceOnUse">'
            f'<circle cx="2" cy="3" r="0.45" fill="{ink}" opacity="0.30"/></pattern>')


def enclosed_mask(mid, v):
    polys = " ".join("M" + "L".join("%.1f,%.1f" % v.xy(lat, lon) for lon, lat in P) + "Z" for P in ENCLOSED)
    return (f'<mask id="{mid}" maskUnits="userSpaceOnUse" x="-100" y="-100" width="5000" height="5000">'
            f'<rect x="-100" y="-100" width="5000" height="5000" fill="white"/><path d="{polys}" fill="black"/></mask>')


def sea_and_land(st, lid, v, wl, mid, texture, coast_w):
    """Water lines (outer ones masked off the enclosed seas), land, texture, coast."""
    ink, paper = st["ink"], st["paper"]
    o = []
    for k, (w, op) in enumerate(wl):
        m = f' mask="url(#{mid})"' if k < len(wl) - 1 else ""
        o.append(f'<g{m}><use href="#{lid}" fill="none" stroke="{ink}" stroke-width="{2 * w + 0.9}" opacity="{op}" stroke-linejoin="round"/>'
                 f'<use href="#{lid}" fill="none" stroke="{paper}" stroke-width="{2 * w}" stroke-linejoin="round"/></g>')
    o.append(f'<use href="#{lid}" fill="{st["land"]}" stroke="none" fill-rule="evenodd"/>')
    if texture:
        o.append(f'<g clip-path="url(#{lid}-clip)"><use href="#{lid}" fill="none" stroke="url(#stip)" stroke-width="{14 * (v.s / S) ** 0.3:.1f}" stroke-linejoin="round"/></g>')
    o.append(f'<use href="#{lid}" fill="none" stroke="{ink}" stroke-width="{coast_w}" stroke-linejoin="round"/>')
    return "\n".join(o)


def label_layers(st, lid, labels, font, size_bold):
    """labels: [(x, y, anchor, size, text, italic, colour)]. Halos in paper at sea and land colour on land,
    under every label's ink, so no halo cuts into a neighbour."""
    def group(stroke, fill, w, extra=""):
        g = [f'<g font-family="{font}" stroke="{stroke}" stroke-width="{w}" stroke-linejoin="round" fill="{fill}"{extra}>']
        for x, y, a, size, text, italic, col in labels:
            st_ = ' font-style="italic"' if italic else ""
            fc = f' fill="{col}"' if fill == "INK" else ""
            sc = f' stroke="{col}"' if stroke == "INK" else ""
            if "\n" in text:
                body = "".join(f'<tspan x="{x:.1f}" dy="{0 if k == 0 else LEAD * size:.1f}">{escape(t)}</tspan>' for k, t in enumerate(text.split("\n")))
            else:
                body = escape(text)
            g.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{a}" font-size="{size}"{st_}{fc}{sc}>{body}</text>')
        g.append('</g>')
        return "\n".join(g).replace('fill="INK"', "").replace('stroke="INK"', "")
    h = st["halo"]
    return "\n".join([group(st["paper"], st["paper"], h),
                      group(st["land"], st["land"], h, f' clip-path="url(#{lid}-clip)"'),
                      group("INK", "INK", st["label_stroke"])])


# What belongs to this map alone; map_L2.py sets its own.
GRAT_LONS = range(-30, 95, 10)
SEA_LABELS = (("ŌCEANUS", -12.0, -14.5), ("ATLANTICUS", -15.0, -14.5), ("ŌCEANUS ", 19.5, 64.9), ("ARABICUS", 17.3, 64.9))
CART_TEXT = ("Liber Prīmus", "Lūsītānōrum nāvigātiōnēs", "ā Septā captā ad Gammæ reditum")
INLAND = ("Zairēs", "Ambasse", 6)   # a short overland stretch between two marks, and its route
CLOSE = {6: 6.4}   # routes kept further off the coast than COAST_C
INSET_ROUNDELS = {}   # inset -> [(route, near (lat, lon))]: numbers drawn in an inset
CHEV_INSETS = {"III"}   # insets with direction chevrons
INSET_NUMS = "I–III"
INDEX_SHORT = {}   # words shortened in the index only
TROPIC_AT = {}   # a tropic's name -> the longitude where it starts, if not at the left edge
CART_TOP = True   # the title in the top right corner, else the bottom right
LUS_END = (42.0, -8.0)   # where the leader from Lūsītānia ends
INDEX_Y, INDEX_COLS = 368.0, (0, 288, 620, 842)   # the index of places on the facing page
OVERLAND = 4   # the route whose overland legs have their own line in the key
CALLS = {0: ["Zairēs"], 6: ["Zairēs"], 2: ["Aquātiō\nSānctī Blasiī", "Bona signa", "Mosambīcum", "Mombāza", "Melinde"],
         3: ["Melinde", "Zanzibar", "Mosambīcum", "Aquātiō\nSānctī Blasiī"], 5: ["Sofāla"]}


def touch(P, dots, reach):
    """P moved so that it passes through each dot; the shift fades out over reach px, or runs on to the next dot if that is near."""
    s = arclen(P); A = []
    for d in dots:
        j = min(range(len(P)), key=lambda k: math.hypot(P[k][0] - d[0], P[k][1] - d[1]))
        A.append((s[j], d[0] - P[j][0], d[1] - P[j][1]))
    A.sort(); B = []
    for k, a in enumerate(A):
        if k == 0 or a[0] - A[k - 1][0] > 2 * reach:
            B.append((a[0] - reach, 0.0, 0.0))
        B.append(a)
        if k == len(A) - 1 or A[k + 1][0] - a[0] > 2 * reach:
            B.append((a[0] + reach, 0.0, 0.0))
    out = []
    for p, t in zip(P, s):
        dx = dy = 0.0
        for a, b in zip(B, B[1:]):
            if a[0] <= t <= b[0] and b[0] > a[0]:
                f = (t - a[0]) / (b[0] - a[0]); f = f * f * (3 - 2 * f)
                dx, dy = a[1] + (b[1] - a[1]) * f, a[2] + (b[2] - a[2]) * f
        out.append((p[0] + dx, p[1] + dy) + tuple(p[2:]))
    return out


def build_a4(rings, pls, texture=False, route_names="path", grey=False, report=None):
    st = A4
    ink, paper, font = st["ink"], st["paper"], st["font"]
    size = st["label_size"]
    by = {p["label"]: p for p in pls}
    in_inset = {n: ins for ins in INSETS for n in ins["places"]}
    o_defs, o = [], []
    rep = report if report is not None else {}

    # ---- main map land ----
    land_main = land_d(rings, MAIN, LON0 - 8, LON1 + 8, LAT0 - 8, LAT1 + 8)
    o_defs.append(f'<path id="land" d="{land_main}"/><clipPath id="land-clip"><use href="#land" clip-rule="evenodd"/></clipPath>')
    o_defs.append(enclosed_mask("encl", MAIN))
    o_defs.append(f'<clipPath id="frame"><rect x="{M}" y="{M}" width="{W}" height="{H}"/></clipPath>')
    if texture:
        o_defs.append(stipple_defs(ink))

    lines = route_lines(MAIN)
    cidx = CoastIndex(rings, MAIN, LON0 - 2, LON1 + 2, LAT0 - 2, LAT1 + 2)
    for i in lines:
        ports = ports_of(ROUTES[i][4], MAIN, cidx)
        lines[i] = clear_coast(lines[i], cidx, CLOSE.get(i, COAST_C), ports, LAND_LEGS.get(i, frozenset()))
    D_ = {p["label"]: MAIN.xy(float(p["lat"]), float(p["lon"])) for p in pls}
    for i, stops in CALLS.items():   # A11: the lines touch the dots of the places where Maffei has them stop
        lines[i] = touch(lines[i], [D_[n] for n in stops], 18.0)
        lines[i] = clear_coast(lines[i], cidx, 3.0, [D_[n] for n in stops], LAND_LEGS.get(i, frozenset()), taper=7.0)
        lines[i] = touch(lines[i], [D_[n] for n in stops], 5.0)
    rep["route samples too near a coast"] = [f"{ROUTES[i][0]}: {coast_report(lines[i], cidx, COAST_C, ports_of(ROUTES[i][4], MAIN, cidx), LAND_LEGS.get(i, frozenset()))}" for i in lines]
    col_of = (lambda i: "#000") if grey else (lambda i: A4_ROUTES[i][0])

    o.append(f'<rect x="0" y="0" width="{W + 2 * M + 40}" height="{H + 2 * M + 40}" fill="{paper}"/>')
    o.append('<g clip-path="url(#frame)">')
    for lon in GRAT_LONS:
        o.append(f'<path d="{poly([(LAT0, lon), (LAT1, lon)])}" stroke="{st["grat"]}" stroke-width="0.5" fill="none"/>')
    for lat in range(-40, 46, 10):
        o.append(f'<path d="{poly([(lat, LON0), (lat, LON1)])}" stroke="{st["grat"]}" stroke-width="0.5" fill="none"/>')
    o.append(sea_and_land(st, "land", MAIN, st["waterlines"], "encl", texture, 1.0))
    for lat in (23.44, 0, -23.44):
        o.append(f'<path d="{poly([(lat, LON0), (lat, LON1)])}" stroke="{ink}" stroke-width="0.6" stroke-dasharray="5 3" fill="none" opacity="0.6"/>')

    # ---- the collision space for the main map ----
    space = Space((M, M, M + W, M + H))
    inset_boxes = []
    for ins in INSETS:
        x, y = MAIN.xy(ins["at"][0], ins["at"][1])
        w = (ins["lon1"] - ins["lon0"]) * ins["s"]; h = (ins["lat1"] - ins["lat0"]) * ins["s"]
        ins["box"] = (x, y, x + w, y + h)
        inset_boxes.append(ins)
        # its area on the main map
        ax0, ay0 = MAIN.xy(ins["lat1"], ins["lon0"]); ax1, ay1 = MAIN.xy(ins["lat0"], ins["lon1"])
        ins["area"] = (ax0, ay0, ax1, ay1)
        space.add("frame", ins["num"], [rect(ax0 - 1, ay0 - 1, ax1 + 1, ay1 + 1)])
    # cartouche
    ck = 0.75
    cw, ch = 340 * ck, CART["h"]
    cx0 = M + W - cw - 12; cy0 = M + 14 if CART_TOP else M + H - ch - 14
    space.add("cartouche", "cartouche", [rect(cx0 - 4, cy0 - 4, cx0 + cw + 4, cy0 + ch + 4)])
    # marks
    for p in pls:
        x, y = MAIN.xy(float(p["lat"]), float(p["lon"]))
        if p["label"] in ("Madagascar", "Ceilānum"):
            continue
        if p["label"] in NO_DOT:
            continue
        if p["label"] in in_inset or p["label"] in AREA_NAMES:
            continue
        r = 3.2
        space.add("mark", p["label"], mark_poly(x, y, r))
    # tropic labels: at the map's left inner edge, as in A4-A6; the routes keep clear of them
    trop = []
    for lat, nm in ((23.44, "Tropicus Cancrī"), (0, "Æquātor"), (-23.44, "Tropicus Capricornī")):
        x, y = MAIN.xy(lat, TROPIC_AT.get(nm, LON0 + 0.6))
        box = text_box(x, y - 4, "start", 12, est_w(nm, 12))
        space.add("tropic", nm, [box]); trop.append((x, y - 4, nm))
        near = box_near_lines(box, list(lines.values()), 3.0)
        rep.setdefault("tropics", []).append(f"{nm}: at the left edge; a route within 3 px: {near}")
    # region labels
    reg_labels = []
    polys = land_polys(rings, MAIN, 25, 65, 5, 40)
    gulf_out = []
    for lab in GULFS:
        best = fit_gulf(lab, polys, list(lines.values()), space)
        if best is None:
            rep.setdefault("gulf not placed", []).append(lab)
            continue
        (rh, _, _, _, _), size_, sp_, off_, P_, boxes_, along_ = best
        space.add("region", lab, boxes_)
        gulf_out.append((lab, size_, sp_, P_, along_))
        rep.setdefault("gulfs", []).append(f"{lab}: size {size_}, spacing {sp_}, shift {off_} px, along {along_} px, route samples within 3 px 0")
    for lab, lat, lon, rs, sp in REGIONS:
        if lab in GULFS or lab in LAND_FIT or lab in SEA_FIT:
            continue
        lat, lon = A4_REGION_MOVE.get(lab, (lat, lon)); rs, sp = REGION_SIZE.get(lab, (rs, sp))
        x, y = MAIN.xy(lat, lon)
        rot = REGION_ROT_A4.get(lab, 0)
        w = est_w(lab, rs, caps=True, spacing=sp)
        space.add("region", lab, [text_box(x, y, "middle", rs, w, rot)])
        reg_labels.append((lab, x, y, rs, sp, rot))
        rep.setdefault("region labels near routes", []).append(f"{lab}: route samples within 3 px {box_near_lines(text_box(x, y, 'middle', rs, w, rot), list(lines.values()), 3.0)}")
    polys_w = land_polys(rings, MAIN, -20, 85, -45, 48)
    for lab, spec in list(SEA_FIT.items()) + list(LAND_FIT.items()):
        pref, area, sizes, sps = spec
        best = fit_flat(lab, pref, area, sizes, sps, polys_w, list(lines.values()), space, lab in LAND_FIT)
        if best is None:
            rep.setdefault("label not placed", []).append(lab)
            continue
        _, lab_, x, y, size_, sp_, box, lat_, lon_ = best
        space.add("region", lab, [box])
        reg_labels.append((lab, x, y, size_, sp_, 0))
        rep.setdefault("fitted", []).append(f"{lab}: {lat_:.2f} N, {lon_:.2f} E, size {size_}, spacing {sp_}")
    for lab, lat, lon in SEA_LABELS:   # A11: two lines between Gama's two routes
        x, y = MAIN.xy(lat, lon); box = text_box(x, y, "middle", 17, est_w(lab, 17, caps=True, spacing=6)) if lon < 0 else text_box(x, y, "middle", 13.5, est_w(lab, 13.5, caps=True, spacing=3))
        space.add("region", lab, [box]); reg_labels.append((lab, x, y, 17, 6, 0) if lon < 0 else (lab, x, y, 13.5, 3, 0))
        rep.setdefault("fitted", []).append(f"{lab}: fixed at {lat} N, {lon} E; a route within 3 px: {box_near_lines(box, list(lines.values()), 3.0)}")
    # route names or roundels
    rn_out = []
    if route_names == "path":
        for i, frac, side, text in ROUTE_NAMES:
            sh, boxes = route_name_path(lines[i], frac, side, text, 13.5)
            space.add("route", text, boxes)
            rn_out.append((i, sh, text))
    else:
        for i, frac in ROUNDELS:
            tx_, ty_ = MAIN.xy(*frac)
            p = min(lines[i], key=lambda q: (q[0] - tx_) ** 2 + (q[1] - ty_) ** 2)
            space.add("route", f"roundel {ROUTE_NO[i]}", [rect(p[0] - 10, p[1] - 10, p[0] + 10, p[1] + 10)])
            rn_out.append((i, p, None))
    draw_areas(st, "land", MAIN, AREAS, space)      # drawn later; here only to keep the numerals and the places' names off them
    # inset numerals on the main map
    for ins in INSETS:
        ax0, ay0, ax1, ay1 = ins["area"]
        nw = est_w(SHOWN.get(ins["num"], ins["num"]), 15, caps=True)
        spots = ((ax0 - 8, ay0 - 5, "end"), (ax1 + 8, ay0 - 5, "start"), (ax0 - 8, ay1 + 17, "end"), (ax1 + 8, ay1 + 17, "start"),
                           (ax0 + 4, ay0 - 7, "start"), (ax0 + 4, ay1 + 19, "start"))
        for nx, ny, na in spots[ins.get("numside", 0):] + spots[:ins.get("numside", 0)]:   # numside: the corner tried first
            box = text_box(nx, ny, na, 15, nw)
            xs_ = [q[0] for q in box]; ys_ = [q[1] for q in box]
            box = rect(min(xs_) - 4, min(ys_) - 3, max(xs_) + 4, max(ys_) + 3)
            if not space.hits([box]) and inside(box, space.bounds):
                break
        ins["numpos"] = (nx, ny, na, box)
        space.add("numeral", ins["num"], [box])
    # place labels
    items = []
    for p in pls:
        if p["label"] in in_inset or p["label"] in AREA_NAMES:
            continue
        x, y = MAIN.xy(float(p["lat"]), float(p["lon"]))
        text = p["label"]
        big = p["label"] in ("Madagascar", "Ceilānum")
        if big:
            bx, by_ = BIG_POS.get(p["label"], (0, 0))
            space.add("place", p["label"], [text_box(x + bx, y + by_, "middle", size + BIG_UP.get(p["label"], 0), est_w(text, size + BIG_UP.get(p["label"], 0)))])
            continue
        items.append((p["label"], x, y, size, text, default_pos(p)))
    if report is not None and "first" not in rep:
        # the check with every label where the TSV puts it, before any is moved
        s0 = Space(space.bounds); s0.items = list(space.items)
        for name, x, y, sz, text, d in items:
            s0.add("place", name, [text_box(x + d[0], y + d[1], d[2], sz, est_w(text, sz))])
        rep["first"] = s0.check()
    fixed = {k: (v[0], v[1], v[2], False) for k, v in A4_POS.items()}
    fixed.update({k: (v[0], v[1], v[2], True) for k, v in A4_LEADER.items()})
    PANEL["coast"] = labels.segments(land_main); PANEL["lines"] = area_lines(MAIN, AREAS); PANEL["arrows"] = []      # here the arrows are drawn afterwards, clear of the names
    PANEL["frames"] = [s for ins in INSETS for (a, b, c, d) in [ins["area"]] for s in (((a, b), (c, b)), ((c, b), (c, d)), ((c, d), (a, d)), ((a, d), (a, b)))]
    pos = place_labels(space, items, list(lines.values()), fixed)
    rep["LABELS main"] = PANEL["report"]
    rep["main"] = space.check()
    under = []
    for ins in INSETS:
        x0, y0, x1, y1 = ins["box"]
        for i, P in lines.items():
            n = 0
            if n:
                under.append(f"route {ROUTES[i][0]}: {n} samples under inset {ins['num']}")

    # ---- draw main-map contents ----
    for k, (lab, size_, sp_, P_, along_) in enumerate(gulf_out):
        o_defs.append(f'<path id="gulf{k}" d="{pl(shear(P_, back=True))}"/>')
        o.append(f'<text class="sea" transform="{shear(P_)}" font-size="{size_}" letter-spacing="{sp_}" fill="{st["region_col"]}" font-family="{font}" font-style="italic" opacity="0.85" text-anchor="middle">'
                 f'<textPath href="#gulf{k}" startOffset="{arclen(P_)[-1] / 2 + along_:.1f}">{lab}</textPath></text>')
    for lab, x, y, rs, sp, rot in reg_labels:
        tr = f' transform="rotate({rot} {x:.1f} {y:.1f})"' if rot else ""
        sea = lab.startswith(("ŌCEANUS", "ATLANTICUS", "MARE", "SINUS", "ARABICUS"))
        if sea:
            tr = f' transform="{shear([(x - 1, y), (x, y), (x + 1, y)])}"'
        o.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="middle" font-size="{rs}" letter-spacing="{sp}" fill="{st["region_col"]}" font-family="{font}" font-style="{"italic" if sea else "normal"}" opacity="0.85"{tr}>{spaced(lab, rs)}</text>')
    for lab, x, y, rs, sp, rot in reg_labels:
        if lab == "LŪSĪTĀNIA":   # A11: a leader onto Portuguese soil, so the name does not read as the sea's
            ex, ey = MAIN.xy(*LUS_END); hw = est_w(lab, rs, caps=True, spacing=sp) / 2
            o.append(f'<path class="lusleader" d="M{x + hw - 8:.1f},{y - 4.8:.1f}L{ex:.1f},{ey:.1f}" stroke="{ink}" stroke-width="0.8" fill="none"/>')
    o.append(draw_routes(lines, "#000" if grey else None))
    if INLAND:
        (ax, ay), (bx, by) = D_[INLAND[0]], D_[INLAND[1]]   # Cānus, second voyage: overland to the king (L1.21; the city named L1.26)
        nd = 3   # dots between the two marks, clear of both
        o.append("".join(f'<circle cx="{ax + (bx - ax) * f:.1f}" cy="{ay + (by - ay) * f:.1f}" r="{(ROUTE_W + 0.9) / 2:.2f}" fill="{col_of(INLAND[2])}"/>'
                         for f in ((6.8 + k * (math.hypot(bx - ax, by - ay) - 13) / (nd - 1)) / math.hypot(bx - ax, by - ay) for k in range(nd))))
    avoid = [ins["area"] for ins in INSETS]
    avoid += [(p[0] - 16, p[1] - 16, p[0] + 16, p[1] + 16) for _, p, _ in rn_out] if route_names != "path" else []
    lab_boxes = [(min(q[0] for q in b_), min(q[1] for q in b_), max(q[0] for q in b_), max(q[1] for q in b_)) for k_, _, bs_ in space.items if k_ in ("place", "region", "tropic", "numeral", "cartouche") for b_ in bs_]
    dots = [MAIN.xy(float(p["lat"]), float(p["lon"])) for p in pls if p["label"] not in NO_DOT]
    rep["arrows"] = []
    o.append(chevrons(lines, grey, avoid, (M, M, M + W, M + H), lab_boxes, dots, rep["arrows"]))
    if route_names == "path":
        for i, sh, text in rn_out:
            o_defs.append(f'<path id="rn{i}" d="{pl(sh)}"/>')
            o.append(f'<text font-size="13.5" font-style="italic" font-family="{font}" fill="{col_of(i)}" stroke="{paper}" stroke-width="3.2" paint-order="stroke" stroke-linejoin="round" letter-spacing="0.3"><textPath href="#rn{i}" startOffset="3">{escape(text)}</textPath></text>')
    else:
        for i, p, _ in rn_out:
            n = ROUTE_NO[i]
            o.append(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="9" fill="{paper}" stroke="{col_of(i)}" stroke-width="1.6"/>'
                     f'<text x="{p[0]:.1f}" y="{p[1] + 4.6:.1f}" text-anchor="middle" font-size="13" font-weight="600" font-family="{font}" fill="{col_of(i)}">{n}</text>')
    for x, y, nm in trop:
        o.append(text_el(x, y, "start", 12, nm, ink, font, extra=' opacity="0.8"'))
    # inset areas
    for ins in INSETS:
        ax0, ay0, ax1, ay1 = ins["area"]
        o.append(f'<rect x="{ax0:.1f}" y="{ay0:.1f}" width="{ax1 - ax0:.1f}" height="{ay1 - ay0:.1f}" fill="none" stroke="{ink}" stroke-width="0.8"/>')
        nx, ny, na, nb = ins["numpos"]
        bx0, by0 = min(q[0] for q in nb), min(q[1] for q in nb); bx1, by1 = max(q[0] for q in nb), max(q[1] for q in nb)
        o.append(f'<rect x="{bx0:.1f}" y="{by0:.1f}" width="{bx1 - bx0:.1f}" height="{by1 - by0:.1f}" fill="{paper}" stroke="{ink}" stroke-width="0.6"/>'
                 f'<text x="{(bx0 + bx1) / 2:.1f}" y="{ny:.1f}" text-anchor="middle" font-size="15" font-family="{font}" fill="{ink}">{SHOWN.get(ins["num"], ins["num"])}</text>')
    # marks: one kind; hollow when inferred
    labs = []
    for p in pls:
        x, y = MAIN.xy(float(p["lat"]), float(p["lon"]))
        inf = p["inferred"] == "1"
        if p["label"] in in_inset or p["label"] in AREA_NAMES:      # a close-up's places stand only there
            continue
        if p["label"] in ("Madagascar", "Ceilānum"):
            bx, by_ = BIG_POS.get(p["label"], (0, 0))
            labs.append((x + bx, y + by_, "middle", size + BIG_UP.get(p["label"], 0), p["label"], True, ink))
            continue
        r = 2.9
        if p["label"] in RING:
            o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{paper}"/>')
        if p["label"] not in NO_DOT:
            o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{paper if inf else ink}" stroke="{ink}" stroke-width="1"/>')
        if p["label"] in pos:
            tx, ty, a, lead = pos[p["label"]]
            text = p["label"]
            if lead:
                o.append(leader(x, y, tx, ty, a, size, est_w(text, size), ink, text.count("\n") + 1))
            labs.append((tx, ty, a, size, text, True, ink))
    o.append(draw_areas(st, "land", MAIN, AREAS))
    o.append(label_layers(st, "land", labs, font, True))
    o.append('</g>')

    # ---- the insets ----

    o.append(neatline_a4(st))
    # cartouche
    o.append(f'<g font-family="{font}" fill="{ink}" text-anchor="middle">')
    o.append(f'<rect x="{cx0:.1f}" y="{cy0:.1f}" width="{cw:.1f}" height="{ch:.1f}" fill="{paper}" stroke="{ink}" stroke-width="0.8"/>')
    o.append(f'<rect x="{cx0 + 4:.1f}" y="{cy0 + 4:.1f}" width="{cw - 8:.1f}" height="{ch - 8:.1f}" fill="none" stroke="{ink}" stroke-width="0.4"/>')
    mx = cx0 + cw / 2
    b1, b2, b3 = CART["base"]
    o.append(f'<text x="{mx:.1f}" y="{cy0 + b1:.1f}" font-size="23" letter-spacing="0.5">{CART_TEXT[0]}</text>')
    o.append(f'<text x="{mx:.1f}" y="{cy0 + b2:.1f}" font-size="15.5" font-style="italic">{CART_TEXT[1]}</text>')
    o.append(f'<text x="{mx:.1f}" y="{cy0 + b3:.1f}" font-size="{min(14.5, 14.5 * (cw - 24) / est_w(CART_TEXT[2], 14.5)):.1f}" font-style="italic">{CART_TEXT[2]}</text>')
    o.append('</g>')

    x0, y0 = 8, 8; TW, TH = M + W + 18 - x0, M + H + 18 - y0
    head = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0} {y0} {TW:.1f} {TH:.1f}" width="{TW * PT:.1f}pt" height="{TH * PT:.1f}pt">',
            "<defs>" + "\n".join(o_defs) + "</defs>"]
    print("map page, pt:", round(TW * PT, 1), round(TH * PT, 1))
    return "\n".join(head + o + ["</svg>"])


ISLAND_SEA = []  # polygons (lon, lat) of sea to clear of the land file's own coast before the islands are drawn
ISLANDS = []     # rings of islands the land file joins to the mainland (osm_islands.py), drawn in the close-ups
CHANNEL = 1.7    # half the least width of the water shown between such an island and the land


def draw_islands(st, lid, v, ins, coast_w):
    """The islands of ISLANDS cut out of the land: a channel round each, with a bank on the land's side, then the island."""
    d = land_d(ISLANDS, v, ins["lon0"], ins["lon1"], ins["lat0"], ins["lat1"], tol=0.5)
    if not d:
        return ""
    ink, paper, w = st["ink"], st["paper"], 2 * CHANNEL + coast_w
    line = f'<path d="{d}" fill="none" stroke-linejoin="round" stroke'
    sea = "".join("M" + "L".join("%.1f,%.1f" % v.xy(lat, lon) for lon, lat in P) + "Z" for P in ISLAND_SEA)
    return (f'<path d="{sea}" fill="{paper}"/><g clip-path="url(#{lid}-clip)">{line}="{ink}" stroke-width="{w + 1.6 * coast_w:.2f}"/></g>{line}="{paper}" stroke-width="{w:.2f}"/>'
            f'<path d="{d}" fill="{st["land"]}" stroke="{ink}" stroke-width="{0.8 * coast_w:.2f}" stroke-linejoin="round"/>')


def draw_inset(ins, rings, pls, st, texture, grey, o_defs, rep):
    ink, paper, font = st["ink"], st["paper"], st["font"]
    coarse = rings       # the routes keep clear of this coast: the finer one's islets would bend them
    if FINE:
        rings = crop(FINE, ins, 60 / ins["s"])
    x0, y0, x1, y1 = ins["box"]
    v = View(ins["lon0"], ins["lat1"], ins["s"], x0, y0, x1 - x0, y1 - y0)
    num = ins["num"]; lid = f"land{num}"
    d = land_d(rings, v, ins["lon0"] - 3, ins["lon1"] + 3, ins["lat0"] - 3, ins["lat1"] + 3, tol=1.0)
    o_defs.append(f'<path id="{lid}" d="{d}"/><clipPath id="{lid}-clip"><use href="#{lid}" clip-rule="evenodd"/></clipPath>')
    o_defs.append(f'<clipPath id="clip{num}"><rect x="{x0:.1f}" y="{y0:.1f}" width="{x1 - x0:.1f}" height="{y1 - y0:.1f}"/></clipPath>')
    o_defs.append(enclosed_mask(f"encl{num}", v))
    o = []
    o.append(f'<rect x="{x0 - 5:.1f}" y="{y0 - 5:.1f}" width="{x1 - x0 + 10:.1f}" height="{y1 - y0 + 10:.1f}" fill="{paper}" stroke="{ink}" stroke-width="1.3"/>')
    o.append(f'<g clip-path="url(#clip{num})">')
    o.append(f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{x1 - x0:.1f}" height="{y1 - y0:.1f}" fill="{paper}"/>')
    o.append(sea_and_land(st, lid, v, st["waterlines"], f"encl{num}", texture, 1.1))
    o.append(draw_islands(st, lid, v, ins, 1.1))
    lanes = INSET_LANES.get(num, {})
    lines = {i: offset(sample_route(r[4], v, 30), lanes.get(i, (A4_ROUTES[i][2],))[0]) for i, r in enumerate(ROUTES)}
    cidx = CoastIndex(coarse, v, ins["lon0"] - 2, ins["lon1"] + 2, ins["lat0"] - 2, ins["lat1"] + 2)
    for i in lines:
        lines[i] = clear_coast(lines[i], cidx, lanes.get(i, (0, COAST_C_INSET))[1], ports_of(ROUTES[i][4], v, cidx), LAND_LEGS.get(i, frozenset()))
    rep[f"inset {num}: route samples too near a coast"] = [f"{ROUTES[i][0]}: {coast_report(lines[i], cidx, COAST_C_INSET, ports_of(ROUTES[i][4], v, cidx), LAND_LEGS.get(i, frozenset()), (x0, y0, x1, y1))}" for i in lines]
    o.append(draw_routes(lines, "#000" if grey else None, INSET_ROUTE_W.get(num)))
    PANEL["arrows"] = []
    if num in CHEV_INSETS:   # A10: direction chevrons, only here, where Covillānius doubles back
        for i, P in lines.items():
            col = "#000" if grey else A4_ROUTES[i][0]; acc = 0.0; nxt = 24.0
            for j in range(1, len(P) - 1):
                acc += math.hypot(P[j][0] - P[j - 1][0], P[j][1] - P[j - 1][1])
                if acc < nxt:
                    continue
                x, y = P[j][0], P[j][1]
                if not (x0 + 12 < x < x1 - 12 and y0 + 12 < y < y1 - 12) or P[j][2] in LAND_LEGS.get(i, ()):
                    continue
                nxt = acc + 62.0; PANEL["arrows"].append((x, y))
                ux, uy = P[j + 1][0] - P[j - 1][0], P[j + 1][1] - P[j - 1][1]; n_ = math.hypot(ux, uy) or 1
                ux, uy = ux / n_, uy / n_
                o.append(f'<path d="M{x - 3 * ux + 3.2 * uy:.1f},{y - 3 * uy - 3.2 * ux:.1f}L{x + 2 * ux:.1f},{y + 2 * uy:.1f}L{x - 3 * ux - 3.2 * uy:.1f},{y - 3 * uy + 3.2 * ux:.1f}" fill="none" stroke="{col}" stroke-width="1.4" stroke-linejoin="miter"/>')
    space = Space((x0 + 2, y0 + 2, x1 - 2, y1 - 2))
    space.add("numeral", num, [rect(x0 + 2, y0 + 2, x0 + 30, y0 + 24)])
    for i, near in INSET_ROUNDELS.get(num, ()):
        tx_, ty_ = v.xy(*near); p = min(lines[i], key=lambda q: (q[0] - tx_) ** 2 + (q[1] - ty_) ** 2); col = "#000" if grey else A4_ROUTES[i][0]
        space.add("route", f"roundel {ROUTE_NO[i]}", [rect(p[0] - 10, p[1] - 10, p[0] + 10, p[1] + 10)])
        o.append(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="9" fill="{paper}" stroke="{col}" stroke-width="1.6"/>'
                 f'<text x="{p[0]:.1f}" y="{p[1] + 4.6:.1f}" text-anchor="middle" font-size="13" font-weight="600" font-family="{font}" fill="{col}">{ROUTE_NO[i]}</text>')
    reg_in = []
    polys_i = land_polys(rings, v, ins["lon0"] - 1, ins["lon1"] + 1, ins["lat0"] - 1, ins["lat1"] + 1)
    for lab, lat, lon, rs, sp in INSET_REGIONS.get(num, []):
        x, y = v.xy(lat, lon); w = est_w(lab, rs, caps=True, spacing=sp)
        box = text_box(x, y, "middle", rs, w)
        space.add("region", lab, [box]); reg_in.append((lab, x, y, rs, sp))
        land_ok = all(any(in_poly(c, P) for P in polys_i) for c in box) and not on_coast(box, polys_i)
        rep.setdefault(f"inset {num}: region labels", []).append(f"{lab}: wholly on land {land_ok}, route samples within 3 px {box_near_lines(box, list(lines.values()), 3.0)}")
    size = st["label_size"]; items = []; marks = []
    for p in pls:
        lat, lon = float(p["lat"]), float(p["lon"])
        if not (ins["lon0"] <= lon <= ins["lon1"] and ins["lat0"] <= lat <= ins["lat1"]):
            continue
        x, y = v.xy(lat, lon)
        if p["label"] in NO_DOT or p["label"] in AREA_NAMES:
            continue
        marks.append((x, y, p["inferred"] == "1", p["label"] in RING))
        space.add("mark", p["label"], mark_poly(x, y))
        if p["label"] in ins["places"]:
            items.append((p["label"], x, y, size, p["label"], None))
    fixed = {k: (v_[0], v_[1], v_[2], k in INSET_LEADERS) for k, v_ in A4_POS_INSET.get(num, {}).items()}
    PANEL["coast"] = labels.segments(d) + labels.segments(land_d(ISLANDS, v, ins["lon0"], ins["lon1"], ins["lat0"], ins["lat1"], tol=0.5)); PANEL["frames"] = []; PANEL["lines"] = area_lines(v, AREAS_INSET.get(num, []))
    pos = place_labels(space, items, list(lines.values()), fixed)
    rep[f"LABELS {num}"] = PANEL["report"]
    rep[f"inset {num}"] = space.check()
    labs = []
    for lab, x, y, rs, sp in reg_in:
        o.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="middle" font-size="{rs}" letter-spacing="{sp}" fill="{st["region_col"]}" font-family="{font}" opacity="0.85">{spaced(lab, rs)}</text>')
    for x, y, inf, ring in marks:
        if ring:
            o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{paper}"/>')
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.9" fill="{paper if inf else ink}" stroke="{ink}" stroke-width="1"/>')
    for name, x, y, sz, text, _ in items:
        tx, ty, a, lead = pos[name]
        if lead:
            o.append(leader(x, y, tx, ty, a, sz, est_w(text, sz), ink, text.count("\n") + 1))
        labs.append((tx, ty, a, sz, text, True, ink))
    o.append(draw_areas(st, lid, v, AREAS_INSET.get(num, [])))
    o.append(label_layers(st, lid, labs, font, True))
    # degree ticks on the inner frame
    for lon in range(math.ceil(ins["lon0"]), math.floor(ins["lon1"]) + 1):
        x = v.xy(0, lon)[0]
        o.append(f'<path d="M{x:.1f},{y0:.1f}v5M{x:.1f},{y1:.1f}v-5" stroke="{ink}" stroke-width="0.7"/>')
    for lat in range(math.ceil(ins["lat0"]), math.floor(ins["lat1"]) + 1):
        y = v.xy(lat, 0)[1]
        o.append(f'<path d="M{x0:.1f},{y:.1f}h5M{x1:.1f},{y:.1f}h-5" stroke="{ink}" stroke-width="0.7"/>')
    o.append('</g>')
    o.append(f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{x1 - x0:.1f}" height="{y1 - y0:.1f}" fill="none" stroke="{ink}" stroke-width="0.6"/>')
    o.append(f'<rect x="{x0:.1f}" y="{y0:.1f}" width="30" height="24" fill="{paper}" stroke="{ink}" stroke-width="0.6"/>')
    o.append(f'<text x="{x0 + 15:.1f}" y="{y0 + 17:.1f}" text-anchor="middle" font-size="15" font-family="{font}" fill="{ink}">{SHOWN.get(num, num)}</text>')
    return "\n".join(o)


def build_facing(rings, pls, grey=False, report=None):
    """The facing page: the three insets with the routes' key beside them, and the index below."""
    st = A4; ink, paper, font = st["ink"], st["paper"], st["font"]; o_defs, o = [], []
    rep = report if report is not None else {}
    TW, TH = PAGE_W, PAGE_H
    x, top = 12.0, 40.0
    for ins in INSETS:
        w = (ins["lon1"] - ins["lon0"]) * ins["s"]; h = (ins["lat1"] - ins["lat0"]) * ins["s"]
        ins["box"] = (x, top, x + w, top + h); x += w + 20
        o.append(draw_inset(ins, rings, pls, st, False, grey, o_defs, rep))
    key, end = key_a4(st, pls, "roundels", grey, x + 4, 22.0, INDEX_Y)
    print("facing page, units:", TW, TH, "key ends at", round(end, 1), "routes column from", round(x + 4, 1))
    head = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {TW:.1f} {TH:.1f}" width="{TW * PT:.1f}pt" height="{TH * PT:.1f}pt">',
            "<defs>" + "\n".join(o_defs) + "</defs>", f'<rect width="100%" height="100%" fill="{paper}"/>']
    o.append(f'<text x="12" y="22" font-size="17" letter-spacing="3" font-family="{font}" fill="{st["key_ink"]}">PARTĒS AMPLIUS DĒPICTÆ</text>')
    return "\n".join(head + o + [key, "</svg>"])


def neatline_a4(st):
    ink, paper, font = st["ink"], st["paper"], st["font"]
    out = []
    x0, y0, x1, y1 = M, M, M + W, M + H
    out.append(f'<rect x="{x0 - 14}" y="{y0 - 14}" width="{W + 28}" height="{H + 28}" fill="none" stroke="{ink}" stroke-width="1.6"/>')
    out.append(f'<rect x="{x0}" y="{y0}" width="{W}" height="{H}" fill="none" stroke="{ink}" stroke-width="0.8"/>')
    for lon in range(int(LON0), int(LON1), 2):
        x = xy(0, lon)[0]; fill = ink if (lon // 2) % 2 else paper
        for yy in (y0 - 7, y1):
            out.append(f'<rect x="{x:.1f}" y="{yy:.1f}" width="{2 * S}" height="7" fill="{fill}" stroke="{ink}" stroke-width="0.4"/>')
    for lat in range(2 * math.floor(LAT0 / 2), math.ceil(LAT1), 2):     # the cells at the ends cut at the frame
        top, bottom = max(xy(lat + 2, 0)[1], y0), min(xy(lat, 0)[1], y1); fill = ink if (lat // 2) % 2 else paper
        for xx in (x0 - 7, x1):
            out.append(f'<rect x="{xx:.1f}" y="{top:.1f}" width="7" height="{bottom - top:.2f}" fill="{fill}" stroke="{ink}" stroke-width="0.4"/>')
    for lon in GRAT_LONS:
        x = xy(0, lon)[0]
        out.append(f'<text x="{x:.1f}" y="{y0 - 19}" text-anchor="middle" font-size="12" fill="{ink}" font-family="{font}">{lon}</text>')
    for lat in range(-40, 46, 10):
        y = xy(lat, 0)[1]
        if not LAT0 <= lat <= LAT1:
            continue
        out.append(f'<text x="{x0 - 18}" y="{y + 4:.1f}" text-anchor="end" font-size="12" fill="{ink}" font-family="{font}">{lat}</text>')
    return "\n".join(out)


# the voyages as the key lists them: route (-1: route 4 overland), name, years
VOYAGES = [(0, "Cānus, iter prīmum", "1482–1484"), (6, "Cānus, iter alterum", "1484–1486"), (1, "Diazius", "1487–1488"), (2, "Gamma, iter", "1497–1498"),
        (3, "Gamma, reditus", "1498–1499"), (4, "Covillānius et Paiva, marī", "1487–1491"),
        (-1, "Covillānius et Paiva, terrā", "1487")]


def shorten(label):
    for a, b in INDEX_SHORT.items():
        label = label.replace(a, b)
    return label


def key_a4(st, pls, route_names, grey, rx, ry, iy):
    """The key, in Latin: the index of places (section, name, the place today) and the routes."""
    ink, font = st["key_ink"], st["font"]; soft = st["key_soft"]
    o = []
    ky = iy; M = 12.0; W = PAGE_W - 24
    o.append(f'<g font-family="{font}" fill="{ink}">')
    o.append(f'<text x="{M}" y="{ky}" font-size="17" letter-spacing="3">INDEX LOCŌRUM</text>')
    # the symbols, shown by example and explained in the caption: a place, a place inferred, an inset's area
    lx = M + 210
    o.append(f'<circle cx="{lx}" cy="{ky - 5}" r="2.9" fill="{ink}" stroke="{ink}"/>'
             f'<text x="{lx + 10}" y="{ky}" font-size="14.5">locus certus</text>')
    o.append(f'<circle cx="{lx + 130}" cy="{ky - 5}" r="2.9" fill="{st["paper"]}" stroke="{ink}"/>'
             f'<text x="{lx + 140}" y="{ky}" font-size="14.5">locus incertus</text>')
    o.append(f'<rect x="{lx + 270}" y="{ky - 12}" width="16" height="12" fill="none" stroke="{ink}" stroke-width="0.8"/>'
             f'<text x="{lx + 292}" y="{ky}" font-size="14.5">{INSET_NUMS} partēs amplius dēpictæ</text>')
    my = ky
    ordered = sorted(pls, key=lambda p: (int(p["first"].split(".")[1]), p["label"]))
    cols = 4; per = rows = math.ceil(len(ordered) / cols); cw = W / cols; rh = 25
    for i, p in enumerate(ordered):
        c, r = divmod(i, per)
        x = M + INDEX_COLS[c]; y = my + 30 + r * rh
        q = "?" if p["inferred"] == "1" else ""
        o.append(f'<text x="{x + 40:.1f}" y="{y:.1f}" font-size="13.5" text-anchor="end" fill="{soft}">{p["first"].removeprefix("L")}</text>'
                 f'<text x="{x + 50:.1f}" y="{y:.1f}" font-size="14.5"><tspan font-style="italic">{escape(shorten(p["label"].replace(chr(10), " ")))}</tspan>'
                 f'<tspan fill="{soft}"> · {escape(p["modern"])}{q}</tspan></text>')
    o.append(f'<text x="{rx}" y="{ry}" font-size="17" letter-spacing="3">ITINERA ADUMBRĀTA</text>')
    ents = VOYAGES
    for k, ent in enumerate(ents):
        if ent is None:
            continue
        i, nm, rest = ent
        x = rx; y = ry + 36 + k * 31
        ii = i if i >= 0 else OVERLAND
        col = "#000" if grey else A4_ROUTES[ii][0]
        n = ROUTE_NO[ii]
        o.append(f'<circle cx="{x + 9:.1f}" cy="{y - 5}" r="9" fill="{st["paper"]}" stroke="{col}" stroke-width="1.6"/>'
                 f'<text x="{x + 9:.1f}" y="{y - 0.4:.1f}" text-anchor="middle" font-size="13" font-weight="600" fill="{col}">{n}</text>')
        if i >= 0:
            dash = A4_ROUTES[i][1]
            da = f' stroke-dasharray="{dash}"' if dash else ""
            L = 54.0   # A10: every sample the same length, a whole number of repeats ending on a dash (pattern scaled slightly)
            if dash:
                pat = [float(t) for t in dash.split()]; per = sum(pat)
                n_ = min(range(1, 8), key=lambda m: abs(L / (m * per + pat[0]) - 1)); f_ = L / (n_ * per + pat[0])   # whole repeats + a closing dash
                da = ' stroke-dasharray="' + " ".join(f"{t * f_:.3f}" for t in pat) + '"'
            o.append(f'<path d="M{x + 24:.1f},{y - 5} h{L:g}" stroke="{col}" stroke-width="{ROUTE_W}"{da} fill="none"/>')
        else:
            r_ = (ROUTE_W + 0.9) / 2   # 14 dots, the outer edges at the same two ends as the other samples
            o.append('<g class="landdots">' + "".join(f'<circle cx="{x + 24 + r_ + k_ * (54.0 - 2 * r_) / 13:.2f}" cy="{y - 5}" r="{r_:.2f}" fill="{col}"/>' for k_ in range(14)) + "</g>")
        o.append(f'<text x="{x + 86:.1f}" y="{y:.1f}" font-size="14.5"><tspan font-style="italic">{escape(nm)}</tspan><tspan fill="{soft}"> {rest}</tspan></text>')
    fy = my + 30 + rows * rh
    o.append('</g>')
    return "\n".join(o), fy


def a3_layout_check(pls):
    """The collision check over A3 as drawn (labels where the TSV puts them), for the record."""
    space = Space((M, M, M + W, M + H))
    ccx, ccy = xy(40.5, 64); k = 0.72
    tx, ty = ccx * (1 - k) + 170 * (1 - k), ccy * (1 - k) - 44 * (1 - k)
    space.add("cartouche", "cartouche", [rect(tx + k * (ccx - 170), ty + k * (ccy - 44), tx + k * (ccx + 170), ty + k * (ccy + 42))])
    for p in pls:
        x, y = xy(float(p["lat"]), float(p["lon"]))
        if p["label"] not in ("Madagascar", "Ceilānum"):
            space.add("mark", p["label"], mark_poly(x, y, 4.6 if p["kind"] == "town" and p["inferred"] != "1" else 2.8))
    for lab, lat, lon, rs, sp in REGIONS:
        x, y = xy(lat, lon)
        space.add("region", lab, [text_box(x, y, "middle", rs, est_w(lab, rs, True, sp), REGION_ROT.get(lab, 0))])
    for (nm, lat, lon, rot, i) in (("Cānus 1482", 0.5, 3.5, -38, 0), ("Diazius 1487", -21, 9.6, 72, 1),
                                  ("Gamma 1497", -21, -29.2, 78, 2), ("Gamma, reditus 1499", -25.2, 5.5, -40, 3),
                                  ("Covillānius 1487", 36.9, 13.5, -8, 4)):
        x, y = xy(lat, lon)
        space.add("route", nm, [text_box(x, y, "start", 12.5, est_w(nm, 12.5), rot)])
    for lat, nm in ((23.44, "Tropicus Cancrī"), (0, "Æquātor"), (-23.44, "Tropicus Capricornī")):
        x, y = xy(lat, LON0 + 1)
        space.add("tropic", nm, [text_box(x, y - 4, "start", 10, est_w(nm, 10))])
    for p in pls:
        x, y = xy(float(p["lat"]), float(p["lon"]))
        big = p["label"] in ("Madagascar", "Ceilānum")
        sz = 17 if big else 14.5
        dx, dy, a = default_pos(p)
        t = p["label"] + ("?" if p["inferred"] == "1" else "")
        space.add("place", p["label"], [text_box(x + dx, y + dy, a, sz, est_w(t, sz))])
    return space.check()


if __name__ == "__main__":
    rings = raw_rings(sys.argv[1]); land = land_paths(sys.argv[1]); pls = places(sys.argv[2]); out = sys.argv[3]
    only = sys.argv[4] if len(sys.argv) > 4 else None
    if only is None:
        for k in STYLES:
            open(f"{out}/L1-map-{k}.svg", "w", encoding="utf-8").write(render(k, land, pls))
            print(k)
    bounds = red_sea_bounds(rings)
    def polyfit(xs, ys, deg):
        # least squares, by the normal equations (stdlib only)
        n = deg + 1
        A = [[sum(x ** (i + j) for x in xs) for j in range(n)] for i in range(n)]
        b = [sum(y * x ** i for x, y in zip(xs, ys)) for i in range(n)]
        for c in range(n):
            piv = max(range(c, n), key=lambda r_: abs(A[r_][c])); A[c], A[piv] = A[piv], A[c]; b[c], b[piv] = b[piv], b[c]
            for r_ in range(n):
                if r_ != c:
                    f = A[r_][c] / A[c][c]
                    A[r_] = [u - f * w for u, w in zip(A[r_], A[c])]; b[r_] -= f * b[c]
        co = [b[i] / A[i][i] for i in range(n)]
        return lambda x: sum(c_ * x ** i for i, c_ in enumerate(co))
    east = [(la, w0 + 2 / 3 * (w1 - w0)) for la, w0, w1 in bounds if 15.5 <= la <= 27.0]
    west = [(la, w0 + 1 / 3 * (w1 - w0)) for la, w0, w1 in bounds if 16.5 <= la <= 23.0]
    fe = polyfit([a for a, _ in east], [b for _, b in east], 2)
    fw = polyfit([a for a, _ in west], [b for _, b in west], 1)
    arc = [(la, fe(la)) for la in (26.0, 22.5, 19.0, 16.0)]
    GULFS["SINUS ARABICUS"] = [(31.6, 26.4), (33.2, 22.6), (34.9, 19.0), (36.6, 15.6), (38.4, 12.0)]
    GULFS["SINUS PERSICUS"] = [(48.6, 33.4), (51.4, 31.6), (54.2, 29.9), (58.1, 29.1), (64.1, 28.4)]   # the name: along the western third
    nm_, yrs_, sec_, sty_, pts_ = ROUTES[4]
    # Olisīpō by sea round the Sacrum prōmunturium and through the middle of the Strait to Alexandrīa
    # (no stop at Septa: L1.47 has only "Alexandrīam dēlātī"); overland by the Nile to Memphis, to Suēzium, round
    # the head of the gulf and down the Sinai shore to Tōrum (the caravan road); then by sea down the eastern third
    # of the Red Sea in one arc, west of the Hanish islands, through the strait to Adenum.
    first = [(38.7, -9.4), (37.8, -9.75), (36.85, -9.3), (36.35, -7.4), (35.95, -5.65), (36.02, -5.3), (36.15, -3.2)]
    med = [(36.3, -1.0), (37.6, 1.5), (38.15, 5.0), (38.05, 8.8), (37.3, 11.9), (35.6, 18.0), (34.0, 26.0)]
    egypt = [(31.1975, 29.8925), (30.6, 30.1), (30.0444, 31.2358), (30.0, 31.9), (29.9667, 32.55), (30.05, 32.68),
             (29.88, 32.85), (29.5, 33.0), (29.1, 33.27), (28.7, 33.42), (28.2417, 33.6222)]
    red = [(27.75, 34.0)] + arc + [(14.6, 42.15), (14.0, 42.25), (13.5, 42.55), (13.0, 43.05), (12.62, 43.38), (12.7, 45.0)]
    ROUTES[4] = (nm_, yrs_, sec_, sty_, first + med + egypt + red)
    a = len(first) + len(med)
    LAND_LEGS[4] = set(range(a, a + len(egypt) - 1))   # Alexandrīa → Memphis → Suēzium → Tōrum, overland
    print("Red Sea arc:", [(round(la, 1), round(lo, 2)) for la, lo in arc], "name line:", GULFS["SINUS ARABICUS"])
    CURVED = []   # A10: no bows; every sea leg is the Catmull-Rom curve through its ports
    pls = [dict(p, label=LABEL_FORMS.get(p["label"], p["label"])) for p in pls]
    with open(f"{out}/L1-map.tsv", "w", encoding="utf-8", newline="\n") as f:      # the key as text, for the EPUB
        f.write("kind\tkey\tname\tnote\n")
        for i, nm, yrs in VOYAGES:
            ii = i if i >= 0 else OVERLAND
            f.write(f"voyage\t{ROUTE_NO[ii]} {A4_ROUTES[ii][0]}\t{nm}\t{yrs}\n")
        for p in sorted(pls, key=lambda p: (int(p["first"].split(".")[1]), p["label"])):
            f.write(f"place\t{p['first']}\t{p['label'].replace(chr(10), ' ')}\t{p['modern']}{'?' if p['inferred'] == '1' else ''}\n")
    FONT_DIR = sys.argv[sys.argv.index("fonts") + 1]
    r = {}
    if "greyonly" in sys.argv:
        open(f"{out}/L1-map-print-grey.svg", "w", encoding="utf-8").write(book_type(build_a4(rings, pls, grey=True, route_names="roundels")))
        sys.exit()
    open(f"{out}/L1-map-print.svg", "w", encoding="utf-8").write(book_type(build_a4(rings, pls, report=r, route_names="roundels")))
    print("a11", {k: len(v) for k, v in r.items()})
    grey_dir = sys.argv[5] if len(sys.argv) > 5 else out
    if "nogrey" not in sys.argv:
        open(f"{grey_dir}/L1-map-print-grey.svg", "w", encoding="utf-8").write(book_type(build_a4(rings, pls, grey=True, route_names="roundels")))
    open(f"{out}/L1-map-print-key.svg", "w", encoding="utf-8").write(book_type(build_facing(rings, pls, report=r)))
    if "nogrey" not in sys.argv:
        open(f"{grey_dir}/L1-map-print-key-grey.svg", "w", encoding="utf-8").write(book_type(build_facing(rings, pls, grey=True)))
    with open(f"{grey_dir}/print-collisions.txt", "w", encoding="utf-8") as f:
        for k, v in r.items():
            f.write(f"== a11: {k} ==\n" + "\n".join(map(str, v)) + "\n")
        f.write("== a11: legs drawn as arcs ==\n" + "\n".join(CURVED) + "\n")
