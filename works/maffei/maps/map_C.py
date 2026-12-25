"""Regional map C (draft): the Red Sea and the Persian Gulf, Suez to Hormuz, with Abyssinia; map_base.py's drawing, without voyages.

python -I map_C.py LAND.geojson places-C.tsv OUTDIR FONTS

It serves several books, so it has no lines of voyages and no key of them, and the index is ordered by book and section. "first" in
places-C.tsv is the first section of books 4-16 that names the place, an adjective included (Alexandrīnō portū, 7.3; Adenī rēgulum, 5.3);
the title has the books in which some place of the map is named first.
Positions are those of data/places.tsv, of the proposals in data/review/places-coordinates.md (Arquīcum, Xoar) and of
L12-L16-names-notes.md, section 4 (Monajānum, Mogastān, Bazora). Turumbācum (16.8) has no position there and is not drawn. Memphis (16.61)
is Cairo in Maffei's use, a pixel or so from Cairum's dot: one dot, two names. Peoples and kingdoms
(Gedrōsiī, Fartacum, Adel, Carmānia, Abassia) are region names, not dots.

The coast is Natural Earth 1:50m on the main map (1:10m was tried: its islets and inlets clot at that scale) and 1:10m in the insets."""

import importlib.util
import math
import pathlib
import sys

