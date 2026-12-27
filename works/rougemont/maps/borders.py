"""The borders of the fifteen provinces of 1673 and the great rivers, for map_Hist.py: sources/naturalearth/china-1673.json.

    python works/rougemont/maps/borders.py

From Natural Earth 1:10m (public domain; https://naciscdn.org/naturalearth/10m/): admin-1 states and provinces, and rivers and lake
centerlines. Today's provinces are joined to those the book names (GROUPS); where a border has moved since 1673 the map shows today's.
The Yellow River ran to the sea south of Shandong until 1855: below Kaifeng it is drawn by eye through Xuzhou, Suqian and Huai'an
(OLD_COURSE), not from a survey."""
import json
import struct
import zipfile
from pathlib import Path

NE = Path(__file__).resolve().parents[3] / "sources" / "naturalearth"
GROUPS = {"pekin": ("Beijing", "Tianjin", "Hebei"), "nankin": ("Jiangsu", "Anhui", "Shanghai"), "xansi": ("Shanxi",),
          "xensi": ("Shaanxi", "Gansu", "Ningxia"), "xantum": ("Shandong",), "honan": ("Henan",), "suchuen": ("Sichuan", "Chongqing"),
          "huquam": ("Hubei", "Hunan"), "kiamsi": ("Jiangxi",), "chekiam": ("Zhejiang",), "fokien": ("Fujian",),
          "quamtum": ("Guangdong", "Hainan", "Macau"), "quamsi": ("Guangxi",), "queicheu": ("Guizhou",), "yunnan": ("Yunnan",)}
RIVERS = {"Chang Jiang": "kiam", "Yangtze": "kiam", "Jinsha": "kiam", "Huang": "hoamho"}
OLD_COURSE = [(114.3, 34.88), (114.9, 34.75), (115.5, 34.62), (116.3, 34.58), (117.2, 34.27), (117.7, 34.12), (118.28, 33.93), (118.8, 33.68),
              (119.05, 33.62), (119.5, 33.85), (119.9, 34.05), (120.25, 34.27)]


def table(b):
    n, h, r = struct.unpack("<IHH", b[4:12]); fields, p, o = [], 32, 1
    while b[p] != 13:
        fields.append((b[p:p + 11].split(b"\0")[0].decode(), o, b[p + 16])); o += b[p + 16]; p += 32
    return [{k: b[h + i * r + a:h + i * r + a + w].decode("utf-8", "replace").strip("\0 ") for k, a, w in fields} for i in range(n)]


def shapes(shp):
    pos, out = 100, []
    while pos < len(shp):
        length = struct.unpack(">i", shp[pos + 4:pos + 8])[0] * 2; rec = shp[pos + 8:pos + 8 + length]; pos += 8 + length
        if struct.unpack("<i", rec[:4])[0] == 0:
            out.append([]); continue
        parts, points = struct.unpack("<ii", rec[36:44]); starts = [*struct.unpack(f"<{parts}i", rec[44:44 + 4 * parts]), points]
        xy = struct.unpack(f"<{2 * points}d", rec[44 + 4 * parts:44 + 4 * parts + 16 * points])
        out.append([[(round(xy[2 * i], 4), round(xy[2 * i + 1], 4)) for i in range(a, b)] for a, b in zip(starts, starts[1:])])
    return out


def load(name):
    z = zipfile.ZipFile(NE / "10m" / f"{name}.zip")
    return list(zip(table(z.read(f"{name}.dbf")), shapes(z.read(f"{name}.shp"))))


def chain(edges):
    """Edges joined end to end into lines, broken where more than two meet."""
    at = {}
    for a, b in edges:
        at.setdefault(a, set()).add(b); at.setdefault(b, set()).add(a)
    left, lines = {frozenset(e) for e in edges}, []

    def walk(a, b):
        line = [a, b]; left.discard(frozenset((a, b)))
        while len(at[b]) == 2:
            c = next(iter(at[b] - {a}))
            if frozenset((b, c)) not in left:
                break
            left.discard(frozenset((b, c))); line.append(c); a, b = b, c
        return line
    for a in [p for p in at if len(at[p]) != 2]:
        for b in list(at[a]):
            if frozenset((a, b)) in left:
                lines.append(walk(a, b))
    while left:
        lines.append(walk(*next(iter(left))))
    return lines


def main():
    of = {n: g for g, names in GROUPS.items() for n in names}
    sides = {}
    for row, rings in load("ne_10m_admin_1_states_provinces"):
        china = row["admin"] in ("China", "Macau S.A.R")
        group = of.get(row["name"]) if china else "quamtum" if row["admin"] == "Hong Kong S.A.R." else None
        for ring in rings:
            for a, b in zip(ring, ring[1:]):
                if a != b and 90 < a[0] < 130 and 15 < a[1] < 45:
                    sides.setdefault(frozenset((a, b)), set()).add(group)
    seen = {}
    for row, rings in load("ne_10m_admin_1_states_provinces"):
        for ring in rings:
            for a, b in zip(ring, ring[1:]):
                k = frozenset((a, b))
                if k in sides:
                    seen[k] = seen.get(k, 0) + 1
    inner = [tuple(k) for k, g in sides.items() if len(k) == 2 and len(g) == 2 and None not in g]
    outer = [tuple(k) for k, g in sides.items() if len(k) == 2 and len(g) == 2 and None in g]
    rivers = {"kiam": [], "hoamho": []}
    for row, lines in load("ne_10m_rivers_lake_centerlines"):
        r = RIVERS.get(row["name"])
        for line in lines if r else ():
            if min(p[0] for p in line) > 125 or max(p[1] for p in line) < 20:
                continue
            if r == "hoamho":
                line = [p for p in line if not (p[0] > 114.3 and p[1] < 38.5)]
            if len(line) > 1:
                rivers[r].append(line)
    end = max((p for l in rivers["hoamho"] for p in l if p[1] < 36), key=lambda p: p[0])
    rivers["hoamho"].append([end, *OLD_COURSE])
    out = {"borders": chain(inner), "frontier": chain(outer), "rivers": rivers}
    (NE / "china-1673.json").write_text(json.dumps(out), encoding="utf-8")
    print({k: len(v) for k, v in out.items()}, "points", sum(len(x) for x in out["borders"] + out["frontier"]), {k: len(v) for k, v in rivers.items()})


if __name__ == "__main__":
    main()
