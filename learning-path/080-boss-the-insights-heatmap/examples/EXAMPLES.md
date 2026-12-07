# Examples: 080 Boss: The Insights Heatmap

Calls test `yearStats` in `src/stats.js`. The other cases mount `App.vue` on 7 December 2026, with a fake API: `GET /api/metrics` answers Water and Deep sleep, and `GET /api/year` answers a few days of each (Water: 2, 3, 1 on 1-3 December, 4 on the 5th and 3 on the 6th). `requests` lists the requests made since the last time it was asked; `[data-date="2026-12-06"]` is 6 December's square.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

| Case | Call | Result |
|------|------|--------|
| A few days of water | `yearStats({"2026-12-01": 2, "2026-12-02": 3, "2026-12-03": 1, "2026-12-05": 4})` | `{"total": 10, "daysLogged": 4, "bestStreak": 3, "average": 2.5}` |

### Opening the page

Mounted with the clock at 2026-12-07T09:00:00.

The fake server answers (anything else gets a 404):

```text
GET /api/metrics -> 200 [{"name": "Water", "kind": "count", "aggregate": "sum"}, {"name": "Deep sleep", "kind": "number", "aggregate": "last"}]
GET /api/year?metric=Water&year=2026 -> 200 {"metric": "Water", "year": 2026, "days": {"2026-12-01": 2, "2026-12-02": 3, "2026-12-03": 1, "2026-12-05": 4, "2026-12-06": 3}}
GET /api/year?metric=Deep%20sleep&year=2026 -> 200 {"metric": "Deep sleep", "year": 2026, "days": {"2026-11-30": 1.5, "2026-12-01": 2.25}}
```

Steps, and what each check found:

```text
mount src/App.vue
requests   ->   ["GET /api/metrics", "GET /api/year?metric=Water&year=2026"]
texts #metric option   ->   ["Water", "Deep sleep"]
value #metric   ->   "Water"
text .year   ->   "2026"
texts .tile-value   ->   ["13", "5", "3 days", "2.6"]
texts .tile-label   ->   ["Total", "Days logged", "Best streak", "Average"]
```

### The heatmap

Mounted with the clock at 2026-12-07T09:00:00.

The fake server answers (anything else gets a 404):

```text
GET /api/metrics -> 200 [{"name": "Water", "kind": "count", "aggregate": "sum"}, {"name": "Deep sleep", "kind": "number", "aggregate": "last"}]
GET /api/year?metric=Water&year=2026 -> 200 {"metric": "Water", "year": 2026, "days": {"2026-12-01": 2, "2026-12-02": 3, "2026-12-03": 1, "2026-12-05": 4, "2026-12-06": 3}}
GET /api/year?metric=Deep%20sleep&year=2026 -> 200 {"metric": "Deep sleep", "year": 2026, "days": {"2026-11-30": 1.5, "2026-12-01": 2.25}}
```

Steps, and what each check found:

```text
mount src/App.vue
count button.day   ->   365
count .day.blank   ->   6
attr [data-date="2026-12-06"] aria-label   ->   "2026-12-06: 3"
classes [data-date="2026-12-06"]   ->   ["day", "l4"]
classes [data-date="2026-12-03"]   ->   ["day", "l2"]
attr [data-date="2026-07-04"] aria-label   ->   "2026-07-04: nothing"
count .legend .swatch   ->   5
```

### Another metric

Mounted with the clock at 2026-12-07T09:00:00.

The fake server answers (anything else gets a 404):

```text
GET /api/metrics -> 200 [{"name": "Water", "kind": "count", "aggregate": "sum"}, {"name": "Deep sleep", "kind": "number", "aggregate": "last"}]
GET /api/year?metric=Water&year=2026 -> 200 {"metric": "Water", "year": 2026, "days": {"2026-12-01": 2, "2026-12-02": 3, "2026-12-03": 1, "2026-12-05": 4, "2026-12-06": 3}}
GET /api/year?metric=Deep%20sleep&year=2026 -> 200 {"metric": "Deep sleep", "year": 2026, "days": {"2026-11-30": 1.5, "2026-12-01": 2.25}}
```

Steps, and what each check found:

