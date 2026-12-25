"""Book 2's map: map_base.py's drawing with book 2's voyages, places and insets.

python -I map_L2.py LAND.geojson places-L2.tsv OUTDIR FONTS

Only voyages whose course the text gives are drawn: Cabral out and home (2.3, 2.14-19), João da Nova (2.20), Gama's second (2.21,
2.30-31) and Sodré's last (2.34). The line between two places Maffei names is a likely course, not his."""

import importlib.util
import pathlib
import sys

spec = importlib.util.spec_from_file_location("map_base", pathlib.Path(__file__).resolve().parent / "map_base.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

# the frame: Brazil in, the same width on paper
WIDTH = m.W
m.LON0, m.LON1, m.LAT0, m.LAT1 = -60.0, 92.0, -48.0, 56.5
m.S = WIDTH / (m.LON1 - m.LON0); m.H = (m.LAT1 - m.LAT0) * m.S
m.MAIN = m.View(m.LON0, m.LAT1, m.S, m.M, m.M, m.W, m.H)
m.GRAT_LONS = range(-50, 95, 10)

COCHIN, CANANOR = (9.9312, 76.24), (11.8745, 75.34)
LISBON = (38.7, -9.4)
# Lanes: outward from Lisbon 3, 1, 4 (east to west), homeward 2, 4, 3 beyond them; round the Cape from the land out 1, 2, 4 home, 3 home,
# 3 out, 4 out.
m.ROUTES = [
    ("Caprālis, iter", "1500", "L2.3", "a", [LISBON, (28.5, -18.7), (16.5, -23.6), (8, -25.5), (0, -29), (-8, -32.8), (-14.5, -37.2), (-16.4333, -38.9),
        (-19.5, -36.2), (-26, -28), (-32.5, -14), (-36.2, 2), (-36.6, 14), (-36.2, 21), (-34.6, 27.4), (-30, 32.4), (-22, 37.0), (-17.4, 39.4), (-15.0, 41.0),
        (-11, 40.9), (-8.96, 39.8), (-6, 40.4), (-3.2, 40.3), (0, 44.7), (7, 56), (13.2, 68), (14.75, 74.0), (13, 74.1), (11.25, 75.6), COCHIN]),
    ("Caprālis, reditus", "1501", "L2.18", "a", [COCHIN, (10.85, 75.15), CANANOR, (10.7, 73.2), (9.0, 70), (2.4, 57), (-3.0, 41.6), (-8, 41.6), (-15, 41.7), (-22, 38.3), (-30, 33.4), (-35.3, 28),
        (-37.0, 21), (-34.2, 14), (-25, 8), (-5, -8), (3, -18.5), (14, -29.5), (27, -27), (35.5, -17.5), LISBON]),
    ("Jōannēs Nova", "1501–1502", "L2.20", "b", [LISBON, (28.3, -14.9), (16, -20.2), (5, -17), (-7.9333, -14.3667), (-13, -18.0), (-19, -20.5), (-26.5, -17), (-33.5, -6), (-38.0, 9), (-39.4, 21),
        (-37.6, 30), (-30, 36.4), (-22, 41.0), (-15, 42.5), (-8, 42.4), (-3.2, 40.3), (-0.5, 46), (5, 58), (9.4, 70), CANANOR, COCHIN, (8, 73), (1, 62), (-7, 51.5), (-13.4, 46.1), (-17, 42.9), (-22, 40.0),
        (-30, 35.4), (-36.9, 29.2), (-38.6, 21), (-36.4, 12.6), (-27, 3.5), (-15.965, -5.715), (-5, -14.5), (3, -24.5), (14, -34.5), (27.5, -31.6), (37, -19), LISBON]),
    ("Gamma iterum", "1502–1503", "L2.21", "c", [LISBON, (28.5, -20.1), (16, -27), (8, -29.5), (0, -31.5), (-12, -31), (-25, -22), (-35, -5), (-39.6, 11), (-40.3, 21), (-38.3, 31.4), (-30, 37.6),
        (-22, 42.0), (-16, 43.4), (-12.4, 42.6), (-10.2, 41.0), (-8.96, 39.8), (-6, 42.5), (2, 51), (10.4, 66), CANANOR, COCHIN, (10.8, 74.85), (11.86, 75.1), (11.7, 73.0), (10.6, 69.5), (6.5, 62), (-2, 52), (-7.9, 46.2), (-10.7, 43.2), (-13.2, 41.6), (-15.0342, 41.0),
        (-22, 39.2), (-30, 34.4), (-36.1, 28.6), (-37.8, 21), (-35.3, 13.3), (-26, 5.8), (-15, -3), (-5, -11.3), (3, -21.5), (14, -32), (27.2, -29.3), (36.3, -18.2), LISBON]),
    ("Sodrēus", "1503", "L2.34", "d", [COCHIN, (10.35, 74.2), (10.65, 72.6), (12.0, 69.3), (15.3, 62), (14.5, 54), (12.4, 47), (12.3, 44.3), (13.2, 47), (14.4, 51), (15.8, 54.4), (17.35, 55.9)]),
]
m.A4_ROUTES = {0: ("#8a5606", "15 5", 0.0), 1: ("#c07f14", "9 3 1.8 3", 0.0), 2: ("#3a6b34", "5.5 3.5", 0.0), 3: ("#9a2a1c", None, 0.0),
               4: ("#2b5878", "13 3.5 3 3.5 3 3.5", 0.0)}
m.ROUTE_NO = {0: 1, 1: 2, 2: 3, 3: 4, 4: 5}
m.VOYAGES = [(0, "Caprālis, iter", "1500"), (1, "Caprālis, reditus", "1501"), (2, "Jōannēs Nova", "1501–1502"), (3, "Gamma iterum", "1502–1503"),
             (4, "Sodrēus", "1503")]
m.ROUNDELS = [(0, (-30, -20)), (1, (-10, -4)), (2, (-26.5, -17)), (3, (-20, -26)), (4, (14.2, 65.5))]
m.LAND_LEGS = {}; m.INLAND = None; m.CLOSE = {}; m.END_BAR = {0, 1, 2, 3, 4}
m.CALLS = {0: ["Prīmæ\nīnsulæ", "Mosambīcum", "Quiloa", "Melinde"], 2: ["Conceptiōnis\nīnsula", "Melinde", "Sānctæ Helenæ\nīnsula"], 3: ["Quiloa", "Mosambīcum"]}
m.LABEL_FORMS = {"Bonæ Speī prōmunturium": "Bonæ Speī\nprōmunturium", "Conceptiōnis īnsula": "Conceptiōnis\nīnsula", "Sānctæ Helenæ īnsula": "Sānctæ Helenæ\nīnsula",
                 "Cūria mūria īnsula": "Cūria mūria\nīnsula", "Arōmata prōmunturium": "Arōmata\nprōmunturium", "Prīmæ īnsulæ": "Prīmæ\nīnsulæ"}
m.INSETS = [
    dict(num="I", lon0=72.0, lon1=78.6, lat0=7.8, lat1=15.6, s=52.0, at=(0, 0), numside=1,
         places=["Anchedīva", "Cananor", "Pandarāna", "Cālecūtum", "Tanor", "Panāne", "Cranganor", "Cocīnum", "Colānum"]),
    dict(num="II", lon0=33.0, lon1=48.0, lat0=-21.0, lat1=2.0, s=17.6, at=(0, 0),
         places=["Sofāla", "Prīmæ\nīnsulæ", "Mosambīcum", "Quiloa", "Zanzibar", "Mombāza", "Melinde", "Brāva"]),
]
m.INDEX_Y, m.INDEX_COLS = 484.0, (0, 287, 556, 823); m.INDEX_SHORT = {"prōmunturium": "prōm."}
m.INSET_NUMS = "I–II"; m.CHEV_INSETS = {"I"}
m.INSET_LANES = {"I": {0: (0.0, 4.5), 1: (0.0, 6.0), 2: (0.0, 9.0), 3: (0.0, 13.0), 4: (0.0, 4.5)}}
m.INSET_ROUTE_W = {"I": 1.6, "II": 1.6}
m.A4_POS_INSET = {"I": {"Pandarāna": (8.0, -2.0, "start"), "Cālecūtum": (8.0, 5.0, "start"), "Tanor": (8.0, 4.0, "start"), "Panāne": (8.0, 8.0, "start")},
                  "II": {"Prīmæ\nīnsulæ": (-8.0, -15.0, "end"), "Mombāza": (-10.0, 7.0, "end"), "Zanzibar": (-15.0, 5.0, "end")}}
m.PINS = {"Visēnsis urbs", "Bonæ Speī\nprōmunturium", "Cūria mūria\nīnsula", "Arōmata\nprōmunturium"}
m.A4_POS = {"Visēnsis urbs": (7.0, 1.0, "start"), "Socotora": (7.0, 5.5, "start"), "Cūria mūria\nīnsula": (8.0, -7.0, "start"), "Sānctæ Helenæ\nīnsula": (-7.0, 13.0, "end")}; m.A4_LEADER = {"Bonæ Speī\nprōmunturium": (22.0, -36.0, "middle"), "Arōmata\nprōmunturium": (-30.0, 31.0, "end")}; m.NO_DOT = set(); m.BIG_POS = {}
m.AREA_NAMES = {"Hesperidēs"}
m.AREAS = [("LŪSĪTĀNIA", 43.4, -20.8, 13, 3, 0, False, (40.6, -8.1)), ("HESPERIDĒS", 19.3, -24.7, 9.5, 0.4, 0, False, None),
           ("SINUS\nARABICUS", 18.6, 30.4, 10.5, 1.0, 0, True, (20.0, 38.2)), ("SINUS\nPERSICUS", 30.4, 43.0, 10.5, 1.0, 0, True, (28.0, 49.9))]
m.REGIONS = [("ĀFRICA", 14.5, 13.0, 28, 12), ("ÆTHIOPIA", -12.9, 23.0, 15, 4), ("GUINĒA", 9.6, -4.0, 13, 3), ("BRASILIA", -9, -49, 17, 5), ("ARABIA", 25.0, 43.9, 13, 1.5),
             ("INDIA", 25.3, 79.6, 15, 5), ("ÆGYPTUS", 26.6, 21.5, 12, 2), ("PERSIS", 34.6, 58.5, 13, 4)]
m.A4_REGION_MOVE = {}; m.REGION_ROT_A4 = {}; m.REGION_SIZE = {}
m.SEA_LABELS = (("ŌCEANUS", 30.4, -45.0), ("ATLANTICUS", 26.8, -45.0))
m.SEA_FIT = {"ŌCEANUS INDICUS": ((-13.0, 71.0), (-17.0, -10.0, 55.0, 84.0), (16,), (5,))}
m.GULFS = {}
m.LUS_END = (41.7, -8.2)
m.CART_TOP = False
m.CART_TEXT = ("Liber Secundus", "Lūsītānōrum nāvigātiōnēs", "ā Caprāle ad Sodrēum")


if __name__ == "__main__":
    rings = m.raw_rings(sys.argv[1]); out = sys.argv[3]; m.FONT_DIR = sys.argv[4]
    m.FINE = m.raw_rings(pathlib.Path(sys.argv[1]).with_name("ne_10m_land.geojson"))     # for the close-ups
    pls = [dict(p, label=m.LABEL_FORMS.get(p["label"], p["label"])) for p in m.places(sys.argv[2])]
    with open(f"{out}/L2-map.tsv", "w", encoding="utf-8", newline="\n") as f:      # the key as text, for the EPUB
        f.write("kind\tkey\tname\tnote\n")
        for i, nm, yrs in m.VOYAGES:
            f.write(f"voyage\t{m.ROUTE_NO[i]} {m.A4_ROUTES[i][0]}\t{nm}\t{yrs}\n")
        for p in sorted(pls, key=lambda p: (int(p["first"].split(".")[1]), p["label"])):
            f.write(f"place\t{p['first']}\t{p['label'].replace(chr(10), ' ')}\t{p['modern']}{'?' if p['inferred'] == '1' else ''}\n")
    r = {}
    open(f"{out}/L2-map-print.svg", "w", encoding="utf-8").write(m.book_type(m.build_a4(rings, pls, report=r, route_names="roundels")))
    open(f"{out}/L2-map-print-key.svg", "w", encoding="utf-8").write(m.book_type(m.build_facing(rings, pls, report=r)))
    with open(f"{out}/L2-report.txt", "w", encoding="utf-8") as f:
        for k, v in r.items():
            f.write(f"== {k} ==\n" + "\n".join(map(str, v)) + "\n")
