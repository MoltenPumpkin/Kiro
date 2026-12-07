# Examples: 090 Boss: The Import Wizard

Some cases call a function from `wizard.py`. The rest start `server.py` in an empty folder (a fresh `wizard.db`) and send it requests; a preview sends the file as the body with its name in `X-Filename`. The Strava file is `samples/strava_export.csv`: 3 runs (1, 4 and 6 December) and a ride (2 December). The usual mapping is runs to `running` in km and rides to `cycling` in minutes.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

| Case | Call | Result |
|------|------|--------|
| Strava's date format | `parse_date('Dec 1, 2026, 7:02:11 AM')` | `'2026-12-01'` |
| Rows from a Strava export | `strava_activities(['Activity ID', 'Activity Date', 'Activity Name', 'Activity Type', 'Elapsed Time', 'Distance'], [['11804411', 'Dec 1, 2026, 7:02:11 AM', 'Morning Run', 'Run', '1834', '5.21'], ['11806730', '2026-12-02 17:45:00', 'Commute home', 'Ride', '2950', '18.40']])` | `[{'external_id': '11804411', 'type': 'Run', 'name': 'Morning Run', 'date': '2026-12-01', 'distance_m': 5210, 'duration_s': 1834}, {'external_id': '11806730', 'type': 'Ride', 'name': 'Commute home', 'date': '2026-12-02', 'distance_m': 18400, 'duration_s': 2950}]` |
| A walk from a GPX file | `gpx_activity('evening_walk.gpx', '<?xml version="1.0" encoding="UTF-8"?>\n<gpx version="1.1" creator="Kiro learning path" xmlns="http://www.topografix.com/GPX/1/1">\n  <trk>\n    <name>Evening walk</name>\n    <type>Walk</type>\n    <trkseg>\n      <trkpt lat="51.5000" lon="-0.1200"><ele>10.0</ele><time>2026-12-05T17:30:00Z</time></trkpt>\n      <trkpt lat="51.5045" lon="-0.1200"><ele>14.0</ele><time>2026-12-05T17:36:30Z</time></trkpt>\n      <trkpt lat="51.5090" lon="-0.1200"><ele>12.0</ele><time>2026-12-05T17:43:10Z</time></trkpt>\n      <trkpt lat="51.5090" lon="-0.1128"><ele>15.0</ele><time>2026-12-05T17:50:45Z</time></trkpt>\n    </trkseg>\n  </trk>\n</gpx>\n')` | `{'external_id': 'gpx-2026-12-05T17:30:00Z', 'type': 'Walk', 'name': 'Evening walk', 'date': '2026-12-05', 'distance_m': 1499, 'duration_s': 1245}` |

### Previewing a Strava export

Request 1:

```http
POST /api/import/preview
X-Filename: activities.csv

Activity ID,Activity Date,Activity Name,Activity Type,Elapsed Time,Distance
11804411,"Dec 1, 2026, 7:02:11 AM",Morning Run,Run,1834,5.21
11806730,"Dec 2, 2026, 5:45:00 PM",Commute home,Ride,2950,18.40
11809112,"Dec 4, 2026, 6:58:40 AM",Hill repeats,Run,2702,7.93
11812005,"Dec 6, 2026, 9:15:03 AM",Parkrun,Run,1342,5.00
```

Answer 1:

```text
200

{"source": "strava", "filename": "activities.csv", "count": 4, "types": [{"type": "Run", "count": 3, "first": "2026-12-01", "last": "2026-12-06", "mapping": null, "saved": false}, {"type": "Ride", "count": 1, "first": "2026-12-02", "last": "2026-12-02", "mapping": null, "saved": false}], "activities": [{"external_id": "11804411", "type": "Run", "name": "Morning Run", "date": "2026-12-01", "distance_m": 5210, "duration_s": 1834}, {"external_id": "11806730", "type": "Ride", "name": "Commute home", "date": "2026-12-02", "distance_m": 18400, "duration_s": 2950}, {"external_id": "11809112", "type": "Run", "name": "Hill repeats", "date": "2026-12-04", "distance_m": 7930, "duration_s": 2702}, {"external_id": "11812005", "type": "Run", "name": "Parkrun", "date": "2026-12-06", "distance_m": 5000, "duration_s": 1342}]}
```

### Importing twice

