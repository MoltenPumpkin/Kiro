"""
trail.py: what happened on a walk, from its GPX file.

    python3 trail.py hike.gpx
"""

import math
import sys
from datetime import datetime
from xml.etree import ElementTree

GPX = "{http://www.topografix.com/GPX/1/1}"


def distance_between(lat1, lon1, lat2, lon2):
    """Metres between two GPS points (the haversine formula)."""
    radius = 6371000
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp, dl = math.radians(lat2 - lat1), math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * radius * math.asin(math.sqrt(a))


def read_points(text):
    """GPX text -> [{"lat", "lon", "ele", "time"}], in order. ele and time may be None."""
    root = ElementTree.fromstring(text)
    points = []
    for point in root.iter(GPX + "trkpt"):
        ele = point.find(GPX + "ele")
        time = point.find(GPX + "time")
        points.append({
            "lat": float(point.get("lat")),
            "lon": float(point.get("lon")),
            "ele": float(ele.text) if ele is not None else None,
            "time": time.text.strip() if time is not None else None,
        })
    return points


def track_name(text):
    """The first <name> in the file, or "Unnamed track"."""
    root = ElementTree.fromstring(text)
    name = root.find(f"{GPX}trk/{GPX}name")
    return name.text.strip() if name is not None and name.text else "Unnamed track"


def summary(text):
    """What the program prints, as a dict."""
    points = read_points(text)
    return {"name": track_name(text), "points": len(points)}


def main():
    if len(sys.argv) != 2:
        sys.exit("usage: python3 trail.py FILE.gpx")
    with open(sys.argv[1], encoding="utf-8") as file:
        result = summary(file.read())
    print(result["name"])
    print(f"Points: {result['points']}")


if __name__ == "__main__":
    main()