```text
mount src/App.vue
requests   ->   ["GET /api/metrics", "GET /api/year?metric=Water&year=2026"]
select #metric Deep sleep
requests   ->   ["GET /api/year?metric=Deep%20sleep&year=2026"]
texts .tile-value   ->   ["3.75", "2", "2 days", "1.9"]
```

### Clicking a day

Mounted with the clock at 2026-12-07T09:00:00.

The fake server answers (anything else gets a 404):

```text
GET /api/metrics -> 200 [{"name": "Water", "kind": "count", "aggregate": "sum"}, {"name": "Deep sleep", "kind": "number", "aggregate": "last"}]
GET /api/year?metric=Water&year=2026 -> 200 {"metric": "Water", "year": 2026, "days": {"2026-12-01": 2, "2026-12-02": 3, "2026-12-03": 1, "2026-12-05": 4, "2026-12-06": 3}}
GET /api/year?metric=Deep%20sleep&year=2026 -> 200 {"metric": "Deep sleep", "year": 2026, "days": {"2026-11-30": 1.5, "2026-12-01": 2.25}}
```

Steps, and what each check found:

```text
mount src/App.vue
click [data-date="2026-12-06"]
text .modal h2   ->   "Sunday 6 December 2026"
text .picked-value   ->   "Water: 3"
click .close
count .modal   ->   0
```

### Showing numbers

Mounted with the clock at 2026-12-07T09:00:00.

The fake server answers (anything else gets a 404):

```text
GET /api/metrics -> 200 [{"name": "Water", "kind": "count", "aggregate": "sum"}, {"name": "Deep sleep", "kind": "number", "aggregate": "last"}]
GET /api/year?metric=Water&year=2026 -> 200 {"metric": "Water", "year": 2026, "days": {"2026-12-01": 2, "2026-12-02": 3, "2026-12-03": 1, "2026-12-05": 4, "2026-12-06": 3}}
GET /api/year?metric=Deep%20sleep&year=2026 -> 200 {"metric": "Deep sleep", "year": 2026, "days": {"2026-11-30": 1.5, "2026-12-01": 2.25}}
```

Steps, and what each check found:

```text
mount src/App.vue
text [data-date="2026-12-06"]   ->   ""
check #show-numbers true
text [data-date="2026-12-06"]   ->   "3"
text [data-date="2026-12-04"]   ->   ""
storage insights.showNumbers   ->   "true"
```

### The year before

Mounted with the clock at 2026-12-07T09:00:00.

The fake server answers (anything else gets a 404):

```text
GET /api/metrics -> 200 [{"name": "Water", "kind": "count", "aggregate": "sum"}, {"name": "Deep sleep", "kind": "number", "aggregate": "last"}]
GET /api/year?metric=Water&year=2026 -> 200 {"metric": "Water", "year": 2026, "days": {"2026-12-01": 2, "2026-12-02": 3, "2026-12-03": 1, "2026-12-05": 4, "2026-12-06": 3}}
GET /api/year?metric=Deep%20sleep&year=2026 -> 200 {"metric": "Deep sleep", "year": 2026, "days": {"2026-11-30": 1.5, "2026-12-01": 2.25}}
GET /api/year?metric=Water&year=2025 -> 200 {"metric": "Water", "year": 2025, "days": {"2025-02-28": 1, "2025-03-01": 1}}
```

Steps, and what each check found:

```text
mount src/App.vue
click .prev-year
text .year   ->   "2025"
requests   ->   ["GET /api/metrics", "GET /api/year?metric=Water&year=2026", "GET /api/year?metric=Water&year=2025"]
texts .tile-value   ->   ["2", "2", "2 days", "1"]
attr .next-year disabled   ->   null
```

## Edge cases

| Case | Call | Result |
|------|------|--------|
| A streak across two months, and a zero | `yearStats({"2026-01-31": 1, "2026-02-01": 1, "2026-02-02": 0, "2026-02-03": 2})` | `{"total": 4, "daysLogged": 3, "bestStreak": 2, "average": 1.3}` |
| Decimals | `yearStats({"2026-03-01": 0.1, "2026-03-02": 0.2})` | `{"total": 0.3, "daysLogged": 2, "bestStreak": 2, "average": 0.2}` |
| Nothing logged | `yearStats({})` | `{"total": 0, "daysLogged": 0, "bestStreak": 0, "average": 0}` |

