"""Book 3's map (draft): map_base.py's drawing with book 3's voyages, places and insets.

python -I map_L3.py LAND.geojson places-L3.tsv OUTDIR FONTS

Francisco de Almeida (3.7-10), Pero de Anaia (3.11), Tristão da Cunha (3.22-26, 35), Albuquerque in the Gulf (3.39-56) and Lourenço de
Almeida to Ceylon (3.20-21). The line between two places Maffei names is a likely course, not his; his homeward voyages have none."""

import importlib.util
import pathlib
import sys

spec = importlib.util.spec_from_file_location("map_base", pathlib.Path(__file__).resolve().parent / "map_base.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

# the frame: as book 1
m.LAT0, m.LAT1 = -42.0, 46.0
m.H = (m.LAT1 - m.LAT0) * m.S
m.MAIN = m.View(m.LON0, m.LAT1, m.S, m.M, m.M, m.W, m.H)
m.TROPIC_AT = {"Tropicus Capricornī": 77.5, "Æquātor": 84.5}
m.GRAT_LONS = range(-30, 95, 10)
LISBON, COCHIN, CANANOR = (38.7, -9.4), (9.9312, 76.24), (11.8745, 75.34)
m.ROUTES = [
    ("Franciscus Almeida", "1505", "L3.7", "a", [LISBON, (33, -15.2), (28.5, -19.2), (15.6, -24.2), (3, -26), (-10, -26.5), (-22, -21.5), (-33, -8), (-39.0, 9), (-39.6, 20), (-37.2, 30.5), (-29, 36.8),
        (-20, 40.6), (-13, 41.8), (-8.96, 39.8), (-6, 40.4), (-4.05, 40.0), (-1.2, 44), (3.8, 52), (10.2, 62.5), (13.9, 70), (14.75, 74.0), (13.2, 74.2), CANANOR, COCHIN]),
    ("Gnaja", "1505", "L3.11", "b", [LISBON, (28.3, -14.9), (15, -20.3), (4, -20.5), (-7, -23.5), (-19, -19), (-31, -5), (-37.7, 9.5), (-38.2, 19.5), (-35.8, 27.5), (-30.2, 32.4), (-24.5, 36.0), (-20.15, 35.0)]),
    ("Tristānus Acunia", "1506–1507", "L3.22", "c", [LISBON, (33.6, -18.2), (28.5, -21.2), (15, -27.6), (2, -29.6), (-12, -29.8), (-26, -22.5), (-36.5, -8), (-40.8, 10), (-41.0, 21), (-38.6, 31.6), (-31, 39.6),
        (-24, 42.2), (-17.5, 42.7), (-11, 42.5), (-6, 42), (-3.2, 40.3), (-2.4, 41.2), (1.1, 44.3), (6, 50.2), (10.5, 53), (12.35, 53.6), (14.4, 60), (14.0, 68), CANANOR, COCHIN]),
    ("Albuquercius", "1507–1508", "L3.39", "d", [(12.7, 54.1), (16.2, 57.6), (20.2, 59.6), (22.5, 60.1), (22.95, 59.5), (23.5, 59.0), (23.85, 58.4), (24.6, 57.0), (25.33, 56.6), (26.35, 56.85), (27.0, 56.6),
        (26.35, 57.3), (24.8, 58.6), (23.2, 60.6), (18, 60.8), (13.0, 55.0)]),
    ("Laurentius Almeida", "circā 1506", "L3.20", "e", [COCHIN, (8.6, 76.3), (7.1, 77.4), (5.9, 79.4), (5.95, 80.2)]),
]
m.A4_ROUTES = {0: ("#8a5606", "15 5", 0.0), 1: ("#3a6b34", "5.5 3.5", 0.0), 2: ("#9a2a1c", None, 0.0), 3: ("#2b5878", "13 3.5 3 3.5 3 3.5", 0.0), 4: ("#c07f14", "9 3 1.8 3", 0.0)}
m.ROUTE_NO = {i: i + 1 for i in range(5)}
m.VOYAGES = [(i, r[0], r[1]) for i, r in enumerate(m.ROUTES)]
m.ROUNDELS = [(0, (-25, -20)), (1, (-23, -15)), (2, (-19, -29.5)), (3, (14.9, 57.4))]
m.LAND_LEGS = {}; m.INLAND = None; m.CLOSE = {}; m.END_BAR = {0, 1, 2, 3, 4}
m.CALLS = {0: ["Quiloa", "Mombāza"], 1: ["Sofāla"], 2: ["Melinde"]}
m.LABEL_FORMS = {"Bonæ Speī prōmunturium": "Bonæ Speī\nprōmunturium", "Siagrum prōmunturium": "Siagrum\nprōmunturium", "Lamēnsis urbs": "Lamēnsis urbs"}
m.INSETS = [
    dict(num="I", lon0=72.2, lon1=82.0, lat0=5.2, lat1=16.2, s=29.0, at=(0, 0), numside=1,
         places=["Gōa", "Anchedīva", "Cananor", "Cālecūtum", "Panāne", "Cocīnum", "Colānum", "Calles"]),
    dict(num="II", lon0=50.1, lon1=61.0, lat0=16.8, lat1=28.9, s=26.4, at=(0, 0), numside=1,
         places=["Armūzia", "Siagrum\nprōmunturium", "Calajātum", "Curiātum", "Mascatum", "Xoar", "Orfazānum", "Queixomen", "Lara", "Baharēnum"]),
    dict(num="III", lon0=35.0, lon1=44.9, lat0=-14.0, lat1=2.8, s=19.0, at=(0, 0),
         places=["Quiloa", "Mombāza", "Melinde", "Lamēnsis urbs", "Brāva"]),
]
m.INDEX_Y, m.INDEX_COLS = 398.0, (0, 323, 610, 856); m.INDEX_SHORT = {"prōmunturium": "prōm."}
m.INSET_NUMS = "I–III"; m.CHEV_INSETS = {"I", "II"}
m.INSET_ROUNDELS = {"I": [(4, (7.6, 76.9))]}; m.INSET_LANES = {}; m.INSET_ROUTE_W = {"I": 1.6, "II": 1.6, "III": 1.6}
m.INSET_LEADERS = {"Siagrum\nprōmunturium", "Queixomen"}
m.A4_POS_INSET = {"I": {"Calles": (14.0, -8.0, "middle"), "Cālecūtum": (7.0, 2.0, "start"), "Panāne": (7.0, 7.0, "start"), "Cocīnum": (7.0, 6.0, "start")}, "II": {"Calajātum": (-7.0, 6.0, "end"), "Curiātum": (-7.0, 6.0, "end"), "Mascatum": (-7.0, -1.0, "end"), "Xoar": (-7.0, 3.0, "end"), "Lara": (7.0, 4.5, "start"), "Baharēnum": (5.0, -6.0, "start"), "Queixomen": (-14.0, 24.0, "end"), "Armūzia": (4.0, -7.0, "start"), "Siagrum\nprōmunturium": (-34.0, 38.0, "end")},
                  "III": {"Lamēnsis urbs": (-8.0, -3.0, "end"), "Melinde": (-8.0, 3.0, "end")}}
m.A4_POS = {"Socotora": (7.0, 14.0, "start"), "Genua": (-7.0, 4.5, "end"), "Suēzium": (7.0, 1.0, "start"), "Sīna mōns": (7.0, 8.0, "start"), "Cairum": (-7.0, 4.0, "end")}
m.PINS = {"Adenum", "Suēzium", "Bonæ Speī\nprōmunturium"}; m.A4_LEADER = {"Adenum": (4.0, -20.0, "middle"), "Bonæ Speī\nprōmunturium": (37.0, -52.0, "middle")}
m.NO_DOT = set(); m.BIG_POS = {}
m.AREA_NAMES = {"Hesperidēs", "Madagascar"}
m.AREAS = [("LŪSĪTĀNIA", 42.6, -19.5, 14, 4, 0, False, (40.6, -8.1)), ("HESPERIDĒS", 18.3, -30.9, 10, 0.4, 0, False, (16.6, -25.3)), ("MADAGASCAR", -19.9, 46.35, 9, 0.6, -71, False, None),
           ("SINUS\nARABICUS", 19.6, 30.6, 10.5, 1.2, 0, True, (20.6, 37.9)), ("SINUS\nPERSICUS", 32.6, 44.8, 10.5, 1.2, 0, True, (28.0, 49.9))]
m.REGIONS = [("ĀFRICA", 8, 20, 30, 14), ("ÆTHIOPIA", -12.9, 24.0, 17, 5.5), ("GUINĒA", 9.6, -1.5, 14, 5), ("ARABIA", 22.0, 44.3, 14, 2), ("INDIA", 25.4, 79.6, 16, 6),
             ("ÆGYPTUS", 26.0, 23.0, 12.5, 3), ("PERSIS", 36.0, 60.5, 14, 5)]
m.A4_REGION_MOVE = {}; m.REGION_ROT_A4 = {}; m.REGION_SIZE = {}
m.SEA_LABELS = (("ŌCEANUS", -9.5, -7.0), ("ATLANTICUS", -12.7, -7.0))
m.SEA_FIT = {"ŌCEANUS INDICUS": ((-13.0, 69.0), (-22.0, -8.0, 54.0, 86.0), (17,), (6,))}
m.GULFS = {}
m.LUS_END = (42.0, -8.0)
m.CART_TOP = False
m.CART_TEXT = ("Liber Tertius", "Lūsītānōrum nāvigātiōnēs", "ab Almeidā ad Armūziam petītam")


if __name__ == "__main__":
    rings = m.raw_rings(sys.argv[1]); out = sys.argv[3]; m.FONT_DIR = sys.argv[4]
    m.FINE = m.raw_rings(pathlib.Path(sys.argv[1]).with_name("ne_10m_land.geojson"))     # for the close-ups
    pls = [dict(p, label=m.LABEL_FORMS.get(p["label"], p["label"])) for p in m.places(sys.argv[2])]
    with open(f"{out}/L3-map.tsv", "w", encoding="utf-8", newline="\n") as f:      # the key as text, for the EPUB
        f.write("kind\tkey\tname\tnote\n")
        for i, nm, yrs in m.VOYAGES:
            f.write(f"voyage\t{m.ROUTE_NO[i]} {m.A4_ROUTES[i][0]}\t{nm}\t{yrs}\n")
        for p in sorted(pls, key=lambda p: (int(p["first"].split(".")[1]), p["label"])):
            f.write(f"place\t{p['first']}\t{p['label'].replace(chr(10), ' ')}\t{p['modern']}{'?' if p['inferred'] == '1' else ''}\n")
    r = {}
    open(f"{out}/L3-map-print.svg", "w", encoding="utf-8").write(m.book_type(m.build_a4(rings, pls, report=r, route_names="roundels")))
    open(f"{out}/L3-map-print-key.svg", "w", encoding="utf-8").write(m.book_type(m.build_facing(rings, pls, report=r)))
    with open(f"{out}/L3-report.txt", "w", encoding="utf-8") as f:
        for k, v in r.items():
            f.write(f"== {k} ==\n" + "\n".join(map(str, v)) + "\n")
