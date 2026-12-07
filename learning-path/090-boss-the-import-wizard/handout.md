# 090 · Boss: The Import Wizard

**Unit 9: Imports, integrations and running for real** · Assignment 90 of 100 · Type: **Build** (boss level) · Time: about 120 minutes

## Mission

Boss level! Build mini-Kiro's **import wizard**: drop in a Strava export
(the CSV, or the whole ZIP) or a GPX file from your watch, see what's
inside, choose which metric each kind of workout goes to, and import. Run
it again next month with a newer export, and only the new workouts are
added: nothing doubles. The page is given; you build the server behind
it.

## What you'll learn

Nothing brand new: this is unit 9 together.

- reading CSV exports and spotting where they came from (81);
- GPX tracks (82) and ZIP files, safely (83);
- preview, map, commit, without duplicates, with remembered choices (84);
- a JSON API taking raw file uploads (unit 5).

## Why it matters

This is Kiro's Import page, end to end. `/api/import/preview` in
`backend/api.py` takes the raw file with its name, `importers.preview()`
works out what it is (`preview_zip`, `preview_csv`, `parse_workout_file`)
and returns the activities grouped by type with saved rules filled in;
`/api/import/commit` saves them with `save_activities()`, which adds or
updates by external ID. Your wizard has the same shape.

## The concept

**Two requests, no state on the server.**

```text
POST /api/import/preview      body: the file's bytes     header: X-Filename: export.zip
<- {"source": "strava", "filename": ..., "count": 5,
    "types": [{"type": "Run", "count": 3, ..., "mapping": {...}, "saved": true}],
    "activities": [...]}

POST /api/import/commit       body: {"source", "activities", "mapping", "remember"}
<- {"added": 2, "updated": 3, "skipped": 0}
```

The preview hands the activities back to the page, and the page sends
them back with your mapping. The server doesn't have to remember
anything between the two requests, so nothing is lost if it restarts in
between.

**Raw uploads.** The page sends the file itself as the body
(`fetch(url, {method: "POST", body: file, headers: {"X-Filename": file.name}})`),
not a form. The server reads exactly `Content-Length` bytes. Check that
number **before** reading: a 2 GB upload should be refused without being
received.

**Dispatch by kind.** One function looks at the name and hands the bytes
to the right reader, and every reader returns the same thing: a list of
activities. Everything after that (preview, mapping, saving) doesn't care
where they came from.

## Your tasks

Given in `starter/`: `formats.py` (CSV, GPX and ZIP reading from 81-83),
`importer.py` (84's preview, save and rules), `static/index.html` (the
wizard page), `samples/` (files to try) and `server.py` with everything
except the two import routes. You write:

1. **`wizard.py`**:
   - `parse_date(text)`: `"2026-12-01"`, `"2026-12-01 07:00:00"` or
     Strava's `"Dec 1, 2026, 7:00:00 AM"` to `"YYYY-MM-DD"`; `None` if
     none of those.
   - `number(text)`: `"1,234.5"` to `1234.5`; `None` if it isn't one.
   - `strava_activities(header, rows)`: an activity per row with an
     `Activity ID` and a readable `Activity Date`: `external_id`, `type`
     (`Activity` if blank), `name`, `date`, `distance_m` (`Distance` is in
     km; rounded to whole metres) and `duration_s` (`Elapsed Time`, whole
     seconds); `None` for numbers that can't be read.
   - `gpx_activity(filename, text)`: `external_id` `gpx-` + the first
     point's time, the track's `type` (or `Activity`) and `name` (or the
     file name), `date` (of the first time), `distance_m` (rounded) and
     `duration_s`. No times: `ValueError`.
   - `read_activities(filename, data)`: `{"source", "activities"}` for a
     `.csv` (must be a Strava export: source `strava`), `.gpx` (source
     `gpx`) or `.zip` (size-checked; its `activities.csv` if it has one,
     otherwise every GPX file in it that can be read; source to match).
     Anything else, or nothing found: `ValueError` with a clear message.
2. **`server.py`**: the two routes, `POST /api/import/preview` and
   `POST /api/import/commit`, as in the concept. Errors answer
   `{"error": "..."}`: 400 for a missing `X-Filename` or a file that
   can't be used, 413 for a body over `MAX_UPLOAD`, 400 for a commit body
   that isn't a JSON object with `source`, `activities` and `mapping`.
3. Run it: `python3 server.py`, open <http://localhost:8090>, import
   `samples/strava_export.csv`, then the same file again, and tick off
   `tests/CHECKLIST.md`.

## Done when

All 16 cases in `examples/EXAMPLES.md` pass and the checklist is ticked.
Three of them:

| Request | Answer |
|---------|--------|
| preview `activities.csv` (a Strava export with 4 workouts) | `200`, types Run (3) and Ride (1) |
| commit it twice | `added 4`, then `updated 4`; still 4 entries |
| preview `photo.pdf` | `400`, `Use a CSV, GPX or ZIP file.` |

```bash
python3 -m unittest discover -s tests -v
```

## Stretch goal

Accept TCX files too (Garmin's XML: `Activity/Lap` elements with
`TotalTimeSeconds` and `DistanceMeters`), in a ZIP or on their own.

## Reflect

- Why does the preview send every activity back to the page instead of
  keeping them on the server?
- Which mistakes from units 5 and 9 would have been easy to make here
  (sizes, encodings, duplicates)? How did you avoid them?

## Hints

<details><summary>Hint 1</summary>

`datetime.strptime(text, "%b %d, %Y, %I:%M:%S %p")` reads
`Dec 1, 2026, 7:00:00 AM`. Try each format in turn and catch the
`ValueError`.

</details>

<details><summary>Hint 2</summary>

For a ZIP with an `activities.csv`, read that member's bytes and call
`read_activities("activities.csv", those_bytes)` again.

</details>

<details><summary>Hint 3</summary>

In the preview route, check `X-Filename` and `Content-Length` before you
call `self.rfile.read(...)`, then:

```python
try:
    found = wizard.read_activities(filename, data)
except ValueError as error:
    return self.send_json(400, {"error": str(error)})
```

</details>
