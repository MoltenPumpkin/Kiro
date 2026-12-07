# Examples: 100 Boss: mini-Kiro Launch Day

The API cases start `server.py` in an empty folder (changes carry `X-Kiro: 1`). The audit cases build your app and open it in Chromium (see `tests/probe.py` and `tests/audit.js`). The page cases mount `App.vue` at `/entries` on 7 December 2026 with a fake API: Water (count), Sleep (number) and Stretch (yes / no), and four entries.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

| Case | Call | Result |
|------|------|--------|
| Audit: Today | `audit('/')` | `{'heading': 'Monday 7 December 2026', 'issues': [], 'fits_a_phone': True}` |
| Audit: Metrics | `audit('/metrics')` | `{'heading': 'Metrics', 'issues': [], 'fits_a_phone': True}` |
| Audit: Insights | `audit('/insights')` | `{'heading': 'Insights', 'issues': [], 'fits_a_phone': True}` |
| Audit: Entries | `audit('/entries')` | `{'heading': 'Entries', 'issues': [], 'fits_a_phone': True}` |
| Your whole test suite (Your Python tests, `npm run test:mine`, `npm run lint`, and (after `npm run build`) `npm run e2e`.) | `suites()` | `{'python tests': True, 'vitest': True, 'lint': True, 'e2e': True}` |

### Entries, newest first

Request 1:

```http
POST /api/metrics
X-Kiro: 1

{"name": "Water", "kind": "count"}
```

Answer 1:

```text
201
```

Request 2:

```http
POST /api/metrics
X-Kiro: 1

{"name": "Sleep", "kind": "number"}
```

Answer 2:

```text
201
```

Request 3:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-05", "mode": "add", "value": 1}
```

Answer 3:

```text
200
```

Request 4:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 2}
```

Answer 4:

```text
200
```

Request 5:

```http
POST /api/log
X-Kiro: 1

{"metric": "Sleep", "date": "2026-12-06", "mode": "set", "value": 7.5}
```

Answer 5:

```text
200
```

Request 6:

```http
GET /api/entries
```

Answer 6:

```text
200

[{"id": 2, "metric": "Water", "date": "2026-12-07", "value": 2.0}, {"id": 3, "metric": "Sleep", "date": "2026-12-06", "value": 7.5}, {"id": 1, "metric": "Water", "date": "2026-12-05", "value": 1.0}]
```

### Filtering

Request 1:

```http
POST /api/metrics
X-Kiro: 1

{"name": "Water", "kind": "count"}
```

Answer 1:

```text
201
```

Request 2:

```http
POST /api/metrics
X-Kiro: 1

{"name": "Sleep", "kind": "number"}
```

Answer 2:

```text
201
```

Request 3:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-05", "mode": "add", "value": 1}
```

Answer 3:

```text
200
```

Request 4:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 2}
```

Answer 4:

```text
200
```

Request 5:

```http
POST /api/log
X-Kiro: 1

{"metric": "Sleep", "date": "2026-12-06", "mode": "set", "value": 7.5}
```

Answer 5:

```text
200
```

Request 6:

```http
GET /api/entries?metric=Water
```

Answer 6:

```text
200

[{"id": 2, "metric": "Water", "date": "2026-12-07", "value": 2.0}, {"id": 1, "metric": "Water", "date": "2026-12-05", "value": 1.0}]
```

Request 7:

```http
GET /api/entries?from=2026-12-06&to=2026-12-07
```

Answer 7:

```text
200

[{"id": 2, "metric": "Water", "date": "2026-12-07", "value": 2.0}, {"id": 3, "metric": "Sleep", "date": "2026-12-06", "value": 7.5}]
```

Request 8:

```http
GET /api/entries?metric=Water&from=2026-12-06
```

Answer 8:

```text
200

[{"id": 2, "metric": "Water", "date": "2026-12-07", "value": 2.0}]
```

### The CSV export

Request 1:

```http
POST /api/metrics
X-Kiro: 1

{"name": "Water", "kind": "count"}
```

Answer 1:

```text
201
```

Request 2:

```http
POST /api/metrics
X-Kiro: 1

{"name": "Sleep", "kind": "number"}
```

Answer 2:

```text
201
```

Request 3:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-05", "mode": "add", "value": 1}
```

Answer 3:

```text
200
```

Request 4:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 2}
```

Answer 4:

```text
200
```

Request 5:

```http
POST /api/log
X-Kiro: 1

{"metric": "Sleep", "date": "2026-12-06", "mode": "set", "value": 7.5}
```

Answer 5:

```text
200
```

Request 6:

