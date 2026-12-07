# Examples: 094 mini-Kiro Insights Bug Hunt

The API cases start `server.py` in an empty folder (changes carry `X-Kiro: 1`). The page cases mount `App.vue` at `/insights` on 7 December 2026 with a fake API: `GET /api/metrics` answers Water (count) and Sleep (number).

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

### A count's year

Request 1:

```http
POST /api/metrics
X-Kiro: 1

{"name": "Water", "kind": "count"}
```

Answer 1:

```text
201

{"name": "Water", "kind": "count", "color": "#338ced", "position": 0}
```

Request 2:

```http
POST /api/metrics
X-Kiro: 1

{"name": "Steps", "kind": "count"}
```

Answer 2:

```text
201

{"name": "Steps", "kind": "count", "color": "#338ced", "position": 1}
```

Request 3:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-03-01", "mode": "add", "value": 2}
```

Answer 3:

```text
200

{"metric": "Water", "date": "2026-03-01", "value": 2.0, "before": null}
```

Request 4:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-03-01", "mode": "add", "value": 3}
```

Answer 4:

```text
200

{"metric": "Water", "date": "2026-03-01", "value": 5.0, "before": 2.0}
```

Request 5:

```http
POST /api/log
X-Kiro: 1

{"metric": "Steps", "date": "2026-03-01", "mode": "add", "value": 4000}
```

Answer 5:

```text
200

{"metric": "Steps", "date": "2026-03-01", "value": 4000.0, "before": null}
```

Request 6:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-07-14", "mode": "add", "value": 1}
```

Answer 6:

```text
200

{"metric": "Water", "date": "2026-07-14", "value": 1.0, "before": null}
```

Request 7:

```http
GET /api/year?metric=Water&year=2026
```

Answer 7:

```text
200

{"metric": "Water", "year": 2026, "days": {"2026-03-01": 5.0, "2026-07-14": 1.0}}
```

### A number's year

Request 1:

```http
POST /api/metrics
X-Kiro: 1

{"name": "Sleep", "kind": "number"}
```

Answer 1:

```text
201

{"name": "Sleep", "kind": "number", "color": "#338ced", "position": 0}
```

Request 2:

```http
POST /api/log
X-Kiro: 1

{"metric": "Sleep", "date": "2026-02-02", "mode": "set", "value": 7}
```

Answer 2:

```text
200

{"metric": "Sleep", "date": "2026-02-02", "value": 7.0, "before": null}
```

Request 3:

```http
POST /api/log
X-Kiro: 1

{"metric": "Sleep", "date": "2026-02-02", "mode": "set", "value": 8.5}
```

Answer 3:

```text
200

{"metric": "Sleep", "date": "2026-02-02", "value": 8.5, "before": 7.0}
```

Request 4:

```http
POST /api/log
X-Kiro: 1

{"metric": "Sleep", "date": "2026-02-03", "mode": "set", "value": 6}
```

Answer 4:

```text
200

{"metric": "Sleep", "date": "2026-02-03", "value": 6.0, "before": null}
```

Request 5:

```http
GET /api/year?metric=Sleep&year=2026
```

Answer 5:

```text
200

