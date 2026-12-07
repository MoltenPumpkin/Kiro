"""
probe.py: builds zip files in memory for the example cases.

call(function, files) builds a zip from `files` and returns
unzipper.<function>(zip bytes), or unzipper.<function>(the zip) for
workout_names, which takes an open ZipFile.

`files` is {name: contents}, where contents is:
  - text, stored as UTF-8;
  - {"zeros": n}, n zero bytes (they compress to almost nothing);
  - null, a folder entry (the name should end in "/").
`files` can also be the text "not a zip", for some bytes that aren't one.
"""

import io
import zipfile

import harness  # noqa: F401  (lets `import unzipper` find the code being checked)
import unzipper


def build(files):
    if files == "not a zip":
        return b"PK? no, just some text"
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as archive:
        for name, contents in files.items():
            if contents is None:
                archive.writestr(zipfile.ZipInfo(name), b"")
            elif isinstance(contents, dict):
                archive.writestr(name, bytes(contents["zeros"]))
            else:
                archive.writestr(name, contents.encode("utf-8"))
    return buffer.getvalue()


def call(function, files):
    data = build(files)
    if function == "workout_names":
        return unzipper.workout_names(unzipper.open_zip(data))
    return getattr(unzipper, function)(data)
