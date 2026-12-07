# Examples: 098 mini-Kiro Speed Run

This is a refactor: these cases pass before you start, and must still pass when you finish. The API cases start `server.py` in an empty folder (changes carry `X-Kiro: 1`). The page cases mount `App.vue` on 7 December 2026 with a fake API: Water (count, 3), Sleep (number, 7.5) and Stretch (yes / no, 1).

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

### Every kind on one day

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

{"name": "Sleep", "kind": "number"}
```

Answer 2:

```text
201

{"name": "Sleep", "kind": "number", "color": "#338ced", "position": 1}
```

Request 3:

```http
POST /api/metrics
X-Kiro: 1

{"name": "Stretch", "kind": "boolean"}
```

Answer 3:

```text
201

{"name": "Stretch", "kind": "boolean", "color": "#338ced", "position": 2}
```

Request 4:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 1}
```

Answer 4:

```text
200

{"metric": "Water", "date": "2026-12-07", "value": 1.0, "before": null}
```

Request 5:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 2}
```

Answer 5:

```text
200

{"metric": "Water", "date": "2026-12-07", "value": 3.0, "before": 1.0}
```

Request 6:

```http
POST /api/log
X-Kiro: 1

{"metric": "Sleep", "date": "2026-12-07", "mode": "set", "value": 7}
```

Answer 6:

```text
200

{"metric": "Sleep", "date": "2026-12-07", "value": 7.0, "before": null}
```

Request 7:

```http
POST /api/log
X-Kiro: 1

{"metric": "Sleep", "date": "2026-12-07", "mode": "set", "value": 7.5}
```

Answer 7:

```text
200

{"metric": "Sleep", "date": "2026-12-07", "value": 7.5, "before": 7.0}
```

Request 8:

```http
POST /api/log
X-Kiro: 1

{"metric": "Stretch", "date": "2026-12-07", "mode": "set", "value": 1}
```

Answer 8:

```text
200

{"metric": "Stretch", "date": "2026-12-07", "value": 1.0, "before": null}
```

Request 9:

```http
GET /api/day?date=2026-12-07
```

Answer 9:

```text
200

[{"name": "Water", "kind": "count", "color": "#338ced", "position": 0, "value": 3.0}, {"name": "Sleep", "kind": "number", "color": "#338ced", "position": 1, "value": 7.5}, {"name": "Stretch", "kind": "boolean", "color": "#338ced", "position": 2, "value": 1.0}]
```

### A day with nothing logged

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

{"name": "Sleep", "kind": "number"}
```

Answer 2:

```text
201

{"name": "Sleep", "kind": "number", "color": "#338ced", "position": 1}
```

Request 3:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 1}
```

Answer 3:

```text
200

{"metric": "Water", "date": "2026-12-07", "value": 1.0, "before": null}
```

Request 4:

```http
GET /api/day?date=2026-12-08
```

Answer 4:

```text
200

[{"name": "Water", "kind": "count", "color": "#338ced", "position": 0, "value": null}, {"name": "Sleep", "kind": "number", "color": "#338ced", "position": 1, "value": null}]
```

### Other days don't leak in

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

{"name": "Sleep", "kind": "number"}
```

Answer 2:

```text
201

{"name": "Sleep", "kind": "number", "color": "#338ced", "position": 1}
```

Request 3:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-06", "mode": "add", "value": 5}
```

Answer 3:

```text
200

{"metric": "Water", "date": "2026-12-06", "value": 5.0, "before": null}
```

Request 4:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 1}
```

Answer 4:

```text
200

{"metric": "Water", "date": "2026-12-07", "value": 1.0, "before": null}
```

Request 5:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-08", "mode": "add", "value": 9}
```

Answer 5:

```text
200

{"metric": "Water", "date": "2026-12-08", "value": 9.0, "before": null}
```

Request 6:

```http
POST /api/log
X-Kiro: 1

{"metric": "Sleep", "date": "2026-12-06", "mode": "set", "value": 6}
```

Answer 6:

```text
200

{"metric": "Sleep", "date": "2026-12-06", "value": 6.0, "before": null}
```

Request 7:

```http
POST /api/log
X-Kiro: 1

{"metric": "Sleep", "date": "2026-12-08", "mode": "set", "value": 9}
```

Answer 7:

```text
200

{"metric": "Sleep", "date": "2026-12-08", "value": 9.0, "before": null}
```

Request 8:

```http
GET /api/day?date=2026-12-07
```

Answer 8:

```text
200