{"metric": "Sleep", "year": 2026, "days": {"2026-02-02": 8.5, "2026-02-03": 6.0}}
```

### The Insights page

Mounted with the router from `src/router.js`, starting at `/insights`; with a fresh Pinia; with the clock at 2026-12-07T09:00:00.

The fake server answers (anything else gets a 404):

```text
GET /api/metrics -> 200 [{"name": "Water", "kind": "count", "color": "#338ced", "position": 0}, {"name": "Sleep", "kind": "number", "color": "#9b6dff", "position": 1}]
GET /api/year?metric=Water&year=2026 -> 200 {"metric": "Water", "year": 2026, "days": {"2026-01-01": 1, "2026-01-02": 2, "2026-01-03": 3, "2026-01-04": 4, "2026-01-05": 5, "2026-01-06": 6, "2026-01-07": 7, "2026-01-08": 8, "2026-01-09": 9, "2026-01-10": 10, "2026-03-01": 5, "2026-12-31": 4}}
```

Steps, and what each check found:

```text
mount src/App.vue
texts nav a   ->   ["Today", "Insights", "Metrics"]
texts .tile-value   ->   ["64", "12", "10 days", "5.3"]
count .day:not(.blank)   ->   365
attr .day:not(.blank) data-date   ->   "2026-01-01"
requests   ->   ["GET /api/metrics", "GET /api/year?metric=Water&year=2026"]
```

### Heat levels

Mounted with the router from `src/router.js`, starting at `/insights`; with a fresh Pinia; with the clock at 2026-12-07T09:00:00.

The fake server answers (anything else gets a 404):

```text
GET /api/metrics -> 200 [{"name": "Water", "kind": "count", "color": "#338ced", "position": 0}, {"name": "Sleep", "kind": "number", "color": "#9b6dff", "position": 1}]
GET /api/year?metric=Water&year=2026 -> 200 {"metric": "Water", "year": 2026, "days": {"2026-01-01": 1, "2026-01-02": 2, "2026-01-03": 3, "2026-01-04": 4, "2026-01-05": 5, "2026-01-06": 6, "2026-01-07": 7, "2026-01-08": 8, "2026-01-09": 9, "2026-01-10": 10}}
```

Steps, and what each check found:

```text
mount src/App.vue
classes .day[data-date="2026-01-01"]   ->   ["day", "l1"]
classes .day[data-date="2026-01-02"]   ->   ["day", "l1"]
classes .day[data-date="2026-01-03"]   ->   ["day", "l2"]
classes .day[data-date="2026-01-05"]   ->   ["day", "l3"]
classes .day[data-date="2026-01-09"]   ->   ["day", "l4"]
classes .day[data-date="2026-01-10"]   ->   ["day", "l4"]
classes .day[data-date="2026-01-11"]   ->   ["day", "l0"]
```

### Picking a day

Mounted with the router from `src/router.js`, starting at `/insights`; with a fresh Pinia; with the clock at 2026-12-07T09:00:00.

The fake server answers (anything else gets a 404):

```text
GET /api/metrics -> 200 [{"name": "Water", "kind": "count", "color": "#338ced", "position": 0}, {"name": "Sleep", "kind": "number", "color": "#9b6dff", "position": 1}]
GET /api/year?metric=Water&year=2026 -> 200 {"metric": "Water", "year": 2026, "days": {"2026-01-01": 1, "2026-01-02": 2, "2026-01-03": 3, "2026-01-04": 4, "2026-01-05": 5, "2026-01-06": 6, "2026-01-07": 7, "2026-01-08": 8, "2026-01-09": 9, "2026-01-10": 10, "2026-03-01": 5, "2026-12-31": 4}}
```

Steps, and what each check found:

```text
mount src/App.vue
click .day[data-date="2026-03-01"]
text .modal h2   ->   "Sunday 1 March 2026"
text .picked-value   ->   "Water: 5"
```

### The year before

Mounted with the router from `src/router.js`, starting at `/insights`; with a fresh Pinia; with the clock at 2026-12-07T09:00:00.

The fake server answers (anything else gets a 404):

```text
GET /api/metrics -> 200 [{"name": "Water", "kind": "count", "color": "#338ced", "position": 0}, {"name": "Sleep", "kind": "number", "color": "#9b6dff", "position": 1}]
GET /api/year?metric=Water&year=2026 -> 200 {"metric": "Water", "year": 2026, "days": {"2026-01-01": 1, "2026-01-02": 2, "2026-01-03": 3, "2026-01-04": 4, "2026-01-05": 5, "2026-01-06": 6, "2026-01-07": 7, "2026-01-08": 8, "2026-01-09": 9, "2026-01-10": 10, "2026-03-01": 5, "2026-12-31": 4}}
GET /api/year?metric=Water&year=2025 -> 200 {"metric": "Water", "year": 2025, "days": {}}
```

Steps, and what each check found:

```text
mount src/App.vue
click .prev-year
text .year   ->   "2025"
requests   ->   ["GET /api/metrics", "GET /api/year?metric=Water&year=2026", "GET /api/year?metric=Water&year=2025"]
texts .tile-value   ->   ["0", "0", "0 days", "0"]
```

## Edge cases

### The edges of the year

Request 1:

```http
POST /api/metrics
X-Kiro: 1

