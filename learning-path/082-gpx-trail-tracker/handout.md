# 082 · GPX Trail Tracker

**Unit 9: Imports, integrations and running for real** · Assignment 82 of 100 · Type: **Extend** · Time: about 75 minutes

## Mission

Your watch saved last weekend's hike as a **GPX** file: an XML file full
of GPS points, each with a latitude, a longitude, a height and a time. The
trail tracker can already read the points, but only from files written by
one version of the format, and all it reports is how many points there
were. Teach it to read any GPX file, and work out how far you walked, how
much you climbed and how long it took.

## What you'll learn

- Reading **XML** with `xml.etree.ElementTree`: elements, attributes,
  text, and `iter()`.
- **Namespaces**: why tags look like `{http://...}trkpt`, and how to
  ignore them.
- Adding up a track: distance between GPS points (the formula is given),
  climb, and duration from timestamps.

## Why it matters

Kiro imports workouts from GPX and TCX files. `parse_gpx()` in
`backend/importers.py` collects every `trkpt`, adds up
`distance_between()` for each pair of points (the haversine formula, the
same one you're given) and the rises in elevation, and takes the time
between the first and last timestamps. Its `local_name()` and
`children()` helpers ignore namespaces, so files from Garmin, Strava and
other apps all work.

## The concept

**XML** is nested elements with attributes and text:

```xml
<gpx xmlns="http://www.topografix.com/GPX/1/1" creator="Watch">
  <trk><name>Morning hike</name>
    <trkseg>
      <trkpt lat="51.5000" lon="-0.1200"><ele>35.0</ele><time>2026-12-06T09:00:00Z</time></trkpt>
    </trkseg>
  </trk>
</gpx>
```

```python
from xml.etree import ElementTree
root = ElementTree.fromstring(text)
root.tag                    # '{http://www.topografix.com/GPX/1/1}gpx'
for point in root.iter():   # every element, at any depth
    ...
point.get("lat")            # an attribute, as text: '51.5000'
element.text                # the text inside: 'Morning hike'
```

The `xmlns="..."` on the root is a **namespace**. Every tag inside gets it
glued to the front, in braces. GPX 1.0 files use `.../GPX/1/0`, some
files have none at all. Code that only looks for
`{http://www.topografix.com/GPX/1/1}trkpt` misses the others. The robust
trick: compare only the **local name**, the part after `}`:

```python
def local_name(tag):
    return tag.rsplit("}", 1)[-1]       # '{http://...}trkpt' -> 'trkpt', 'trkpt' -> 'trkpt'
```

**Timestamps** like `2026-12-06T09:00:00Z` end in `Z` (UTC).
`datetime.fromisoformat("2026-12-06T09:00:00+00:00")` reads them once the
`Z` is replaced, and subtracting two gives a `timedelta`.

## Your tasks

`starter/trail.py` reads GPX 1.1 points and gives you `distance_between()`.
Extend it:

1. Add `local_name(tag)` and use it so `read_points()` and `track_name()`
   work with any namespace, or none. Text that isn't XML, or XML whose
   root isn't `gpx`: `ValueError("not a GPX file")`.
2. `total_distance(points)`: the sum of `distance_between()` for each
   pair of neighbouring points, in metres, rounded to 1 decimal.
3. `total_climb(points)`: the sum of every rise in elevation (drops don't
   count), skipping points with no elevation; rounded to 1 decimal; `None`
   if no point has one.
4. `duration(points)`: whole seconds from the first to the last point
   that has a time; `None` with fewer than 2 timed points.
5. Make `summary(text)` return `name`, `points`, `distance_km` (rounded to
   2 decimals), `climb_m` and `time` (`H:MM:SS`, or `None`). No points:
   `ValueError("no track points")`. The program prints it all.

## Done when

All 13 cases in `examples/EXAMPLES.md` pass. Three of them:

| Call | Result |
|------|--------|
| `local_name("{http://www.topografix.com/GPX/1/0}ele")` | `"ele"` |
| `total_climb(...)` with heights 10, 30, 20, 25 | `25` |
| `summary(...)` of a file with no points | `ValueError` |

```bash
python3 -m unittest discover -s tests -v
```

## Stretch goal

Add the average pace (minutes per km) and the highest point, and print
them too.

## Reflect

- Why is comparing local names safer than writing out each namespace?
- A real GPS track jitters up and down by a metre or two at every point.
  What does that do to "total climb", and how could you smooth it?

## Hints

<details><summary>Hint 1</summary>

```python
try:
    root = ElementTree.fromstring(text)
except ElementTree.ParseError:
    raise ValueError("not a GPX file") from None
```

</details>

<details><summary>Hint 2</summary>

Pairs of neighbours: `zip(points, points[1:])`.

</details>

<details><summary>Hint 3</summary>

`H:MM:SS` from seconds: `f"{s // 3600}:{s % 3600 // 60:02d}:{s % 60:02d}"`.

</details>
