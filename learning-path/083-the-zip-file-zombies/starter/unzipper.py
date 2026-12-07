"""
unzipper.py: find the workouts in a ZIP file (like a Strava export),
without falling for zip bombs.
"""

import io
import zipfile

MAX_UNZIPPED = 1_000_000            # refuse zips that unpack to more than 1 MB
WORKOUT_TYPES = (".gpx", ".tcx")


def open_zip(data):
    """Bytes -> a ZipFile. Raises ValueError if it isn't a zip."""
    try:
        return zipfile.ZipFile(io.BytesIO(data))
    except zipfile.BadZipFile:
        raise ValueError("That zip file can't be opened.") from None


def check_size(archive):
    """Raise ValueError if the files would unpack to more than MAX_UNZIPPED bytes."""
    total = sum(info.compress_size for info in archive.infolist())
    if total > MAX_UNZIPPED:
        raise ValueError("That zip file is too big to unpack.")
    return total


def workout_names(archive):
    """Every GPX or TCX file in the zip, in any folder, sorted."""
    names = []
    for info in archive.infolist():
        if info.is_dir() or "/" in info.filename:
            continue
        if info.filename.endswith(WORKOUT_TYPES):
            names.append(info.filename)
    return sorted(names)


def read_workouts(data):
    """{name: text} for every workout in the zip."""
    archive = open_zip(data)
    check_size(archive)
    return {name: archive.read(name).decode("utf-8") for name in workout_names(archive)}


def summary(data):
    """How many files the zip holds, how big they are unpacked, and its workouts."""
    archive = open_zip(data)
    size = check_size(archive)
    return {
        "files": sum(1 for info in archive.infolist() if not info.is_dir()),
        "unzipped_bytes": size,
        "workouts": workout_names(archive),
    }
