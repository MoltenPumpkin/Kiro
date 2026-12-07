# Examples: 060 Boss: Quick-Log Boxes

Each case starts `server.py` in an empty folder, sends the listed requests to the API first (to create metrics and entries), then opens the page in Chromium and follows the steps. One case uses a fake API instead, to make the server fail.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

### One box per metric

Sent to the server first: `POST /api/metrics {"name": "Water"}`

Sent to the server first: `POST /api/metrics {"name": "Stretch", "kind": "boolean"}`

Sent to the server first: `POST /api/metrics {"name": "Weight", "kind": "number", "aggregate": "last"}`

Steps, and what each check found:

```text
open index.html?today=2026-12-07
text #today   ->   "2026-12-07"
texts .box .name   ->   ["Stretch", "Water", "Weight"]
texts .box .icon   ->   ["S", "W", "W"]
texts .box .value   ->   ["No", "0", "–"]
errors   ->   []
```

### Today's values

Sent to the server first: `POST /api/metrics {"name": "Water"}`

Sent to the server first: `POST /api/metrics {"name": "Weight", "kind": "number", "aggregate": "last"}`

Sent to the server first: `POST /api/log {"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 2}`

Sent to the server first: `POST /api/log {"metric": "Water", "date": "2026-12-06", "mode": "add", "value": 5}`

Sent to the server first: `POST /api/log {"metric": "Weight", "date": "2026-12-07", "mode": "set", "value": 80.5}`

Steps, and what each check found:

```text
open index.html?today=2026-12-07
texts .box .value   ->   ["2", "80.5"]
```

### Click to add one

Sent to the server first: `POST /api/metrics {"name": "Water"}`

Sent to the server first: `POST /api/log {"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 2}`

Steps, and what each check found:

```text
open index.html?today=2026-12-07
requests   ->   ["GET /api/metrics", "GET /api/day?metric=Water&date=2026-12-07"]
click .box[data-metric='Water']
text .box .value   ->   "3"
requests   ->   ["POST /api/log {\"metric\":\"Water\",\"date\":\"2026-12-07\",\"mode\":\"add\",\"value\":1}"]
```

### Yes, then no

Sent to the server first: `POST /api/metrics {"name": "Stretch", "kind": "boolean"}`

Steps, and what each check found:

```text
open index.html?today=2026-12-07
click .box
text .box .value   ->   "Yes"
click .box
text .box .value   ->   "No"
```

### Colours

Sent to the server first: `POST /api/metrics {"name": "Apples"}`

Sent to the server first: `POST /api/metrics {"name": "Bananas"}`

Steps, and what each check found:

```text
open index.html?today=2026-12-07
style .box[data-metric='Apples'] --color   ->   "#338ced"
style .box[data-metric='Bananas'] .icon background-color   ->   "rgb(231, 102, 36)"
```

## Edge cases

### Remembered by the server

Sent to the server first: `POST /api/metrics {"name": "Water"}`

Steps, and what each check found:

```text
open index.html?today=2026-12-07
click .box
click .box
reload
text .box .value   ->   "2"
```

### Number boxes can't be clicked

Sent to the server first: `POST /api/metrics {"name": "Weight", "kind": "number"}`

Steps, and what each check found:

```text
open index.html?today=2026-12-07
attr .box disabled   ->   ""
text .box .value   ->   "–"
```

### A name that needs encoding

Sent to the server first: `POST /api/metrics {"name": "Tea & Coffee"}`

Sent to the server first: `POST /api/metrics {"name": "<b>Bold</b>"}`

Steps, and what each check found:

```text
open index.html?today=2026-12-07
texts .box .name   ->   ["<b>Bold</b>", "Tea & Coffee"]
texts .box .value   ->   ["0", "0"]
count .box b   ->   0
requests   ->   ["GET /api/metrics", "GET /api/day?metric=%3Cb%3EBold%3C%2Fb%3E&date=2026-12-07", "GET /api/day?metric=Tea%20%26%20Coffee&date=2026-12-07"]
```

## Invalid input

### No metrics, and a bad date

Steps, and what each check found:

```text
open index.html?today=2026-02-30
text #message   ->   "That's not a date: 2026-02-30"
count .box   ->   0
```

### When the server says no

The fake server answers (anything else gets a 404):

```text
GET /api/metrics -> 200 [{"name": "Water", "kind": "count", "aggregate": "sum"}]
GET /api/day?metric=Water&date=2026-12-07 -> 200 {"value": null, "entries": 0}
POST /api/log -> 500 {"error": "server error"}
```

Steps, and what each check found:

```text
open index.html?today=2026-12-07
text .box .value   ->   "0"
click .box
text #message   ->   "server error"
text .box .value   ->   "0"
```