{"name": "Water", "kind": "count"}
```

Answer 1:

```text
201

{"name": "Water", "kind": "count", "color": "#338ced", "position": 0}
```

Request 2:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2025-12-31", "mode": "add", "value": 9}
```

Answer 2:

```text
200

{"metric": "Water", "date": "2025-12-31", "value": 9.0, "before": null}
```

Request 3:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-01-01", "mode": "add", "value": 1}
```

Answer 3:

```text
200

{"metric": "Water", "date": "2026-01-01", "value": 1.0, "before": null}
```

Request 4:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-31", "mode": "add", "value": 2}
```

Answer 4:

```text
200

{"metric": "Water", "date": "2026-12-31", "value": 2.0, "before": null}
```

Request 5:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2027-01-01", "mode": "add", "value": 9}
```

Answer 5:

```text
200

{"metric": "Water", "date": "2027-01-01", "value": 9.0, "before": null}
```

Request 6:

```http
GET /api/year?metric=Water&year=2026
```

Answer 6:

```text
200

{"metric": "Water", "year": 2026, "days": {"2026-01-01": 1.0, "2026-12-31": 2.0}}
```

### A year with nothing

Request 1:

```http
POST /api/metrics
X-Kiro: 1

{"name": "Water", "kind": "count"}
```

Answer 1:

```text
201

{"name": "Water", "kind": "count", "color": "#338ced", "position": 0}
```

Request 2:

```http
GET /api/year?metric=Water&year=1999
```

Answer 2:

```text
200