### Numbers remembered from last time

Mounted with the clock at 2026-12-07T09:00:00; with localStorage `insights.showNumbers` = `true`.

The fake server answers (anything else gets a 404):

```text
GET /api/metrics -> 200 [{"name": "Water", "kind": "count", "aggregate": "sum"}, {"name": "Deep sleep", "kind": "number", "aggregate": "last"}]
GET /api/year?metric=Water&year=2026 -> 200 {"metric": "Water", "year": 2026, "days": {"2026-12-01": 2, "2026-12-02": 3, "2026-12-03": 1, "2026-12-05": 4, "2026-12-06": 3}}
GET /api/year?metric=Deep%20sleep&year=2026 -> 200 {"metric": "Deep sleep", "year": 2026, "days": {"2026-11-30": 1.5, "2026-12-01": 2.25}}
```

Steps, and what each check found:

```text
mount src/App.vue
value #show-numbers   ->   true
text [data-date="2026-12-06"]   ->   "3"
attr .next-year disabled   ->   ""
```

### Clicking an empty day

Mounted with the clock at 2026-12-07T09:00:00.

The fake server answers (anything else gets a 404):

```text
GET /api/metrics -> 200 [{"name": "Water", "kind": "count", "aggregate": "sum"}, {"name": "Deep sleep", "kind": "number", "aggregate": "last"}]
GET /api/year?metric=Water&year=2026 -> 200 {"metric": "Water", "year": 2026, "days": {"2026-12-01": 2, "2026-12-02": 3, "2026-12-03": 1, "2026-12-05": 4, "2026-12-06": 3}}
GET /api/year?metric=Deep%20sleep&year=2026 -> 200 {"metric": "Deep sleep", "year": 2026, "days": {"2026-11-30": 1.5, "2026-12-01": 2.25}}
```

Steps, and what each check found:

```text
mount src/App.vue
click [data-date="2026-12-04"]
text .modal h2   ->   "Friday 4 December 2026"
text .picked-value   ->   "Nothing logged for Water."
```

## Invalid input

| Case | Call | Result |
|------|------|--------|
| Not a date | `yearStats({"2026-02-30": 1})` | raises `RangeError` |

### A metric that has gone

Mounted with the clock at 2026-12-07T09:00:00.

The fake server answers (anything else gets a 404):

```text
GET /api/metrics -> 200 [{"name": "Gone", "kind": "count", "aggregate": "sum"}]
GET /api/year?metric=Gone&year=2026 -> 404 {"error": "no metric called 'Gone'"}
```

Steps, and what each check found:

```text
mount src/App.vue
text .error   ->   "no metric called 'Gone'"
texts .tile-value   ->   ["0", "0", "0 days", "0"]
```

### No metrics yet

Mounted with the clock at 2026-12-07T09:00:00.

The fake server answers (anything else gets a 404):

```text
GET /api/metrics -> 200 []
```

Steps, and what each check found:

```text
mount src/App.vue
text .message   ->   "No metrics yet."
count button.day   ->   0
requests   ->   ["GET /api/metrics"]
```

### A broken stored setting

Mounted with the clock at 2026-12-07T09:00:00; with localStorage `insights.showNumbers` = `"yes"`.

The fake server answers (anything else gets a 404):

```text
GET /api/metrics -> 200 [{"name": "Water", "kind": "count", "aggregate": "sum"}, {"name": "Deep sleep", "kind": "number", "aggregate": "last"}]
GET /api/year?metric=Water&year=2026 -> 200 {"metric": "Water", "year": 2026, "days": {"2026-12-01": 2, "2026-12-02": 3, "2026-12-03": 1, "2026-12-05": 4, "2026-12-06": 3}}
GET /api/year?metric=Deep%20sleep&year=2026 -> 200 {"metric": "Deep sleep", "year": 2026, "days": {"2026-11-30": 1.5, "2026-12-01": 2.25}}
```

Steps, and what each check found:

```text
mount src/App.vue
value #show-numbers   ->   false
text [data-date="2026-12-06"]   ->   ""
```
