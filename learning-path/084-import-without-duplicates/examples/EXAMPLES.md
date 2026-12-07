# Examples: 084 Import Without Duplicates

Each case calls `probe.play(steps)` from `tests/probe.py` on a fresh database. A step `[name, arg, ...]` calls `importer.name(con, arg, ...)`; `["rows"]` lists every entry as `[metric, date, value, source, external_id]`. `SAMPLE` is 5 activities (3 runs on 1, 4 and 6 December, a ride on the 2nd, a swim on the 5th), `LATER` a later export of the same account (run 9003 is now 8.4 km, and a new ride 9006), and `MAP` maps runs to `running` (km) and rides to `cycling` (minutes), skipping swims.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

| Case | Call | Result |
|------|------|--------|
| A first import | `play([['save', 'strava', 'SAMPLE', 'MAP'], ['rows']])` | `[{'added': 4, 'updated': 0, 'skipped': 1}, [['running', '2026-12-01', 5.2, 'strava', '9001'], ['cycling', '2026-12-02', 50.0, 'strava', '9002'], ['running', '2026-12-04', 8.0, 'strava', '9003'], ['running', '2026-12-06', 3.1, 'strava', '9005']]]` |
| The same file twice | `play([['save', 'strava', 'SAMPLE', 'MAP'], ['save', 'strava', 'SAMPLE', 'MAP'], ['rows']])` | `[{'added': 4, 'updated': 0, 'skipped': 1}, {'added': 0, 'updated': 4, 'skipped': 1}, [['running', '2026-12-01', 5.2, 'strava', '9001'], ['cycling', '2026-12-02', 50.0, 'strava', '9002'], ['running', '2026-12-04', 8.0, 'strava', '9003'], ['running', '2026-12-06', 3.1, 'strava', '9005']]]` |
| A later export | `play([['save', 'strava', 'SAMPLE', 'MAP'], ['save', 'strava', 'LATER', 'MAP'], ['rows']])` | `[{'added': 4, 'updated': 0, 'skipped': 1}, {'added': 1, 'updated': 4, 'skipped': 1}, [['running', '2026-12-01', 5.2, 'strava', '9001'], ['cycling', '2026-12-02', 50.0, 'strava', '9002'], ['running', '2026-12-04', 8.4, 'strava', '9003'], ['running', '2026-12-06', 3.1, 'strava', '9005'], ['cycling', '2026-12-07', 40.0, 'strava', '9006']]]` |
| The preview | `play([['preview', 'strava', 'SAMPLE']])` | `[[{'type': 'Run', 'count': 3, 'first': '2026-12-01', 'last': '2026-12-06', 'mapping': None, 'saved': False}, {'type': 'Ride', 'count': 1, 'first': '2026-12-02', 'last': '2026-12-02', 'mapping': None, 'saved': False}, {'type': 'Swim', 'count': 1, 'first': '2026-12-05', 'last': '2026-12-05', 'mapping': None, 'saved': False}]]` |
| Remembered rules | `play([['save_rules', 'strava', 'MAP'], ['get_rules', 'strava'], ['preview', 'strava', 'LATER']])` | `[None, {'Ride': {'metric': 'cycling', 'field': 'minutes'}, 'Run': {'metric': 'running', 'field': 'distance_km'}}, [{'type': 'Run', 'count': 3, 'first': '2026-12-01', 'last': '2026-12-06', 'mapping': {'metric': 'running', 'field': 'distance_km'}, 'saved': True}, {'type': 'Ride', 'count': 2, 'first': '2026-12-02', 'last': '2026-12-07', 'mapping': {'metric': 'cycling', 'field': 'minutes'}, 'saved': True}, {'type': 'Swim', 'count': 1, 'first': '2026-12-05', 'last': '2026-12-05', 'mapping': None, 'saved': False}]]` |

## Edge cases

| Case | Call | Result |
|------|------|--------|
| Same IDs, different source | `play([['save', 'strava', 'SAMPLE', 'MAP'], ['save', 'garmin', 'SAMPLE', 'MAP'], ['rows']])` | `[{'added': 4, 'updated': 0, 'skipped': 1}, {'added': 4, 'updated': 0, 'skipped': 1}, [['running', '2026-12-01', 5.2, 'strava', '9001'], ['cycling', '2026-12-02', 50.0, 'strava', '9002'], ['running', '2026-12-04', 8.0, 'strava', '9003'], ['running', '2026-12-06', 3.1, 'strava', '9005'], ['running', '2026-12-01', 5.2, 'garmin', '9001'], ['cycling', '2026-12-02', 50.0, 'garmin', '9002'], ['running', '2026-12-04', 8.0, 'garmin', '9003'], ['running', '2026-12-06', 3.1, 'garmin', '9005']]]` |
| Changing the mapping moves the rows | `play([['save', 'strava', 'SAMPLE', 'MAP'], ['save', 'strava', 'SAMPLE', {'Run': {'metric': 'workouts', 'field': 'count'}}], ['rows']])` | `[{'added': 4, 'updated': 0, 'skipped': 1}, {'added': 0, 'updated': 3, 'skipped': 2}, [['workouts', '2026-12-01', 1.0, 'strava', '9001'], ['cycling', '2026-12-02', 50.0, 'strava', '9002'], ['workouts', '2026-12-04', 1.0, 'strava', '9003'], ['workouts', '2026-12-06', 1.0, 'strava', '9005']]]` |
| A newer rule replaces the old one | `play([['save_rules', 'strava', 'MAP'], ['save_rules', 'strava', {'Run': {'metric': 'workouts', 'field': 'count'}}], ['get_rules', 'strava'], ['get_rules', 'garmin']])` | `[None, None, {'Ride': {'metric': 'cycling', 'field': 'minutes'}, 'Run': {'metric': 'workouts', 'field': 'count'}}, {}]` |
| An empty export | `play([['preview', 'strava', []], ['save', 'strava', [], 'MAP']])` | `[[], {'added': 0, 'updated': 0, 'skipped': 0}]` |

## Invalid input

| Case | Call | Result |
|------|------|--------|
| Nothing mapped | `play([['save', 'strava', 'SAMPLE', {}], ['rows']])` | `[{'added': 0, 'updated': 0, 'skipped': 5}, []]` |
| No distance for a distance metric | `play([['save', 'strava', [{'external_id': '7', 'type': 'Yoga', 'date': '2026-12-03', 'duration_s': 3600}], {'Yoga': {'metric': 'yoga', 'field': 'distance_km'}}], ['rows']])` | `[{'added': 0, 'updated': 0, 'skipped': 1}, []]` |
| Skipped types aren't remembered | `play([['save_rules', 'strava', {'Swim': {'metric': None}, 'Walk': None}], ['get_rules', 'strava']])` | `[None, {}]` |