[{"name": "Water", "kind": "count", "color": "#338ced", "position": 0, "value": 1.0}, {"name": "Sleep", "kind": "number", "color": "#338ced", "position": 1, "value": null}]
```

### Today

Mounted with the router from `src/router.js`, starting at `/`; with a fresh Pinia; with the clock at 2026-12-07T09:00:00.

The fake server answers (anything else gets a 404):

```text
GET /api/metrics -> 200 [{"name": "Water", "kind": "count", "color": "#338ced", "position": 0}, {"name": "Sleep", "kind": "number", "color": "#9b6dff", "position": 1}, {"name": "Stretch", "kind": "boolean", "color": "#3fbf7f", "position": 2}]
GET /api/day?date=2026-12-07 -> 200 [{"name": "Water", "kind": "count", "color": "#338ced", "position": 0, "value": 3}, {"name": "Sleep", "kind": "number", "color": "#9b6dff", "position": 1, "value": 7.5}, {"name": "Stretch", "kind": "boolean", "color": "#3fbf7f", "position": 2, "value": 1}]
GET /api/year?metric=Water&year=2026 -> 200 {"metric": "Water", "year": 2026, "days": {"2026-12-06": 2, "2026-12-07": 3}}
```

Steps, and what each check found:

```text
mount src/App.vue
texts .metric-card .metric-name   ->   ["Water", "Sleep", "Stretch"]
texts .metric-card .metric-value   ->   ["3", "7.5", "Yes"]
```

### The Metrics page, loaded when it's needed

Mounted with the router from `src/router.js`, starting at `/metrics`; with a fresh Pinia; with the clock at 2026-12-07T09:00:00.

The fake server answers (anything else gets a 404):

```text
GET /api/metrics -> 200 [{"name": "Water", "kind": "count", "color": "#338ced", "position": 0}, {"name": "Sleep", "kind": "number", "color": "#9b6dff", "position": 1}, {"name": "Stretch", "kind": "boolean", "color": "#3fbf7f", "position": 2}]
GET /api/day?date=2026-12-07 -> 200 [{"name": "Water", "kind": "count", "color": "#338ced", "position": 0, "value": 3}, {"name": "Sleep", "kind": "number", "color": "#9b6dff", "position": 1, "value": 7.5}, {"name": "Stretch", "kind": "boolean", "color": "#3fbf7f", "position": 2, "value": 1}]
GET /api/year?metric=Water&year=2026 -> 200 {"metric": "Water", "year": 2026, "days": {"2026-12-06": 2, "2026-12-07": 3}}
```

Steps, and what each check found:

```text
mount src/App.vue
texts .metric-item .metric-name   ->   ["Water", "Sleep", "Stretch"]
route   ->   "/metrics"
```

### The Insights page, loaded when it's needed

Mounted with the router from `src/router.js`, starting at `/insights`; with a fresh Pinia; with the clock at 2026-12-07T09:00:00.

The fake server answers (anything else gets a 404):

```text
GET /api/metrics -> 200 [{"name": "Water", "kind": "count", "color": "#338ced", "position": 0}, {"name": "Sleep", "kind": "number", "color": "#9b6dff", "position": 1}, {"name": "Stretch", "kind": "boolean", "color": "#3fbf7f", "position": 2}]
GET /api/day?date=2026-12-07 -> 200 [{"name": "Water", "kind": "count", "color": "#338ced", "position": 0, "value": 3}, {"name": "Sleep", "kind": "number", "color": "#9b6dff", "position": 1, "value": 7.5}, {"name": "Stretch", "kind": "boolean", "color": "#3fbf7f", "position": 2, "value": 1}]
GET /api/year?metric=Water&year=2026 -> 200 {"metric": "Water", "year": 2026, "days": {"2026-12-06": 2, "2026-12-07": 3}}
```

Steps, and what each check found:

```text
mount src/App.vue
count .day:not(.blank)   ->   365
classes .day[data-date="2026-12-07"]   ->   ["day", "l4"]
texts .tile-value   ->   ["5", "2", "2 days", "2.5"]
```

## Edge cases

### The order you chose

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

{"name": "Sleep", "kind": "number"}
```

Answer 2:

```text
201

{"name": "Sleep", "kind": "number", "color": "#338ced", "position": 1}
```

Request 3:

```http
POST /api/metrics
X-Kiro: 1

{"name": "Steps", "kind": "count"}
```

Answer 3:

```text
201

{"name": "Steps", "kind": "count", "color": "#338ced", "position": 2}
```