```http
POST /api/metrics
X-Kiro: 1

{"name": "Stretch", "kind": "boolean"}
```

Answer 6:

```text
201
```

Request 7:

```http
POST /api/log
X-Kiro: 1

{"metric": "Stretch", "date": "2026-12-07", "mode": "set", "value": 1}
```

Answer 7:

```text
200
```

Request 8:

```http
GET /api/export.csv
```

Answer 8:

```text
200 text/csv
Content-Disposition: attachment; filename="minikiro.csv"

metric,kind,date,value
Water,count,2026-12-05,1
Water,count,2026-12-07,2
Sleep,number,2026-12-06,7.5
Stretch,boolean,2026-12-07,1
```

### Deleting an entry

Request 1:

```http
POST /api/metrics
X-Kiro: 1

{"name": "Water", "kind": "count"}
```

Answer 1:

```text
201
```

Request 2:

```http
POST /api/metrics
X-Kiro: 1

{"name": "Sleep", "kind": "number"}
```

Answer 2:

```text
201
```

Request 3:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-05", "mode": "add", "value": 1}
```

Answer 3:

```text
200
```

Request 4:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 2}
```

Answer 4:

```text
200
```

Request 5:

```http
POST /api/log
X-Kiro: 1

{"metric": "Sleep", "date": "2026-12-06", "mode": "set", "value": 7.5}
```

Answer 5:

```text
200
```

Request 6:

```http
DELETE /api/entries/2
X-Kiro: 1
```

Answer 6:

```text
200

{"deleted": 2}
```

Request 7:

```http
GET /api/entries
```

Answer 7:

```text
200

[{"id": 3, "metric": "Sleep", "date": "2026-12-06", "value": 7.5}, {"id": 1, "metric": "Water", "date": "2026-12-05", "value": 1.0}]
```

Request 8:

```http
GET /api/day?date=2026-12-06
```

Answer 8:

```text
200

[{"name": "Water", "kind": "count", "color": "#338ced", "position": 0, "value": null}, {"name": "Sleep", "kind": "number", "color": "#338ced", "position": 1, "value": 7.5}]
```

### The Entries page

Mounted with the router from `src/router.js`, starting at `/entries`; with a fresh Pinia; with the clock at 2026-12-07T09:00:00.

The fake server answers (anything else gets a 404):

```text
GET /api/metrics -> 200 [{"name": "Water", "kind": "count", "color": "#338ced", "position": 0}, {"name": "Sleep", "kind": "number", "color": "#9b6dff", "position": 1}, {"name": "Stretch", "kind": "boolean", "color": "#3fbf7f", "position": 2}]
GET /api/entries -> 200 [{"id": 4, "metric": "Stretch", "date": "2026-12-07", "value": 1}, {"id": 3, "metric": "Water", "date": "2026-12-07", "value": 2}, {"id": 2, "metric": "Sleep", "date": "2026-12-06", "value": 7.5}, {"id": 1, "metric": "Water", "date": "2026-12-05", "value": 1}]
```

Steps, and what each check found:

```text
mount src/App.vue
texts nav a   ->   ["Today", "Insights", "Entries", "Metrics"]
text main h2   ->   "Entries"
text table.entries caption   ->   "Entries, newest first"
texts tr.entry .entry-date   ->   ["Monday 7 December 2026", "Monday 7 December 2026", "Sunday 6 December 2026", "Saturday 5 December 2026"]
texts tr.entry .entry-metric   ->   ["Stretch", "Water", "Sleep", "Water"]
texts tr.entry .entry-value   ->   ["Yes", "2", "7.5", "1"]
attr tr.entry:nth-child(2) .delete-entry aria-label   ->   "Delete Water on Monday 7 December 2026"
```

### Filtering by metric

Mounted with the router from `src/router.js`, starting at `/entries`; with a fresh Pinia; with the clock at 2026-12-07T09:00:00.

The fake server answers (anything else gets a 404):

```text
GET /api/metrics -> 200 [{"name": "Water", "kind": "count", "color": "#338ced", "position": 0}, {"name": "Sleep", "kind": "number", "color": "#9b6dff", "position": 1}, {"name": "Stretch", "kind": "boolean", "color": "#3fbf7f", "position": 2}]
GET /api/entries -> 200 [{"id": 4, "metric": "Stretch", "date": "2026-12-07", "value": 1}, {"id": 3, "metric": "Water", "date": "2026-12-07", "value": 2}, {"id": 2, "metric": "Sleep", "date": "2026-12-06", "value": 7.5}, {"id": 1, "metric": "Water", "date": "2026-12-05", "value": 1}]
GET /api/entries?metric=Water -> 200 [{"id": 3, "metric": "Water", "date": "2026-12-07", "value": 2}, {"id": 1, "metric": "Water", "date": "2026-12-05", "value": 1}]
```

