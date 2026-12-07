"""
trail.py: what happened on a walk, from its GPX file.

    python3 trail.py hike.gpx
"""

import math
import sys
from datetime import datetime
from xml.etree import ElementTree


def distance_between(lat1, lon1, lat2, lon2):
    """Metres between two GPS points (the haversine formula)."""
    radius = 6371000
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp, dl = math.radians(lat2 - lat1), math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * radius * math.asin(math.sqrt(a))


def local_name(tag):
    """A tag without its namespace: '{http://...}trkpt' -> 'trkpt'."""
    return tag.rsplit("}", 1)[-1]


def parse(text):
    """The root element of a GPX file, or ValueError."""
    try:
        root = ElementTree.fromstring(text)
    except ElementTree.ParseError:
        raise ValueError("not a GPX file") from None
    if local_name(root.tag) != "gpx":
        raise ValueError("not a GPX file")
    return root


def first_child(element, name):
    """The first element called `name` directly inside `element`, or None."""
    return next((child for child in element if local_name(child.tag) == name), None)


def read_points(text):
    """GPX text -> [{"lat", "lon", "ele", "time"}], in order. ele and time may be None."""
    points = []
    for point in parse(text).iter():
        if local_name(point.tag) != "trkpt":
            continue
        ele = first_child(point, "ele")
        time = first_child(point, "time")
        points.append({
            "lat": float(point.get("lat")),
            "lon": float(point.get("lon")),
            "ele": float(ele.text) if ele is not None else None,
            "time": time.text.strip() if time is not None else None,
        })
    return points


def track_name(text):
    """The first <name> in the file, or "Unnamed track"."""
    for element in parse(text).iter():
        if local_name(element.tag) == "name" and element.text and element.text.strip():
            return element.text.strip()
    return "Unnamed track"


def total_distance(points):
    """Metres along the track, rounded to 1 decimal."""
    metres = sum(distance_between(a["lat"], a["lon"], b["lat"], b["lon"])
                 for a, b in zip(points, points[1:]))
    return round(metres, 1)


def total_climb(points):
    """The sum of every rise in elevation, rounded to 1 decimal; None if no elevations."""
    heights = [point["ele"] for point in points if point["ele"] is not None]
    if not heights:
        return None
    return round(sum(max(0, b - a) for a, b in zip(heights, heights[1:])), 1)


def moment(stamp):
    return datetime.fromisoformat(stamp.replace("Z", "+00:00"))


def duration(points):
    """Whole seconds from the first to the last timed point; None with fewer than 2."""
    times = [moment(point["time"]) for point in points if point["time"]]
    if len(times) < 2:
        return None
    return int((times[-1] - times[0]).total_seconds())


def clock(seconds):
    """3725 -> "1:02:05"."""
    return f"{seconds // 3600}:{seconds % 3600 // 60:02d}:{seconds % 60:02d}"


def summary(text):
    """What the program prints, as a dict."""
    points = read_points(text)
    if not points:
        raise ValueError("no track points")
    seconds = duration(points)
    return {
        "name": track_name(text),
        "points": len(points),
        "distance_km": round(total_distance(points) / 1000, 2),
        "climb_m": total_climb(points),
        "time": None if seconds is None else clock(seconds),
    }


def main():
    if len(sys.argv) != 2:
        sys.exit("usage: python3 trail.py FILE.gpx")
    with open(sys.argv[1], encoding="utf-8") as file:
        try:
            result = summary(file.read())
        except ValueError as error:
            sys.exit(f"trail: {error}")
    print(result["name"])
    print(f"Points: {result['points']}")
    print(f"Distance: {result['distance_km']} km")
    print(f"Climb: {'unknown' if result['climb_m'] is None else str(result['climb_m']) + ' m'}")
    print(f"Time: {result['time'] or 'unknown'}")


if __name__ == "__main__":
    main()