Request 4:

```http
POST /api/log
X-Kiro: 1

{"metric": "Steps", "date": "2026-12-07", "mode": "add", "value": 4000}
```

Answer 4:

```text
200

{"metric": "Steps", "date": "2026-12-07", "value": 4000.0, "before": null}
```

Request 5:

```http
POST /api/metrics/order
X-Kiro: 1

{"names": ["Steps", "Water", "Sleep"]}
```

Answer 5:

```text
200

[{"name": "Steps", "kind": "count", "color": "#338ced", "position": 0}, {"name": "Water", "kind": "count", "color": "#338ced", "position": 1}, {"name": "Sleep", "kind": "number", "color": "#338ced", "position": 2}]
```

Request 6:

```http
GET /api/day?date=2026-12-07
```

Answer 6:

```text
200

[{"name": "Steps", "kind": "count", "color": "#338ced", "position": 0, "value": 4000.0}, {"name": "Water", "kind": "count", "color": "#338ced", "position": 1, "value": null}, {"name": "Sleep", "kind": "number", "color": "#338ced", "position": 2, "value": null}]
```

### Cleared, renamed and deleted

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

{"name": "Sleep", "kind": "number"}
```

Answer 2:

```text
201

{"name": "Sleep", "kind": "number", "color": "#338ced", "position": 1}
```

Request 3:

```http
POST /api/metrics
X-Kiro: 1

{"name": "Mood", "kind": "number"}
```

Answer 3:

```text
201

{"name": "Mood", "kind": "number", "color": "#338ced", "position": 2}
```

Request 4:

```http
POST /api/log
X-Kiro: 1

{"metric": "Sleep", "date": "2026-12-07", "mode": "set", "value": 8}
```

Answer 4:

```text
200

{"metric": "Sleep", "date": "2026-12-07", "value": 8.0, "before": null}
```

Request 5:

```http
POST /api/log
X-Kiro: 1

{"metric": "Sleep", "date": "2026-12-07", "mode": "set", "value": null}
```

Answer 5:

```text
200

{"metric": "Sleep", "date": "2026-12-07", "value": null, "before": 8.0}
```

Request 6:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 2}
```

Answer 6:

```text
200

{"metric": "Water", "date": "2026-12-07", "value": 2.0, "before": null}
```

Request 7:

```http
PATCH /api/metrics/Water
X-Kiro: 1

{"name": "Glasses"}
```

Answer 7:

```text
200

{"name": "Glasses", "kind": "count", "color": "#338ced", "position": 0}
```

Request 8:

```http
POST /api/log
X-Kiro: 1

{"metric": "Mood", "date": "2026-12-07", "mode": "set", "value": 4}
```

Answer 8:

```text
200

{"metric": "Mood", "date": "2026-12-07", "value": 4.0, "before": null}
```

Request 9:

```http
DELETE /api/metrics/Mood
X-Kiro: 1
```

Answer 9:

```text
200

{"deleted": "Mood"}
```

Request 10:

```http
GET /api/day?date=2026-12-07
```

Answer 10:

```text
200

[{"name": "Glasses", "kind": "count", "color": "#338ced", "position": 0, "value": 2.0}, {"name": "Sleep", "kind": "number", "color": "#338ced", "position": 1, "value": null}]
```

### Twelve metrics

Request 1:

```http
POST /api/metrics
X-Kiro: 1

{"name": "Metric 00", "kind": "count"}
```

Answer 1:

```text
201

{"name": "Metric 00", "kind": "count", "color": "#338ced", "position": 0}
```

Request 2:

```http
POST /api/metrics
X-Kiro: 1

{"name": "Metric 01", "kind": "number"}
```

Answer 2:

```text
201

{"name": "Metric 01", "kind": "number", "color": "#338ced", "position": 1}
```

Request 3:

```http
POST /api/metrics
X-Kiro: 1

{"name": "Metric 02", "kind": "boolean"}
```

Answer 3:

```text
201

{"name": "Metric 02", "kind": "boolean", "color": "#338ced", "position": 2}
```

Request 4:

```http
POST /api/metrics
X-Kiro: 1

{"name": "Metric 03", "kind": "count"}
```

Answer 4:

```text
201

{"name": "Metric 03", "kind": "count", "color": "#338ced", "position": 3}
```

Request 5:

```http
POST /api/metrics
X-Kiro: 1

{"name": "Metric 04", "kind": "number"}
```

Answer 5:

```text
201

{"name": "Metric 04", "kind": "number", "color": "#338ced", "position": 4}
```

Request 6:

```http
POST /api/metrics
X-Kiro: 1

{"name": "Metric 05", "kind": "boolean"}
```

Answer 6:

```text
201

{"name": "Metric 05", "kind": "boolean", "color": "#338ced", "position": 5}
```

Request 7:

```http
POST /api/metrics
X-Kiro: 1

{"name": "Metric 06", "kind": "count"}
```

Answer 7:

```text
201

{"name": "Metric 06", "kind": "count", "color": "#338ced", "position": 6}
```

Request 8:

```http
POST /api/metrics
X-Kiro: 1

{"name": "Metric 07", "kind": "number"}
```

Answer 8:

```text
201

{"name": "Metric 07", "kind": "number", "color": "#338ced", "position": 7}
```

Request 9:

```http
POST /api/metrics
X-Kiro: 1

{"name": "Metric 08", "kind": "boolean"}
```

Answer 9:

```text
201

{"name": "Metric 08", "kind": "boolean", "color": "#338ced", "position": 8}
```

Request 10:

```http
POST /api/metrics
X-Kiro: 1

{"name": "Metric 09", "kind": "count"}
```

Answer 10:

```text
201

{"name": "Metric 09", "kind": "count", "color": "#338ced", "position": 9}
```

Request 11:

```http
POST /api/metrics
X-Kiro: 1

{"name": "Metric 10", "kind": "number"}
```

Answer 11:

```text
201

{"name": "Metric 10", "kind": "number", "color": "#338ced", "position": 10}
```

Request 12:

```http
POST /api/metrics
X-Kiro: 1

{"name": "Metric 11", "kind": "boolean"}
```

Answer 12:

```text
201

{"name": "Metric 11", "kind": "boolean", "color": "#338ced", "position": 11}
```

Request 13:

```http
POST /api/log
X-Kiro: 1

{"metric": "Metric 00", "date": "2026-12-07", "mode": "add", "value": 2}
```

Answer 13:

```text
200

{"metric": "Metric 00", "date": "2026-12-07", "value": 2.0, "before": null}
```

Request 14:

```http
POST /api/log
X-Kiro: 1

{"metric": "Metric 01", "date": "2026-12-07", "mode": "set", "value": 4.5}
```

Answer 14:

```text
200

{"metric": "Metric 01", "date": "2026-12-07", "value": 4.5, "before": null}
```

Request 15:

```http
POST /api/log
X-Kiro: 1

{"metric": "Metric 02", "date": "2026-12-07", "mode": "set", "value": 1}
```

Answer 15:

```text
200

{"metric": "Metric 02", "date": "2026-12-07", "value": 1.0, "before": null}
```

Request 16:

```http
POST /api/log
X-Kiro: 1

{"metric": "Metric 04", "date": "2026-12-07", "mode": "set", "value": 4.5}
```

Answer 16:

```text
200

{"metric": "Metric 04", "date": "2026-12-07", "value": 4.5, "before": null}
```

Request 17:

```http
POST /api/log
X-Kiro: 1

{"metric": "Metric 05", "date": "2026-12-07", "mode": "set", "value": 1}
```

Answer 17:

```text
200

{"metric": "Metric 05", "date": "2026-12-07", "value": 1.0, "before": null}
```

Request 18:

```http
POST /api/log
X-Kiro: 1

{"metric": "Metric 06", "date": "2026-12-07", "mode": "add", "value": 2}
```

Answer 18:

```text
200

{"metric": "Metric 06", "date": "2026-12-07", "value": 2.0, "before": null}
```

Request 19:

```http
POST /api/log
X-Kiro: 1

{"metric": "Metric 08", "date": "2026-12-07", "mode": "set", "value": 1}
```

Answer 19:

```text
200

{"metric": "Metric 08", "date": "2026-12-07", "value": 1.0, "before": null}
```

Request 20:

```http
POST /api/log
X-Kiro: 1

{"metric": "Metric 09", "date": "2026-12-07", "mode": "add", "value": 2}
```

Answer 20:

```text
200

{"metric": "Metric 09", "date": "2026-12-07", "value": 2.0, "before": null}
```

Request 21:

```http
POST /api/log
X-Kiro: 1

{"metric": "Metric 10", "date": "2026-12-07", "mode": "set", "value": 4.5}
```

Answer 21:

```text
200

{"metric": "Metric 10", "date": "2026-12-07", "value": 4.5, "before": null}
```

Request 22:

```http
GET /api/day?date=2026-12-07
```

Answer 22:

```text
200

[{"name": "Metric 00", "kind": "count", "color": "#338ced", "position": 0, "value": 2.0}, {"name": "Metric 01", "kind": "number", "color": "#338ced", "position": 1, "value": 4.5}, {"name": "Metric 02", "kind": "boolean", "color": "#338ced", "position": 2, "value": 1.0}, {"name": "Metric 03", "kind": "count", "color": "#338ced", "position": 3, "value": null}, {"name": "Metric 04", "kind": "number", "color": "#338ced", "position": 4, "value": 4.5}, {"name": "Metric 05", "kind": "boolean", "color": "#338ced", "position": 5, "value": 1.0}, {"name": "Metric 06", "kind": "count", "color": "#338ced", "position": 6, "value": 2.0}, {"name": "Metric 07", "kind": "number", "color": "#338ced", "position": 7, "value": null}, {"name": "Metric 08", "kind": "boolean", "color": "#338ced", "position": 8, "value": 1.0}, {"name": "Metric 09", "kind": "count", "color": "#338ced", "position": 9, "value": 2.0}, {"name": "Metric 10", "kind": "number", "color": "#338ced", "position": 10, "value": 4.5}, {"name": "Metric 11", "kind": "boolean", "color": "#338ced", "position": 11, "value": null}]
```

### Going from page to page

Mounted with the router from `src/router.js`, starting at `/`; with a fresh Pinia; with the clock at 2026-12-07T09:00:00.

The fake server answers (anything else gets a 404):

```text
GET /api/metrics -> 200 [{"name": "Water", "kind": "count", "color": "#338ced", "position": 0}, {"name": "Sleep", "kind": "number", "color": "#9b6dff", "position": 1}, {"name": "Stretch", "kind": "boolean", "color": "#3fbf7f", "position": 2}]
GET /api/day?date=2026-12-07 -> 200 [{"name": "Water", "kind": "count", "color": "#338ced", "position": 0, "value": 3}, {"name": "Sleep", "kind": "number", "color": "#9b6dff", "position": 1, "value": 7.5}, {"name": "Stretch", "kind": "boolean", "color": "#3fbf7f", "position": 2, "value": 1}]
GET /api/year?metric=Water&year=2026 -> 200 {"metric": "Water", "year": 2026, "days": {"2026-12-06": 2, "2026-12-07": 3}}
```

Steps, and what each check found:

```text
mount src/App.vue
go /insights
text .year   ->   "2026"
go /metrics
count .metric-item   ->   3
go /
count .metric-card   ->   3
requests   ->   ["GET /api/day?date=2026-12-07", "GET /api/metrics", "GET /api/year?metric=Water&year=2026", "GET /api/metrics", "GET /api/day?date=2026-12-07"]
```

## Invalid input

### Days that aren't days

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
GET /api/day?date=2026-02-30
```

Answer 2:

```text
400

{"error": "date must be a real date like 2026-12-07"}
```

Request 3:

```http
GET /api/day?date=yesterday
```

Answer 3:

```text
400

{"error": "date must be a real date like 2026-12-07"}
```

Request 4:

```http
GET /api/day
```

Answer 4:

```text
400

{"error": "date must be a real date like 2026-12-07"}
```

### An address that isn't a page

Mounted with the router from `src/router.js`, starting at `/nowhere`; with a fresh Pinia; with the clock at 2026-12-07T09:00:00.

The fake server answers (anything else gets a 404):

```text
GET /api/metrics -> 200 [{"name": "Water", "kind": "count", "color": "#338ced", "position": 0}, {"name": "Sleep", "kind": "number", "color": "#9b6dff", "position": 1}, {"name": "Stretch", "kind": "boolean", "color": "#3fbf7f", "position": 2}]
GET /api/day?date=2026-12-07 -> 200 [{"name": "Water", "kind": "count", "color": "#338ced", "position": 0, "value": 3}, {"name": "Sleep", "kind": "number", "color": "#9b6dff", "position": 1, "value": 7.5}, {"name": "Stretch", "kind": "boolean", "color": "#3fbf7f", "position": 2, "value": 1}]
GET /api/year?metric=Water&year=2026 -> 200 {"metric": "Water", "year": 2026, "days": {"2026-12-06": 2, "2026-12-07": 3}}
```

Steps, and what each check found:

```text
mount src/App.vue
route   ->   "/"
text .date-title   ->   "Monday 7 December 2026"
```