Steps, and what each check found:

```text
mount src/App.vue
select #entry-metric Water
requests   ->   ["GET /api/metrics", "GET /api/entries", "GET /api/entries?metric=Water"]
texts tr.entry .entry-date   ->   ["Monday 7 December 2026", "Saturday 5 December 2026"]
```

### The export link

Mounted with the router from `src/router.js`, starting at `/entries`; with a fresh Pinia; with the clock at 2026-12-07T09:00:00.

The fake server answers (anything else gets a 404):

```text
GET /api/metrics -> 200 [{"name": "Water", "kind": "count", "color": "#338ced", "position": 0}, {"name": "Sleep", "kind": "number", "color": "#9b6dff", "position": 1}, {"name": "Stretch", "kind": "boolean", "color": "#3fbf7f", "position": 2}]
GET /api/entries -> 200 [{"id": 4, "metric": "Stretch", "date": "2026-12-07", "value": 1}, {"id": 3, "metric": "Water", "date": "2026-12-07", "value": 2}, {"id": 2, "metric": "Sleep", "date": "2026-12-06", "value": 7.5}, {"id": 1, "metric": "Water", "date": "2026-12-05", "value": 1}]
```

Steps, and what each check found:

```text
mount src/App.vue
attr a.export href   ->   "/api/export.csv"
attr a.export download   ->   ""
```

## Edge cases

### An empty export

Request 1:

```http
GET /api/export.csv
```

Answer 1:

```text
200 text/csv
Content-Disposition: attachment; filename="minikiro.csv"

metric,kind,date,value
```

### One day, and a metric with nothing

Request 1:

```http
POST /api/metrics
X-Kiro: 1

{"name": "Water", "kind": "count"}
```

Answer 1:

```text
201
```

Request 2:

```http
POST /api/metrics
X-Kiro: 1

{"name": "Sleep", "kind": "number"}
```

Answer 2:

```text
201
```

Request 3:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-05", "mode": "add", "value": 1}
```

Answer 3:

```text
200
```

Request 4:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 2}
```

Answer 4:

```text
200
```

Request 5:

```http
POST /api/log
X-Kiro: 1

{"metric": "Sleep", "date": "2026-12-06", "mode": "set", "value": 7.5}
```

Answer 5:

```text
200
```

Request 6:

```http
POST /api/metrics
X-Kiro: 1

{"name": "Mood", "kind": "number"}
```

Answer 6:

```text
201
```

Request 7:

```http
GET /api/entries?from=2026-12-07&to=2026-12-07
```

Answer 7:

```text
200

[{"id": 2, "metric": "Water", "date": "2026-12-07", "value": 2.0}]
```

Request 8:

```http
GET /api/entries?metric=Mood
```

Answer 8:

```text
200

[]
```

### Deleting after asking

Mounted with the router from `src/router.js`, starting at `/entries`; with a fresh Pinia; with the clock at 2026-12-07T09:00:00.

The fake server answers (anything else gets a 404):

```text
GET /api/metrics -> 200 [{"name": "Water", "kind": "count", "color": "#338ced", "position": 0}, {"name": "Sleep", "kind": "number", "color": "#9b6dff", "position": 1}, {"name": "Stretch", "kind": "boolean", "color": "#3fbf7f", "position": 2}]
GET /api/entries -> 200 [{"id": 4, "metric": "Stretch", "date": "2026-12-07", "value": 1}, {"id": 3, "metric": "Water", "date": "2026-12-07", "value": 2}, {"id": 2, "metric": "Sleep", "date": "2026-12-06", "value": 7.5}, {"id": 1, "metric": "Water", "date": "2026-12-05", "value": 1}]
DELETE /api/entries/2 -> 200 {"deleted": 2}
```

Steps, and what each check found:

```text
mount src/App.vue
click tr.entry:nth-child(3) .delete-entry
text .modal h2   ->   "Delete this entry?"
click .confirm-delete
requests   ->   ["GET /api/metrics", "GET /api/entries", "DELETE /api/entries/2"]
texts tr.entry .entry-metric   ->   ["Stretch", "Water", "Water"]
count .modal   ->   0
```

### From and to

Mounted with the router from `src/router.js`, starting at `/entries`; with a fresh Pinia; with the clock at 2026-12-07T09:00:00.

The fake server answers (anything else gets a 404):