Both commits send the 4 activities that the preview of `samples/strava_export.csv` returns.

Request 1:

```http
POST /api/import/commit

{"source": "strava", "activities": [{"external_id": "11804411", "type": "Run", "name": "Morning Run", "date": "2026-12-01", "distance_m": 5210, "duration_s": 1834}, {"external_id": "11806730", "type": "Ride", "name": "Commute home", "date": "2026-12-02", "distance_m": 18400, "duration_s": 2950}, {"external_id": "11809112", "type": "Run", "name": "Hill repeats", "date": "2026-12-04", "distance_m": 7930, "duration_s": 2702}, {"external_id": "11812005", "type": "Run", "name": "Parkrun", "date": "2026-12-06", "distance_m": 5000, "duration_s": 1342}], "mapping": {"Run": {"metric": "running", "field": "distance_km"}, "Ride": {"metric": "cycling", "field": "minutes"}}, "remember": false}
```

Answer 1:

```text
200

{"added": 4, "updated": 0, "skipped": 0}
```

Request 2:

```http
POST /api/import/commit

{"source": "strava", "activities": [{"external_id": "11804411", "type": "Run", "name": "Morning Run", "date": "2026-12-01", "distance_m": 5210, "duration_s": 1834}, {"external_id": "11806730", "type": "Ride", "name": "Commute home", "date": "2026-12-02", "distance_m": 18400, "duration_s": 2950}, {"external_id": "11809112", "type": "Run", "name": "Hill repeats", "date": "2026-12-04", "distance_m": 7930, "duration_s": 2702}, {"external_id": "11812005", "type": "Run", "name": "Parkrun", "date": "2026-12-06", "distance_m": 5000, "duration_s": 1342}], "mapping": {"Run": {"metric": "running", "field": "distance_km"}, "Ride": {"metric": "cycling", "field": "minutes"}}, "remember": false}
```

Answer 2:

```text
200

{"added": 0, "updated": 4, "skipped": 0}
```

Request 3:

```http
GET /api/entries
```

Answer 3:

```text
200

[{"metric": "running", "date": "2026-12-01", "value": 5.21, "source": "strava"}, {"metric": "cycling", "date": "2026-12-02", "value": 49.2, "source": "strava"}, {"metric": "running", "date": "2026-12-04", "value": 7.93, "source": "strava"}, {"metric": "running", "date": "2026-12-06", "value": 5.0, "source": "strava"}]
```

### A whole Strava ZIP

The ZIP holds `export_9001/activities.csv` (the sample Strava export) and `export_9001/media/readme.txt`.

Request 1:

```http
POST /api/import/preview
X-Filename: export_9001.zip

(a ZIP file holding: export_9001/activities.csv, export_9001/media/readme.txt)
```

Answer 1:

```text
200

{"source": "strava", "filename": "export_9001.zip", "count": 4, "types": [{"type": "Run", "count": 3, "first": "2026-12-01", "last": "2026-12-06", "mapping": null, "saved": false}, {"type": "Ride", "count": 1, "first": "2026-12-02", "last": "2026-12-02", "mapping": null, "saved": false}], "activities": [{"external_id": "11804411", "type": "Run", "name": "Morning Run", "date": "2026-12-01", "distance_m": 5210, "duration_s": 1834}, {"external_id": "11806730", "type": "Ride", "name": "Commute home", "date": "2026-12-02", "distance_m": 18400, "duration_s": 2950}, {"external_id": "11809112", "type": "Run", "name": "Hill repeats", "date": "2026-12-04", "distance_m": 7930, "duration_s": 2702}, {"external_id": "11812005", "type": "Run", "name": "Parkrun", "date": "2026-12-06", "distance_m": 5000, "duration_s": 1342}]}
```

### Remembered choices

The commit sends the 4 sample activities with remember on; the preview is a later export with one more ride.

Request 1:

```http
POST /api/import/commit

{"source": "strava", "activities": [{"external_id": "11804411", "type": "Run", "name": "Morning Run", "date": "2026-12-01", "distance_m": 5210, "duration_s": 1834}, {"external_id": "11806730", "type": "Ride", "name": "Commute home", "date": "2026-12-02", "distance_m": 18400, "duration_s": 2950}, {"external_id": "11809112", "type": "Run", "name": "Hill repeats", "date": "2026-12-04", "distance_m": 7930, "duration_s": 2702}, {"external_id": "11812005", "type": "Run", "name": "Parkrun", "date": "2026-12-06", "distance_m": 5000, "duration_s": 1342}], "mapping": {"Run": {"metric": "running", "field": "distance_km"}, "Ride": {"metric": "cycling", "field": "minutes"}}, "remember": true}
```

