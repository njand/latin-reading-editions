"""Natural Earth's 1:10m land and minor islands as GeoJSON, for the maps' close-ups.

    python works/maffei/maps/natural_earth.py

Reads sources/naturalearth/10m/ne_10m_land.zip and ne_10m_minor_islands.zip (public domain; from
https://naciscdn.org/naturalearth/10m/physical/, linked from naturalearthdata.com; land 5.1.1, islands 4.1.0) and
writes sources/naturalearth/ne_10m_land.geojson, one Polygon feature per outer ring with its holes, in the form of
ne_50m_land.geojson. `sources/` is not in git: fetch the two files again to rebuild."""
import json
import struct
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3] / "sources" / "naturalearth"


def rings(shp):
    """The rings of every polygon record of a .shp file, as lists of (lon, lat)."""
    pos = 100
    while pos < len(shp):
        length = struct.unpack(">i", shp[pos + 4:pos + 8])[0] * 2
        rec = shp[pos + 8:pos + 8 + length]
        pos += 8 + length
        if struct.unpack("<i", rec[:4])[0] != 5:
            continue
        parts, points = struct.unpack("<ii", rec[36:44])
        starts = [*struct.unpack(f"<{parts}i", rec[44:44 + 4 * parts]), points]
        xy = struct.unpack(f"<{2 * points}d", rec[44 + 4 * parts:44 + 4 * parts + 16 * points])
        for a, b in zip(starts, starts[1:]):
            yield [(xy[2 * i], xy[2 * i + 1]) for i in range(a, b)]


def area(ring):
    """Signed area: negative for an outer (clockwise) ring of a shapefile."""
    return sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(ring, ring[1:])) / 2


def inside(point, ring):
    x, y = point
    hit = False
    for (x1, y1), (x2, y2) in zip(ring, ring[1:]):
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
            hit = not hit
    return hit


def main():
    outer, holes = [], []
    for name in ("ne_10m_land", "ne_10m_minor_islands"):
        with zipfile.ZipFile(ROOT / "10m" / f"{name}.zip") as z:
            for ring in rings(z.read(f"{name}.shp")):
                (outer if area(ring) < 0 else holes).append(ring)
    polygons = [[ring] for ring in outer]
    boxes = [(min(x for x, _ in r), min(y for _, y in r), max(x for x, _ in r), max(y for _, y in r)) for r in outer]
    for hole in holes:
        x, y = hole[0]
        home = [i for i, (a, b, c, d) in enumerate(boxes) if a <= x <= c and b <= y <= d and inside((x, y), outer[i])]
        polygons[min(home, key=lambda i: abs(area(outer[i])))].append(hole)
    features = [{"type": "Feature", "properties": {}, "geometry": {"type": "Polygon", "coordinates":
                 [[[round(x, 5), round(y, 5)] for x, y in ring] for ring in p]}} for p in polygons]
    out = ROOT / "ne_10m_land.geojson"
    out.write_text(json.dumps({"type": "FeatureCollection", "features": features}), encoding="utf-8")
    print(out, len(features), "polygons,", len(holes), "holes")


if __name__ == "__main__":
    main()