```text
GET /api/metrics -> 200 [{"name": "Water", "kind": "count", "color": "#338ced", "position": 0}, {"name": "Sleep", "kind": "number", "color": "#9b6dff", "position": 1}, {"name": "Stretch", "kind": "boolean", "color": "#3fbf7f", "position": 2}]
GET /api/entries -> 200 [{"id": 4, "metric": "Stretch", "date": "2026-12-07", "value": 1}, {"id": 3, "metric": "Water", "date": "2026-12-07", "value": 2}, {"id": 2, "metric": "Sleep", "date": "2026-12-06", "value": 7.5}, {"id": 1, "metric": "Water", "date": "2026-12-05", "value": 1}]
GET /api/entries?from=2026-12-06 -> 200 [{"id": 4, "metric": "Stretch", "date": "2026-12-07", "value": 1}, {"id": 3, "metric": "Water", "date": "2026-12-07", "value": 2}, {"id": 2, "metric": "Sleep", "date": "2026-12-06", "value": 7.5}]
GET /api/entries?from=2026-12-06&to=2026-12-07 -> 200 [{"id": 4, "metric": "Stretch", "date": "2026-12-07", "value": 1}, {"id": 3, "metric": "Water", "date": "2026-12-07", "value": 2}, {"id": 2, "metric": "Sleep", "date": "2026-12-06", "value": 7.5}]
```

Steps, and what each check found:

```text
mount src/App.vue
fill #entry-from 2026-12-06
fill #entry-to 2026-12-07
requests   ->   ["GET /api/metrics", "GET /api/entries", "GET /api/entries?from=2026-12-06", "GET /api/entries?from=2026-12-06&to=2026-12-07"]
```

### Nothing logged yet

Mounted with the router from `src/router.js`, starting at `/entries`; with a fresh Pinia; with the clock at 2026-12-07T09:00:00.

The fake server answers (anything else gets a 404):

```text
GET /api/metrics -> 200 [{"name": "Water", "kind": "count", "color": "#338ced", "position": 0}, {"name": "Sleep", "kind": "number", "color": "#9b6dff", "position": 1}, {"name": "Stretch", "kind": "boolean", "color": "#3fbf7f", "position": 2}]
GET /api/entries -> 200 []
```

Steps, and what each check found:

```text
mount src/App.vue
text .message   ->   "Nothing logged here yet."
count table.entries   ->   0
```

## Invalid input

### Bad filters

Request 1:

```http
POST /api/metrics
X-Kiro: 1

{"name": "Water", "kind": "count"}
```

Answer 1:

```text
201
```

Request 2:

```http
POST /api/metrics
X-Kiro: 1

{"name": "Sleep", "kind": "number"}
```

Answer 2:

```text
201
```

Request 3:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-05", "mode": "add", "value": 1}
```

Answer 3:

```text
200
```

Request 4:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 2}
```

Answer 4:

```text
200
```

Request 5:

```http
POST /api/log
X-Kiro: 1

{"metric": "Sleep", "date": "2026-12-06", "mode": "set", "value": 7.5}
```

Answer 5:

```text
200
```

Request 6:

```http
GET /api/entries?from=2026-12-08&to=2026-12-01
```

Answer 6:

```text
400

{"error": "from must not be after to"}
```

Request 7:

```http
GET /api/entries?from=last%20week
```

Answer 7:

```text
400

{"error": "date must be a real date like 2026-12-07"}
```

Request 8:

```http
GET /api/entries?metric=Nope
```

Answer 8:

```text
404

{"error": "no metric called 'Nope'"}
```

### Deleting what isn't there

Request 1:

```http
DELETE /api/entries/999
X-Kiro: 1
```

Answer 1:

```text
404

{"error": "no entry 999"}
```

Request 2:

```http
DELETE /api/entries/abc
X-Kiro: 1
```

Answer 2:

```text
404

{"error": "nothing at /api/entries/abc"}
```

Request 3:

```http
DELETE /api/entries/1
```

Answer 3:

```text
403

{"error": "missing X-Kiro header"}
```

### The server says no

Mounted with the router from `src/router.js`, starting at `/entries`; with a fresh Pinia; with the clock at 2026-12-07T09:00:00.

The fake server answers (anything else gets a 404):

```text
GET /api/metrics -> 200 [{"name": "Water", "kind": "count", "color": "#338ced", "position": 0}, {"name": "Sleep", "kind": "number", "color": "#9b6dff", "position": 1}, {"name": "Stretch", "kind": "boolean", "color": "#3fbf7f", "position": 2}]
GET /api/entries -> 500 {"error": "server error"}
```

Steps, and what each check found:

```text
mount src/App.vue
text .error   ->   "server error"
count tr.entry   ->   0
```