Answer 1:

```text
200

{"added": 4, "updated": 0, "skipped": 0}
```

Request 2:

```http
POST /api/import/preview
X-Filename: activities.csv

Activity ID,Activity Date,Activity Name,Activity Type,Elapsed Time,Distance
11804411,"Dec 1, 2026, 7:02:11 AM",Morning Run,Run,1834,5.21
11806730,"Dec 2, 2026, 5:45:00 PM",Commute home,Ride,2950,18.40
11809112,"Dec 4, 2026, 6:58:40 AM",Hill repeats,Run,2702,7.93
11812005,"Dec 6, 2026, 9:15:03 AM",Parkrun,Run,1342,5.00
11815550,"Dec 7, 2026, 7:30:00 AM",Easy spin,Ride,1800,10.5
```

Answer 2:

```text
200

{"source": "strava", "filename": "activities.csv", "count": 5, "types": [{"type": "Run", "count": 3, "first": "2026-12-01", "last": "2026-12-06", "mapping": {"metric": "running", "field": "distance_km"}, "saved": true}, {"type": "Ride", "count": 2, "first": "2026-12-02", "last": "2026-12-07", "mapping": {"metric": "cycling", "field": "minutes"}, "saved": true}], "activities": [{"external_id": "11804411", "type": "Run", "name": "Morning Run", "date": "2026-12-01", "distance_m": 5210, "duration_s": 1834}, {"external_id": "11806730", "type": "Ride", "name": "Commute home", "date": "2026-12-02", "distance_m": 18400, "duration_s": 2950}, {"external_id": "11809112", "type": "Run", "name": "Hill repeats", "date": "2026-12-04", "distance_m": 7930, "duration_s": 2702}, {"external_id": "11812005", "type": "Run", "name": "Parkrun", "date": "2026-12-06", "distance_m": 5000, "duration_s": 1342}, {"external_id": "11815550", "type": "Ride", "name": "Easy spin", "date": "2026-12-07", "distance_m": 10500, "duration_s": 1800}]}
```

## Edge cases

| Case | Call | Result |
|------|------|--------|
| Numbers with commas | `number('1,234.5')` | `1234.5` |
| A row without a date | `strava_activities(['Activity ID', 'Activity Date', 'Activity Type'], [['1', 'someday', 'Run'], ['', '2026-12-01', 'Run'], ['3', '2026-12-03', '', 'x']])` | `[{'external_id': '3', 'type': 'Activity', 'name': '', 'date': '2026-12-03', 'distance_m': None, 'duration_s': None}]` |

### A ZIP of GPX files, one broken

The ZIP holds two good GPX walks, a broken one and a text file.

Request 1:

```http
POST /api/import/preview
X-Filename: watch.zip

(a ZIP file holding: walks/evening.gpx, walks/lunch.gpx, walks/broken.gpx, notes.txt)
```

Answer 1:

```text
200

{"source": "gpx", "filename": "watch.zip", "count": 2, "types": [{"type": "Walk", "count": 2, "first": "2026-12-05", "last": "2026-12-06", "mapping": null, "saved": false}], "activities": [{"external_id": "gpx-2026-12-05T17:30:00Z", "type": "Walk", "name": "Evening walk", "date": "2026-12-05", "distance_m": 1499, "duration_s": 1245}, {"external_id": "gpx-2026-12-06T12:30:00Z", "type": "Walk", "name": "Lunch walk", "date": "2026-12-06", "distance_m": 1499, "duration_s": 1245}]}
```

### A later export adds only what's new

The second commit sends a later export: the same 4 workouts and a new ride on 7 December.

Request 1:

