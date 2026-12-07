# Examples: 082 GPX Trail Tracker

Most cases call one function from `trail.py`, with a GPX file's text or a list of points (`{"lat", "lon", "ele", "time"}`). One runs `python3 trail.py hike.gpx`.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

| Case | Call | Result |
|------|------|--------|
| A namespaced tag | `local_name('{http://www.topografix.com/GPX/1/0}ele')` | `'ele'` |
| The morning hike | `summary('<?xml version="1.0" encoding="UTF-8"?>\n<gpx version="1.1" creator="Kiro learning path" xmlns="http://www.topografix.com/GPX/1/1">\n  <trk>\n    <name>Morning hike</name>\n    <type>Hiking</type>\n    <trkseg>\n      <trkpt lat="51.5000" lon="-0.1200"><ele>10.0</ele><time>2026-12-06T09:00:00Z</time></trkpt>\n      <trkpt lat="51.5045" lon="-0.1200"><ele>30.0</ele><time>2026-12-06T09:06:30Z</time></trkpt>\n      <trkpt lat="51.5090" lon="-0.1200"><ele>20.0</ele><time>2026-12-06T09:13:10Z</time></trkpt>\n      <trkpt lat="51.5090" lon="-0.1128"><ele>25.0</ele><time>2026-12-06T09:20:45Z</time></trkpt>\n    </trkseg>\n  </trk>\n</gpx>\n')` | `{'name': 'Morning hike', 'points': 4, 'distance_km': 1.5, 'climb_m': 25.0, 'time': '0:20:45'}` |
| Ups and downs | `total_climb([{'lat': 51.5, 'lon': -0.12, 'ele': 10, 'time': None}, {'lat': 51.501, 'lon': -0.12, 'ele': 30, 'time': None}, {'lat': 51.502, 'lon': -0.12, 'ele': 20, 'time': None}, {'lat': 51.503, 'lon': -0.12, 'ele': 25, 'time': None}])` | `25` |
| A short stroll north | `total_distance([{'lat': 51.5, 'lon': -0.12, 'ele': None, 'time': None}, {'lat': 51.501, 'lon': -0.12, 'ele': None, 'time': None}])` | `111.2` |
| Seconds on the move | `duration([{'lat': 0, 'lon': 0, 'ele': None, 'time': '2026-12-06T09:00:00Z'}, {'lat': 0, 'lon': 0, 'ele': None, 'time': None}, {'lat': 0, 'lon': 0, 'ele': None, 'time': '2026-12-06T10:02:05Z'}])` | `3725` |

### Running the program

File `hike.gpx` before running:

```
<?xml version="1.0" encoding="UTF-8"?>
<gpx version="1.1" creator="Kiro learning path" xmlns="http://www.topografix.com/GPX/1/1">
  <trk>
    <name>Morning hike</name>
    <type>Hiking</type>
    <trkseg>
      <trkpt lat="51.5000" lon="-0.1200"><ele>10.0</ele><time>2026-12-06T09:00:00Z</time></trkpt>
      <trkpt lat="51.5045" lon="-0.1200"><ele>30.0</ele><time>2026-12-06T09:06:30Z</time></trkpt>
      <trkpt lat="51.5090" lon="-0.1200"><ele>20.0</ele><time>2026-12-06T09:13:10Z</time></trkpt>
      <trkpt lat="51.5090" lon="-0.1128"><ele>25.0</ele><time>2026-12-06T09:20:45Z</time></trkpt>
    </trkseg>
  </trk>
</gpx>
```

Command:

```bash
python3 trail.py hike.gpx
```

Output:

```text
Morning hike
Points: 4
Distance: 1.5 km
Climb: 25.0 m
Time: 0:20:45
```

## Edge cases

| Case | Call | Result |
|------|------|--------|
| GPX 1.0 | `summary('<?xml version="1.0"?>\n<gpx version="1.0" creator="Old watch" xmlns="http://www.topografix.com/GPX/1/0"><trk><name>Lunch loop</name><trkseg><trkpt lat="52.0" lon="4.0"><ele>1.5</ele><time>2026-12-05T12:00:00Z</time></trkpt><trkpt lat="52.002" lon="4.0"><ele>3.0</ele><time>2026-12-05T12:02:00Z</time></trkpt><trkpt lat="52.002" lon="4.003"><ele>0.5</ele><time>2026-12-05T12:05:30Z</time></trkpt></trkseg></trk></gpx>\n')` | `{'name': 'Lunch loop', 'points': 3, 'distance_km': 0.43, 'climb_m': 1.5, 'time': '0:05:30'}` |
| No namespace at all | `summary('<?xml version="1.0"?>\n<gpx version="1.0" creator="Old watch"><trk><name>Bare</name><trkseg><trkpt lat="52.0" lon="4.0"><ele>1.5</ele><time>2026-12-05T12:00:00Z</time></trkpt><trkpt lat="52.002" lon="4.0"><ele>3.0</ele><time>2026-12-05T12:02:00Z</time></trkpt><trkpt lat="52.002" lon="4.003"><ele>0.5</ele><time>2026-12-05T12:05:30Z</time></trkpt></trkseg></trk></gpx>\n')` | `{'name': 'Bare', 'points': 3, 'distance_km': 0.43, 'climb_m': 1.5, 'time': '0:05:30'}` |
| No heights, one time | `summary('<?xml version="1.0"?>\n<gpx version="1.0" creator="Old watch"><trk><name>Phone</name><trkseg><trkpt lat="52.0" lon="4.0"><time>2026-12-05T12:00:00Z</time></trkpt><trkpt lat="52.001" lon="4.0"></trkpt></trkseg></trk></gpx>\n')` | `{'name': 'Phone', 'points': 2, 'distance_km': 0.11, 'climb_m': None, 'time': None}` |
| A tag without a namespace | `local_name('trkpt')` | `'trkpt'` |

## Invalid input

| Case | Call | Result |
|------|------|--------|
| A track with no points | `summary('<?xml version="1.0"?>\n<gpx version="1.0" creator="Old watch" xmlns="http://www.topografix.com/GPX/1/1"><trk><name>Empty</name><trkseg></trkseg></trk></gpx>\n')` | raises `ValueError` |
| Not XML | `summary('Morning hike, 5 km, lovely')` | raises `ValueError` |
| Some other XML | `summary('<kml xmlns="http://www.opengis.net/kml/2.2"><Document/></kml>')` | raises `ValueError` |