{"metric": "Water", "year": 1999, "days": {}}
```

### New Year's Eve

Mounted with the router from `src/router.js`, starting at `/insights`; with a fresh Pinia; with the clock at 2026-12-07T09:00:00.

The fake server answers (anything else gets a 404):

```text
GET /api/metrics -> 200 [{"name": "Water", "kind": "count", "color": "#338ced", "position": 0}, {"name": "Sleep", "kind": "number", "color": "#9b6dff", "position": 1}]
GET /api/year?metric=Water&year=2026 -> 200 {"metric": "Water", "year": 2026, "days": {"2026-01-01": 1, "2026-01-02": 2, "2026-01-03": 3, "2026-01-04": 4, "2026-01-05": 5, "2026-01-06": 6, "2026-01-07": 7, "2026-01-08": 8, "2026-01-09": 9, "2026-01-10": 10, "2026-03-01": 5, "2026-12-31": 4}}
```

Steps, and what each check found:

```text
mount src/App.vue
classes .day[data-date="2026-12-31"]   ->   ["day", "l2"]
attr .day:not(.blank) data-date   ->   "2026-01-01"
```

### Seen from New Zealand

Mounted with the router from `src/router.js`, starting at `/insights`; with a fresh Pinia; in the time zone `Pacific/Auckland`; with the clock at 2026-12-07T09:00:00.

The fake server answers (anything else gets a 404):

```text
GET /api/metrics -> 200 [{"name": "Water", "kind": "count", "color": "#338ced", "position": 0}, {"name": "Sleep", "kind": "number", "color": "#9b6dff", "position": 1}]
GET /api/year?metric=Water&year=2026 -> 200 {"metric": "Water", "year": 2026, "days": {"2026-01-01": 1, "2026-01-02": 2, "2026-01-03": 3, "2026-01-04": 4, "2026-01-05": 5, "2026-01-06": 6, "2026-01-07": 7, "2026-01-08": 8, "2026-01-09": 9, "2026-01-10": 10, "2026-03-01": 5, "2026-12-31": 4}}
```

Steps, and what each check found:

```text
mount src/App.vue
attr .day:not(.blank) data-date   ->   "2026-01-01"
count .day[data-date="2026-12-31"]   ->   1
classes .day[data-date="2026-03-01"]   ->   ["day", "l3"]
click .day[data-date="2026-03-01"]
text .modal h2   ->   "Sunday 1 March 2026"
```

### Another metric

Mounted with the router from `src/router.js`, starting at `/insights`; with a fresh Pinia; with the clock at 2026-12-07T09:00:00.

The fake server answers (anything else gets a 404):

```text
GET /api/metrics -> 200 [{"name": "Water", "kind": "count", "color": "#338ced", "position": 0}, {"name": "Sleep", "kind": "number", "color": "#9b6dff", "position": 1}]
GET /api/year?metric=Water&year=2026 -> 200 {"metric": "Water", "year": 2026, "days": {"2026-01-01": 1, "2026-01-02": 2, "2026-01-03": 3, "2026-01-04": 4, "2026-01-05": 5, "2026-01-06": 6, "2026-01-07": 7, "2026-01-08": 8, "2026-01-09": 9, "2026-01-10": 10, "2026-03-01": 5, "2026-12-31": 4}}
GET /api/year?metric=Sleep&year=2026 -> 200 {"metric": "Sleep", "year": 2026, "days": {"2026-02-02": 8.5, "2026-02-03": 6}}
```

Steps, and what each check found:

```text
mount src/App.vue
select #metric Sleep
requests   ->   ["GET /api/metrics", "GET /api/year?metric=Water&year=2026", "GET /api/year?metric=Sleep&year=2026"]
texts .tile-value   ->   ["14.5", "2", "2 days", "7.3"]
```

## Invalid input

### Bad questions

Request 1:

```http
POST /api/metrics
X-Kiro: 1

{"name": "Water", "kind": "count"}
```

Answer 1:

```text
201

{"name": "Water", "kind": "count", "color": "#338ced", "position": 0}
```

Request 2:

```http
GET /api/year?metric=Water&year=twenty
```

Answer 2:

```text
400

{"error": "year must be a whole number"}
```

Request 3:

```http
GET /api/year?metric=Water&year=99999
```

Answer 3:

```text
400

{"error": "year must be from 1000 to 9999"}
```

Request 4:

```http
GET /api/year?metric=Nope&year=2026
```

Answer 4:

```text
404

{"error": "no metric called 'Nope'"}
```

### No such metric any more

Mounted with the router from `src/router.js`, starting at `/insights`; with a fresh Pinia; with the clock at 2026-12-07T09:00:00.

The fake server answers (anything else gets a 404):

```text
GET /api/metrics -> 200 [{"name": "Water", "kind": "count", "color": "#338ced", "position": 0}, {"name": "Sleep", "kind": "number", "color": "#9b6dff", "position": 1}]
GET /api/year?metric=Water&year=2026 -> 404 {"error": "no metric called 'Water'"}
```

Steps, and what each check found:

```text
mount src/App.vue
text .error   ->   "no metric called 'Water'"
texts .tile-value   ->   ["0", "0", "0 days", "0"]
```

### No metrics yet

Mounted with the router from `src/router.js`, starting at `/insights`; with a fresh Pinia; with the clock at 2026-12-07T09:00:00.

The fake server answers (anything else gets a 404):

```text
GET /api/metrics -> 200 []
```

Steps, and what each check found:

```text
mount src/App.vue
text .message   ->   "No metrics yet."
count .day   ->   0
```