spec = importlib.util.spec_from_file_location("map_base", pathlib.Path(__file__).resolve().parent / "map_base.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

# A finer land for the insets: a GeoJSON file or several (land and minor islands), as paths from the repository's root. Empty: the main
# map's land. With a finer land the dots of COARSE_SHIFT have their true positions in the insets.
INSET_LAND = ("sources/naturalearth/ne_10m_land.geojson",)
# The 1:50m coast runs seaward of Massawa and Hergigo, so the island would stand inland. On that coast their dots are moved east
# by these degrees, no further than the shore needs; places-C.tsv keeps the true positions.
COARSE_SHIFT = {"Mazua": 0.075, "Arquīcum": 0.045}

# the frame: the same width on paper as book 1
WIDTH = m.W
m.LON0, m.LON1, m.LAT0, m.LAT1 = 28.0, 62.0, 10.3, 33.675
m.S = WIDTH / (m.LON1 - m.LON0); m.H = (m.LAT1 - m.LAT0) * m.S
m.MAIN = m.View(m.LON0, m.LAT1, m.S, m.M, m.M, m.W, m.H)
m.GRAT_LONS = range(30, 62, 10)
m.ENCLOSED = []   # at this scale both gulfs are wide enough for all the water lines

# no voyages
m.ROUTES, m.A4_ROUTES, m.ROUTE_NO, m.VOYAGES, m.ROUNDELS = [], {}, {}, [], []
m.LAND_LEGS, m.INLAND, m.CLOSE, m.END_BAR, m.CALLS = {}, None, {}, set(), {}
m.INSET_ROUNDELS, m.INSET_LANES, m.INSET_ROUTE_W, m.CHEV_INSETS = {}, {}, {}, set()

m.LABEL_FORMS = {"Cairum": "Cairum\n(Memphis)", "Arōmata prōmunturium": "Arōmata\nprōmunturium", "Philoteras (Alcocer)": "Philoteras\n(Alcocer)",
                 "Suāquenum (Aspis)": "Suāquenum\n(Aspis)", "Siagrum (Rosalgatum)": "Siagrum\n(Rosalgatum)"}
m.INSETS = [
    dict(num="I", lon0=38.5, lon1=40.65, lat0=14.53, lat1=16.78, s=158.0, at=(0, 0),
         places=["Mazua", "Arquīcum", "Vīsiōnis ædēs", "Baroa", "Dalaca"]),
    dict(num="II", lon0=41.52, lon1=45.62, lat0=11.9, lat1=15.85, s=90.0, at=(0, 0), numside=1,
         places=["Camarānum", "Ceilīfum", "Zebītum", "Mehum", "Elach", "Adenum", "Faucēs Erythrææ"]),
    dict(num="III", lon0=55.1, lon1=57.95, lat0=25.4, lat1=28.4, s=118.5, at=(0, 0),
         places=["Armūzia", "Queixomen", "Mogastān", "Monajānum"]),
]
m.INSET_NUMS = "I–III"
m.INDEX_Y, m.INDEX_COLS = 433.0, (0, 270, 530, 800); m.INDEX_SHORT = {"prōmunturium": "prōm."}
m.NO_DOT = set()
m.AREA_NAMES = {"Faucēs Erythrææ", "Dalaca", "Memphis"}   # a strait; islands that are drawn; Maffei's Memphis is Cairo (16.61), named with it
m.AREAS_INSET = {"I": [("DALACA", 16.02, 40.4, 11, 1.5, 0, False, None)], "II": [("FAUCĒS\nERYTHRÆÆ", 12.42, 42.3, 10.5, 1, 0, True, (12.57, 43.27))]}
# names drawn here, not by map_base.py, in the insets (it names no place without a dot, and draws no leader): (dx, dy, anchor) from the position, and whether a leader runs to it
OWN_LABELS = {}
m.INSET_LEADERS = {"Queixomen"}
m.PINS = {"Socotora"}
m.A4_POS_INSET = {"I": {"Mazua": (13.0, 0.0, "start"), "Arquīcum": (-8.0, 6.0, "end")},
                  "II": {"Camarānum": (-10.0, 5.0, "end"), "Ceilīfum": (15.0, 6.0, "start"), "Mehum": (7.0, 16.0, "start"), "Elach": (-8.0, 4.5, "end"), "Adenum": (4.0, 23.0, "middle")},
                  "III": {"Queixomen": (4.0, 40.0, "middle"), "Armūzia": (-4.0, -18.0, "middle")}}
m.INSET_REGIONS = {"I": [("ABASSIA", 16.2, 38.85, 14, 3)], "II": [("ARABIA FĒLĪX", 14.75, 44.45, 14, 3)], "III": [("CARMĀNIA", 28.05, 56.6, 14, 3), ("ARABIA", 25.53, 55.97, 12, 2)]}
m.A4_POS = {"Pēlūsium": (7.0, 9.0, "start"), "Philoteras\n(Alcocer)": (-8.0, 4.0, "end"), "Gidda": (-4.0, -8.0, "middle"), "Meca": (8.0, 7.5, "start"), "Avalitēs (Zeila)": (10.0, 2.0, "start"),
            "Reixelum": (11.0, 4.5, "start"), "Mascatum": (8.0, -4.0, "start"), "Calajātum": (-8.0, 4.0, "end"),
            "Curiātum": (8.0, 3.0, "start"), "Dofar": (5.0, 15.0, "start"), "Meten": (9.0, -8.0, "start"), "Socotora": (0.0, -13.0, "middle"),
            "Cairum\n(Memphis)": (-8.0, 4.5, "end"), "Alexandrīa": (-6.0, 17.0, "start"), "Bazora": (-8.0, 4.0, "end")}
m.A4_LEADER = {"Elāna (Tōrum)": (-27.0, 4.5, "end"), "Baharēnum": (-24.0, 12.0, "end"), "Siagrum\n(Rosalgatum)": (-26.0, 19.0, "end")}
m.BIG_POS = {}
m.REGIONS = [("ARABIA", 20.6, 47.2, 30, 14), ("ĀFRICA", 21.0, 31.5, 26, 9), ("ÆGYPTUS", 24.8, 30.0, 15, 3), ("ABASSIA", 13.6, 37.0, 17, 5), ("ÆTHIOPIA", 10.7, 36.0, 17, 6),
             ("PERSIS", 32.3, 50.0, 17, 6), ("CARMĀNIA", 28.6, 57.6, 14, 3), ("GEDRŌSIĪ", 26.2, 60.2, 12, 1), ("ADEL", 10.5, 42.3, 14, 4), ("ARABIA FĒLĪX", 16.5, 46.5, 12, 2),
             ("FARTACUM", 16.6, 51.2, 12, 1), ("SINUS ARABICUS", 19, 39.5, 9, 2), ("SINUS PERSICUS", 26.5, 52, 9, 2)]
m.A4_REGION_MOVE = {}; m.REGION_ROT_A4 = {}; m.REGION_SIZE = {}
m.SEA_LABELS = ()
m.SEA_FIT = {"ŌCEANUS ARABICUS": ((14.6, 57.0), (13.0, 18.0, 53.0, 61.0), (18,), (6,))}
m.GULFS = {"SINUS ARABICUS": [(33.6, 27.9), (35.0, 25.6), (36.6, 23.0), (38.0, 20.4), (39.6, 18.0), (41.2, 15.8), (42.4, 14.0)],
           "SINUS PERSICUS": [(48.9, 29.4), (50.0, 28.3), (51.3, 27.2), (52.8, 26.2), (54.4, 25.8), (55.8, 26.2)]}
GULF_SIZE = {"SINUS ARABICUS": (18, 6.0, 0.0, 0.0), "SINUS PERSICUS": (13, 1.5, 0.0, 0.0)}   # size, letter-spacing, sideways and lengthwise shift
m.CART_TOP = True
m.CART_TEXT = ("Arabia et Abassia", "sinus Arabicus et sinus Persicus", "loca librōrum IV, V, VII, VIII, XI, XIV, XVI")


def fit_gulf(lab, polys, lines, space):
    """The gulf's name at the size set here: map_base.py's sizes are for a map four times smaller in scale."""
    size, sp, off, along = GULF_SIZE[lab]
    P, boxes = m.gulf_text(m.GULFS[lab], size, sp, off, lab, along)
    if not P:
        return None
    coast = sum(m.on_land(b, polys) for b in boxes)
    print(lab, "letters' boxes touching land:", coast)
    return (0, 0, 0, 0, 0), size, sp, off, P, boxes, along


def order(p):
    b, s = p["first"][1:].split(".")
    return int(b), int(s), p["label"]


def key_c(st, pls, route_names, grey, rx, ry, iy):
    """map_base.py's index of places without the list of voyages, by book and section."""
    ink, font, soft = st["key_ink"], st["font"], st["key_soft"]
    x0, per, rh = 12.0, math.ceil(len(pls) / 4), 24.5
    lx = x0 + 210
    o = [f'<g font-family="{font}" fill="{ink}">', f'<text x="{x0}" y="{iy}" font-size="17" letter-spacing="3">INDEX LOCŌRUM</text>',
         f'<circle cx="{lx}" cy="{iy - 5}" r="2.9" fill="{ink}" stroke="{ink}"/><text x="{lx + 10}" y="{iy}" font-size="14.5">locus certus</text>',
         f'<circle cx="{lx + 130}" cy="{iy - 5}" r="2.9" fill="{st["paper"]}" stroke="{ink}"/><text x="{lx + 140}" y="{iy}" font-size="14.5">locus incertus</text>',
         f'<rect x="{lx + 270}" y="{iy - 12}" width="16" height="12" fill="none" stroke="{ink}" stroke-width="0.8"/>'
         f'<text x="{lx + 292}" y="{iy}" font-size="14.5">{m.INSET_NUMS} partēs amplius dēpictæ</text>']
    for i, p in enumerate(sorted(pls, key=order)):
        c, r = divmod(i, per)
        x, y = x0 + m.INDEX_COLS[c], iy + 30 + r * rh
        q = "?" if p["inferred"] == "1" else ""
        o.append(f'<text x="{x + 40:.1f}" y="{y:.1f}" font-size="13.5" text-anchor="end" fill="{soft}">{p["first"].removeprefix("L")}</text>'
                 f'<text x="{x + 50:.1f}" y="{y:.1f}" font-size="14.5"><tspan font-style="italic">{m.escape(m.shorten(p["label"].replace(chr(10), " ")))}</tspan>'
                 f'<tspan fill="{soft}"> · {m.escape(p["modern"])}{q}</tspan></text>')
    o.append('</g>')
    return "\n".join(o), iy + 30 + per * rh


base_inset = m.draw_inset


def draw_inset(ins, rings, pls, st, texture, grey, o_defs, rep):
    """map_base.py's inset, with the names of OWN_LABELS (it draws no name for a place without a dot), and with a finer land if there is one."""
    rings = clip(rings, ins["lon0"] - 2, ins["lon1"] + 2, ins["lat0"] - 2, ins["lat1"] + 2)
    base = dict(ins, places=[n for n in ins["places"] if n not in OWN_LABELS.get(ins["num"], {})])
    svg, num, size, (x0, y0, x1, y1) = base_inset(base, rings, pls, st, texture, grey, o_defs, rep), ins["num"], st["label_size"], ins["box"]
    v = m.View(ins["lon0"], ins["lat1"], ins["s"], x0, y0, x1 - x0, y1 - y0)
    labs, lead = [], []
    for p in pls:
        if p["label"] in OWN_LABELS.get(num, {}):
            x, y = v.xy(float(p["lat"]), float(p["lon"])); dx, dy, a, with_leader = OWN_LABELS[num][p["label"]]
            if with_leader:
                lead.append(m.leader(x, y, x + dx, y + dy, a, size, m.est_w(p["label"], size), st["ink"]))
            labs.append((x + dx, y + dy, a, size, p["label"], True, st["ink"]))
    cut = svg.rindex("</g>")
    return svg[:cut] + "\n".join(lead) + m.label_layers(st, f"land{num}", labs, st["font"], True) + svg[cut:] if labs else svg


def clip(rings, lon0, lon1, lat0, lat1):
    """The rings cut to a box (Sutherland-Hodgman), so that a world coast at 1:10m is not walked for every label; the box lies outside
    the frame, and its straight cuts are never seen."""
    out = []
    for ring in rings:
        P = [(p[0], p[1]) for p in ring[:-1]]
        for ax, lim, sg in ((0, lon0, 1), (0, lon1, -1), (1, lat0, 1), (1, lat1, -1)):
            Q = []
            for a, b in zip(P, P[1:] + P[:1]):
                da, db = sg * (a[ax] - lim), sg * (b[ax] - lim)
                if da >= 0:
                    Q.append(a)
                if (da >= 0) != (db >= 0):
                    t = da / (da - db); Q.append((a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])))
            P = Q
            if not P:
                break
        if len(P) > 2:
            out.append(P + P[:1])
    return out


