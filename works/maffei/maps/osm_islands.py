"""The outlines of Diu, Goa, its neighbours and Elephanta as GeoJSON, for the maps' close-ups.

    python works/maffei/maps/osm_islands.py

Reads sources/osm/islands.json and writes sources/osm/islands.geojson, one Polygon per island. The data is
"© OpenStreetMap contributors", under the ODbL (https://www.openstreetmap.org/copyright): any map drawn with it must say
so. `sources/` is not in git; to fetch the file again, send this query to https://overpass-api.de/api/interpreter :

    [out:json][timeout:60];(relation(id:13659275,5333115,13659415,17864734,17880493,18873522,16351567);
    way(22825787););out geom;
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3] / "sources" / "osm"


def join(lines):
    """Closed rings from ways that share their ends."""
    lines = [list(x) for x in lines]
    while lines:
        ring = lines.pop()
        while ring[0] != ring[-1]:
            i = next(i for i, x in enumerate(lines) if ring[-1] in (x[0], x[-1]))
            x = lines.pop(i)
            ring += x[1:] if x[0] == ring[-1] else x[-2::-1]
        yield ring


def main():
    features = []
    for e in json.loads((ROOT / "islands.json").read_text(encoding="utf-8"))["elements"]:
        ways = [m["geometry"] for m in e["members"] if m["type"] == "way"] if e["type"] == "relation" else [e["geometry"]]
        for ring in join([(p["lon"], p["lat"]) for p in w] for w in ways):
            features.append({"type": "Feature", "properties": {"name": e["tags"]["name"], "osm": f"{e['type']}/{e['id']}"},
                             "geometry": {"type": "Polygon", "coordinates": [ring]}})
            print(e["tags"]["name"], len(ring), "points")
    (ROOT / "islands.geojson").write_text(json.dumps({"type": "FeatureCollection", "features": features}, ensure_ascii=False),
                                          encoding="utf-8")


if __name__ == "__main__":
    main()