```http
POST /api/import/commit

{"source": "strava", "activities": [{"external_id": "11804411", "type": "Run", "name": "Morning Run", "date": "2026-12-01", "distance_m": 5210, "duration_s": 1834}, {"external_id": "11806730", "type": "Ride", "name": "Commute home", "date": "2026-12-02", "distance_m": 18400, "duration_s": 2950}, {"external_id": "11809112", "type": "Run", "name": "Hill repeats", "date": "2026-12-04", "distance_m": 7930, "duration_s": 2702}, {"external_id": "11812005", "type": "Run", "name": "Parkrun", "date": "2026-12-06", "distance_m": 5000, "duration_s": 1342}], "mapping": {"Run": {"metric": "running", "field": "distance_km"}, "Ride": {"metric": "cycling", "field": "minutes"}}}
```

Answer 1:

```text
200

{"added": 4, "updated": 0, "skipped": 0}
```

Request 2:

```http
POST /api/import/commit

{"source": "strava", "activities": [{"external_id": "11804411", "type": "Run", "name": "Morning Run", "date": "2026-12-01", "distance_m": 5210, "duration_s": 1834}, {"external_id": "11806730", "type": "Ride", "name": "Commute home", "date": "2026-12-02", "distance_m": 18400, "duration_s": 2950}, {"external_id": "11809112", "type": "Run", "name": "Hill repeats", "date": "2026-12-04", "distance_m": 7930, "duration_s": 2702}, {"external_id": "11812005", "type": "Run", "name": "Parkrun", "date": "2026-12-06", "distance_m": 5000, "duration_s": 1342}, {"external_id": "11815550", "type": "Ride", "name": "Easy spin", "date": "2026-12-07", "distance_m": 10500, "duration_s": 1800}], "mapping": {"Run": {"metric": "running", "field": "distance_km"}, "Ride": {"metric": "cycling", "field": "minutes"}}}
```

Answer 2:

```text
200

{"added": 1, "updated": 4, "skipped": 0}
```

Request 3:

```http
GET /api/entries
```

Answer 3:

```text
200

[{"metric": "running", "date": "2026-12-01", "value": 5.21, "source": "strava"}, {"metric": "cycling", "date": "2026-12-02", "value": 49.2, "source": "strava"}, {"metric": "running", "date": "2026-12-04", "value": 7.93, "source": "strava"}, {"metric": "running", "date": "2026-12-06", "value": 5.0, "source": "strava"}, {"metric": "cycling", "date": "2026-12-07", "value": 30.0, "source": "strava"}]
```

## Invalid input

### No file name

Request 1:

```http
POST /api/import/preview

Activity ID,Activity Date,Activity Name,Activity Type,Elapsed Time,Distance
11804411,"Dec 1, 2026, 7:02:11 AM",Morning Run,Run,1834,5.21
11806730,"Dec 2, 2026, 5:45:00 PM",Commute home,Ride,2950,18.40
11809112,"Dec 4, 2026, 6:58:40 AM",Hill repeats,Run,2702,7.93
11812005,"Dec 6, 2026, 9:15:03 AM",Parkrun,Run,1342,5.00
```

Answer 1:

```text
400

{"error": "Send the file's name in an X-Filename header."}
```

### Not a file it knows

Request 1:

```http
POST /api/import/preview
X-Filename: photo.pdf

%PDF-1.7 ...
```

Answer 1:

```text
400

{"error": "Use a CSV, GPX or ZIP file."}
```

### Too big

The request says its body is 5,000,000 bytes long.

Request 1:

```http
POST /api/import/preview
X-Filename: huge.csv
Content-Length: 5000000

Activity ID
```

Answer 1:

```text
413

{"error": "That file is too big (2 MB at most)."}
```

### A CSV that isn't from Strava

Request 1:

```http
POST /api/import/preview
X-Filename: water.csv

Day,Glasses
2026-12-01,3
```

Answer 1:

```text
400

{"error": "This CSV isn't a Strava export (it needs Activity ID, Activity Date and Activity Type)."}
```

Request 2:

```http
POST /api/import/preview
X-Filename: empty.csv

Activity ID,Activity Date,Activity Type
```

Answer 2:

```text
400

{"error": "This CSV has no rows of data."}
```

### A commit that makes no sense

Request 1:

```http
POST /api/import/commit

{not json
```

Answer 1:

```text
400

{"error": "The body must be JSON."}
```

Request 2:

```http
POST /api/import/commit

{"source": "strava", "activities": "all of them"}
```

Answer 2:

```text
400

{"error": "Send source, activities and mapping."}
```

Request 3:

```http
GET /api/entries
```

Answer 3:

```text
200

[]
```
