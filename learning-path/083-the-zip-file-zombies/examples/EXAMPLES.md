# Examples: 083 The Zip File Zombies

Each case calls `probe.call(function, files)` from `tests/probe.py`: it builds a zip in memory from `files` (name: text, `{"zeros": n}` for n zero bytes, or `null` for a folder entry) and calls that function from `unzipper.py` with it.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

| Case | Call | Result |
|------|------|--------|
| A plain zip | `call('summary', {'walk.gpx': '<gpx/>', 'ride.tcx': '<TrainingCenterDatabase/>', 'notes.txt': 'hello'})` | `{'files': 3, 'unzipped_bytes': 36, 'workouts': ['ride.tcx', 'walk.gpx']}` |
| Reading the workouts | `call('read_workouts', {'walk.gpx': '<gpx>walk</gpx>', 'notes.txt': 'hello'})` | `{'walk.gpx': '<gpx>walk</gpx>'}` |
| A Strava-style export | `call('workout_names', {'Strava/activities.csv': 'Activity ID', 'Strava/activities/run.gpx': '<gpx/>'})` | `['Strava/activities/run.gpx']` |
| Workouts in two folders | `call('read_workouts', {'2025/a.gpx': '<gpx>a</gpx>', '2026/december/b.tcx': '<tcx>b</tcx>', 'top.gpx': '<gpx>top</gpx>'})` | `{'2025/a.gpx': '<gpx>a</gpx>', '2026/december/b.tcx': '<tcx>b</tcx>', 'top.gpx': '<gpx>top</gpx>'}` |

## Edge cases

| Case | Call | Result |
|------|------|--------|
| Capital letters | `call('workout_names', {'RIDE.GPX': '<gpx/>', 'swim.Tcx': '<tcx/>', 'readme.md': 'hi'})` | `['RIDE.GPX', 'swim.Tcx']` |
| Folder entries don't count | `call('summary', {'export/': None, 'export/activities/': None, 'export/activities/run.gpx': '<gpx/>'})` | `{'files': 1, 'unzipped_bytes': 6, 'workouts': ['export/activities/run.gpx']}` |
| Exactly the limit | `call('summary', {'padding.bin': {'zeros': 1000000}})` | `{'files': 1, 'unzipped_bytes': 1000000, 'workouts': []}` |

## Invalid input

| Case | Call | Result |
|------|------|--------|
| A zip bomb | `call('read_workouts', {'walk.gpx': '<gpx/>', 'bomb.bin': {'zeros': 5000000}})` | raises `ValueError` |
| A zip bomb in the summary | `call('summary', {'one.bin': {'zeros': 600000}, 'two.bin': {'zeros': 600000}})` | raises `ValueError` |
| Not a zip at all | `call('read_workouts', 'not a zip')` | raises `ValueError` |
| No workouts | `call('read_workouts', {'photo.jpg': 'not really', 'activities.txt': 'nope'})` | `{}` |
