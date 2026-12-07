# 083 · The Zip File Zombies

**Unit 9: Imports, integrations and running for real** · Assignment 83 of 100 · Type: **Debug** (3 bugs) · Time: about 75 minutes

## Mission

Strava's "download all my data" button gives you one big ZIP file, with
your workouts tucked away in folders inside. The unzipper should find
every GPX and TCX file in it, and refuse **zip bombs**: tiny files that
unpack into gigabytes and eat the computer alive. Right now it finds
almost nothing in a real export, and a zip bomb walks straight in. Find
the **3** bugs.

## What you'll learn

- Reading ZIP archives in memory: `zipfile.ZipFile(io.BytesIO(data))`.
- `infolist()`: each file's name, size, and compressed size.
- Why you check the **unpacked** size before unpacking anything.

## Why it matters

When you upload a Strava export to Kiro, `preview_zip()` in
`backend/importers.py` opens it from memory, refuses it if the files add
up to more than `MAX_UNZIPPED` (500 MB) **before** reading any of them,
and then looks through every name, in any folder, for `activities.csv`
or GPX/TCX files, whatever the case of their extension.

## The concept

```python
import io, zipfile

archive = zipfile.ZipFile(io.BytesIO(data))     # bytes in memory, no file on disk
for info in archive.infolist():
    info.filename        # 'export/activities/run.gpx' (folders are part of the name)
    info.file_size       # bytes once unpacked
    info.compress_size   # bytes inside the zip
    info.is_dir()        # True for a folder entry like 'export/'
archive.read("export/activities/run.gpx")      # the unpacked bytes
```

Names inside a zip always use `/`, and a file in a folder is just a name
with slashes in it. A folder can also have its own entry, ending in `/`.

**Zip bombs.** Compression is great at repetition: 5 MB of zeros squeeze
into about 5 KB. A malicious file can repeat that trick until a few
kilobytes unpack into terabytes. The defence is cheap: the zip's index
already says how big each file will be once unpacked (`file_size`), so add
those up and refuse **before** you read a single file. The compressed
size tells you nothing about that.

## Your tasks

1. Run the checks and read the failing cases.
2. Find and fix the 3 bugs in `starter/unzipper.py`. The tests build their
   zip files in memory (see `tests/probe.py`) and call your functions.
3. Write each bug down: where it was, what it did, and how you fixed it.

## Done when

All 11 cases in `examples/EXAMPLES.md` pass. Three of them:

| Zip holds | Call | Result |
|-----------|------|--------|
| `Strava/activities/run.gpx` | `workout_names` | `["Strava/activities/run.gpx"]` |
| `RIDE.GPX` | `workout_names` | `["RIDE.GPX"]` |
| 5 MB of zeros in `bomb.bin` | `read_workouts` | `ValueError` |

```bash
python3 -m unittest discover -s tests -v
```

## Stretch goal

Also refuse a zip with more than 10,000 files in it, however small they
are, and say why.

## Reflect

- Which bug would have hurt real users first? Which one is the security
  hole?
- Why is it fine to trust `file_size` from the zip's index here? (What
  happens if a liar zip claims a small size and then unpacks to more?)

## Hints

<details><summary>Hint 1</summary>

Print `archive.namelist()` for a real export. Then read the loop in
`workout_names()` line by line: which names does it throw away?

</details>

<details><summary>Hint 2</summary>

`".GPX".endswith(".gpx")` is `False`.

</details>

<details><summary>Hint 3</summary>

Which of `file_size` and `compress_size` says how big a file is
**unpacked**?

</details>
