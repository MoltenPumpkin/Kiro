"""
formats.py: reading the files the wizard accepts (from assignments 81-83).

    decode(data)          file bytes -> text
    read_table(text)      CSV text -> [header, rows]
    read_track(text)      GPX text -> {"name", "type", "points"}
    total_distance(points), duration(points)
    open_zip(data), check_size(archive)
"""

import csv
import io
import math
import zipfile
from datetime import datetime
from xml.etree import ElementTree

MAX_UNZIPPED = 5_000_000              # refuse zips that unpack to more than 5 MB


# ---- CSV (81) ------------------------------------------------------------------

def decode(data):
    """File bytes -> text, without Excel's byte-order mark."""
    try:
        return data.decode("utf-8-sig")
    except UnicodeDecodeError:
        return data.decode("latin-1")


def read_table(text):
    """[header, rows]. Raises ValueError if fewer than 2 rows have anything in them."""
    first_line = text.splitlines()[0] if text else ""
    delimiter = max([",", ";", "\t"], key=first_line.count)
    rows = [row for row in csv.reader(io.StringIO(text), delimiter=delimiter)
            if any(cell.strip() for cell in row)]
    if len(rows) < 2:
        raise ValueError("This CSV has no rows of data.")
    return [[cell.strip() for cell in rows[0]], rows[1:]]


# ---- GPX (82) ------------------------------------------------------------------

def local_name(tag):
    return tag.rsplit("}", 1)[-1]


def read_track(text):
    """GPX text -> {"name", "type", "points": [{"lat", "lon", "ele", "time"}]}."""
    try:
        root = ElementTree.fromstring(text)
    except ElementTree.ParseError:
        raise ValueError("not a GPX file") from None
    if local_name(root.tag) != "gpx":
        raise ValueError("not a GPX file")
    track = {"name": None, "type": None, "points": []}
    for element in root.iter():
        tag = local_name(element.tag)
        if tag in ("name", "type") and track[tag] is None and element.text and element.text.strip():
            track[tag] = element.text.strip()
        elif tag == "trkpt":
            fields = {local_name(child.tag): (child.text or "").strip() for child in element}
            track["points"].append({
                "lat": float(element.get("lat")),
                "lon": float(element.get("lon")),
                "ele": float(fields["ele"]) if fields.get("ele") else None,
                "time": fields.get("time") or None,
            })
    return track


def distance_between(lat1, lon1, lat2, lon2):
    """Metres between two GPS points (the haversine formula)."""
    radius = 6371000
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp, dl = math.radians(lat2 - lat1), math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * radius * math.asin(math.sqrt(a))


def total_distance(points):
    """Metres along the track."""
    return sum(distance_between(a["lat"], a["lon"], b["lat"], b["lon"]) for a, b in zip(points, points[1:]))


def duration(points):
    """Whole seconds from the first to the last timed point; None with fewer than 2."""
    times = [datetime.fromisoformat(p["time"].replace("Z", "+00:00")) for p in points if p["time"]]
    if len(times) < 2:
        return None
    return int((times[-1] - times[0]).total_seconds())


# ---- ZIP (83) ------------------------------------------------------------------

def open_zip(data):
    """Bytes -> a ZipFile. Raises ValueError if it isn't a zip."""
    try:
        return zipfile.ZipFile(io.BytesIO(data))
    except zipfile.BadZipFile:
        raise ValueError("That zip file can't be opened.") from None


def check_size(archive):
    """Raise ValueError if the files would unpack to more than MAX_UNZIPPED bytes."""
    if sum(info.file_size for info in archive.infolist()) > MAX_UNZIPPED:
        raise ValueError("That zip file is too big to unpack.")