def coarse(pls):
    """The places with the dots of COARSE_SHIFT moved to the shore of the 1:50m coast."""
    return [dict(p, lon=str(float(p["lon"]) + COARSE_SHIFT.get(p["label"], 0))) for p in pls]


m.fit_gulf, m.key_a4, m.draw_inset = fit_gulf, key_c, draw_inset


if __name__ == "__main__":
    box = (m.LON0 - 3, m.LON1 + 3, m.LAT0 - 3, m.LAT1 + 3); rings = clip(m.raw_rings(sys.argv[1]), *box); fine = clip([q for f in INSET_LAND for q in m.raw_rings(f)], *box); out = sys.argv[3]; m.FONT_DIR = sys.argv[4]
    pls = [dict(p, label=m.LABEL_FORMS.get(p["label"], p["label"])) for p in m.places(sys.argv[2])]
    with open(f"{out}/C-map.tsv", "w", encoding="utf-8", newline="\n") as f:      # the key as text, for the EPUB
        f.write("kind\tkey\tname\tnote\n")
        for p in sorted(pls, key=order):
            f.write(f"place\t{p['first']}\t{p['label'].replace(chr(10), ' ')}\t{p['modern']}{'?' if p['inferred'] == '1' else ''}\n")
    r = {}
    open(f"{out}/C-map-print.svg", "w", encoding="utf-8").write(m.book_type(m.build_a4(rings, coarse(pls), report=r, route_names="roundels")))
    open(f"{out}/C-map-print-key.svg", "w", encoding="utf-8").write(m.book_type(m.build_facing(fine or rings, pls if fine else coarse(pls), report=r)))
    with open(f"{out}/C-report.txt", "w", encoding="utf-8") as f:
        for k, v in r.items():
            f.write(f"== {k} ==\n" + "\n".join(map(str, v)) + "\n")
