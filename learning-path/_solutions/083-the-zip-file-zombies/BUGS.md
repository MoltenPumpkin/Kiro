# Bugs in 083 The Zip File Zombies

There were **3** bugs.

## Bug 1: files in folders are skipped

- **Where:** `unzipper.py`, `workout_names()`: `if info.is_dir() or "/" in info.filename: continue`.
- **What happened:** a name with a `/` in it is a file inside a folder,
  and that's where real exports keep their workouts
  (`Strava/activities/run.gpx`). The check threw all of them away, so a
  real export looked empty.
- **Fix:** skip only folder entries: `if info.is_dir(): continue`.
- **Cases that show it:** "A Strava-style export", "Workouts in two
  folders", "Folder entries don't count".

## Bug 2: the extension check cares about capitals

- **Where:** `unzipper.py`, `workout_names()`:
  `info.filename.endswith(WORKOUT_TYPES)`.
- **What happened:** some devices write `RIDE.GPX`, which doesn't end in
  `.gpx`, so it was ignored.
- **Fix:** compare the lower-case name: `info.filename.lower().endswith(WORKOUT_TYPES)`.
- **Cases that show it:** "Capital letters".

## Bug 3: the size check adds up the compressed sizes

- **Where:** `unzipper.py`, `check_size()`: `info.compress_size`.
- **What happened:** a zip bomb is small *compressed*: 5 MB of zeros
  fit in about 5 KB, so the check let it through, and reading it would
  have unpacked all of it. The reported `unzipped_bytes` was wrong too.
- **Fix:** add up `info.file_size`, the size once unpacked, which the zip's
  index gives without reading anything.
- **Cases that show it:** "A zip bomb", "A zip bomb in the summary",
  "Exactly the limit", "A plain zip".
