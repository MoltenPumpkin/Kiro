# Kiro

A small personal tracker: log habits, counts and measurements, see them as
heatmaps, and bring in workouts from Strava, Garmin and spreadsheets. It's a
stand-in until the full cross-platform Kiro is ready, so it is built to be
simple to run and easy to move away from. Everything lives in one SQLite
file, `my_data.db`, and can be exported to JSON or CSV at any time.

## Running it

You need Python 3.9 or newer. Nothing needs installing: the backend uses only
Python's standard library, and Vue comes bundled in `web/vendor/`.

```bash
python3 server.py --open
```

That serves Kiro at http://localhost:8000 (use `--port` to change it). The
server only listens on your own computer.

The first run upgrades `my_data.db` in place. It adds a few columns and tables
and changes none of your existing rows. To try Kiro on a copy instead, point
`KIRO_DB` at another file:

```bash
KIRO_DB=/path/to/copy.db python3 server.py
```

There is also a small command-line tool:

```bash
python3 app.py log lift 1 --notes "leg day"
```

```bash
python3 app.py show
```

```bash
python3 app.py export backup.json
```

## What you can track

Each metric has a **kind**:

| Kind     | Logged as                        | Example            |
|----------|----------------------------------|--------------------|
| Yes / No | a Yes or No each day             | meditate, no sugar |
| Count    | taps that add up (+1, +250 ...)  | water, push-ups    |
| Number   | a measured value                 | weight, sleep      |

When a day has several entries, the metric's setting decides how they combine:
add up, average, highest, lowest, latest or number of entries.

A metric can also have:
- a unit;
- a daily goal: the heatmap and the progress bar measure against it;
- an icon and a color;
- **"Show each day's number in its square"**: Insights then shows a month
  calendar with each day's value written in it, instead of the year heatmap.
  The `#` button on Insights switches this too.

## Pages

- **Today**: one card per metric, for quick logging. There are Yes/No
  buttons, a +/− counter or a number box, plus a 14-day strip. Click any
  square or the pen to open that day's entries.
- **Insights**: a year heatmap (or month calendars with numbers) and stats
  for each metric: totals, averages, best day, streaks, goal days.
- **Entries**: every entry, filtered by metric, source or date. It also has
  the CSV and JSON backup downloads.
- **Import**: Strava sync, file imports and import history.
- **Metrics**: add, edit, reorder and delete metrics.

Changes can be undone from the message at the bottom of the screen.

## Importing data

Drop files on the Import page. Nothing is saved until you have checked the
preview and pressed Import.

| File | From |
|------|------|
| `.zip` or `activities.csv` | Strava's "Download your data" export |
| `.csv` | Garmin Connect, Activities → All Activities → Export CSV |
| `.gpx`, `.tcx` | a single activity from Garmin, Strava or most other apps |
| any other `.csv` | your own spreadsheet: pick the date, value and notes columns |
| `.json` | a Kiro backup |

For workouts, you choose which metric each activity type goes into and what
to log from it:
- one per activity;
- distance, in km or miles;
- minutes;
- hours;
- calories;
- climbing.

Kiro remembers your choices for next time. Activities keep their original ID,
so importing the same export again updates them rather than adding
duplicates.

FIT files aren't supported yet; export GPX or TCX instead.

### Strava sync

1. Create an API application at https://www.strava.com/settings/api. Any name
   and website will do; set **Authorization Callback Domain** to `localhost`.
2. On Kiro's Import page, paste the Client ID and Client Secret and press Save.
3. Press **Connect to Strava** and approve. Open Kiro at
   `http://localhost:8000`, not `127.0.0.1`, so Strava can send you back.
4. Press **Sync new activities** whenever you like. **Full sync** fetches your
   whole history again.

The keys and tokens are kept in your own `my_data.db` and only sent to
Strava.

### Garmin

Garmin has no API for personal use. Use the file exports above instead.

## How it's built

```
server.py            starts the web server (python3 server.py)
app.py               command-line tool
backend/
    db.py            database file, tables, upgrades of older databases
    store.py         metrics, entries, daily totals, streaks, stats, export
    importers.py     reading Strava / Garmin / GPX / TCX / CSV / backup files
    strava.py        Strava sign-in and activity sync
    api.py           the JSON API the page talks to, and serving web/
web/
    index.html       the one HTML page
    styles.css       all the styling
    js/main.js       starts the Vue app: navigation and popups
    js/views/        one file per page
    js/components/   heatmap, month calendar, editors, popups ...
    js/store.js      shared state (metrics list, open popups, messages)
    js/api.js        calls to the backend
    js/util.js       dates, numbers, colors, heatmap levels
    js/icons.js      the icon set
    vendor/          Vue 3 (no build step needed)
```

The frontend is plain Vue 3 with no build step, which makes it easy to move
into a real Vue project later. The backend is a JSON API under `/api/`, so a
future desktop or mobile app can talk to the same endpoints.

### Database

`metrics` holds one row per entry: tracker, date, time, value, data, notes.
The upgrade added two columns to it, `source` (manual, strava, garmin ...)
and `external_id` (the activity's ID in that app).

`trackers` gained `icon`, `kind`, `unit` and `settings`.

New tables:
- `connections`: Strava keys;
- `imports`: import history;
- `import_rules`: remembered activity mappings.
