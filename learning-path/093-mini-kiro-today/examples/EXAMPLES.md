# Examples: 093 mini-Kiro Today

The page cases mount `App.vue` at `/` on 7 December 2026 with a fake API whose `GET /api/day` answers Water (count, 2), Sleep (number, nothing yet) and Stretch (yes / no, nothing yet). The API cases start `server.py` in an empty folder (changes carry `X-Kiro: 1`).

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

### The cards

Mounted with the router from `src/router.js`, starting at `/`; with a fresh Pinia; with the clock at 2026-12-07T09:00:00.

The fake server answers (anything else gets a 404):

```text
GET /api/day?date=2026-12-07 -> 200 [{"name": "Water", "kind": "count", "color": "#338ced", "position": 0, "value": 2}, {"name": "Sleep", "kind": "number", "color": "#9b6dff", "position": 1, "value": null}, {"name": "Stretch", "kind": "boolean", "color": "#3fbf7f", "position": 2, "value": null}]
```

Steps, and what each check found:

```text
mount src/App.vue
texts .metric-card .metric-name   ->   ["Water", "Sleep", "Stretch"]
texts .metric-card .metric-value   ->   ["2", "–", "No"]
count .metric-card:nth-child(1) .plus   ->   1
count .metric-card:nth-child(2) .number-input   ->   1
attr .metric-card:nth-child(3) .toggle aria-pressed   ->   "false"
attr .layout-cards aria-pressed   ->   "true"
```

### Adding one

Mounted with the router from `src/router.js`, starting at `/`; with a fresh Pinia; with the clock at 2026-12-07T09:00:00.

The fake server answers (anything else gets a 404):

```text
GET /api/day?date=2026-12-07 -> 200 [{"name": "Water", "kind": "count", "color": "#338ced", "position": 0, "value": 2}, {"name": "Sleep", "kind": "number", "color": "#9b6dff", "position": 1, "value": null}, {"name": "Stretch", "kind": "boolean", "color": "#3fbf7f", "position": 2, "value": null}]
POST /api/log -> 200 {"metric": "Water", "date": "2026-12-07", "value": 3, "before": 2}
```

Steps, and what each check found:

```text
mount src/App.vue
click .metric-card:nth-child(1) .plus
requests   ->   ["GET /api/day?date=2026-12-07", "POST /api/log {\"metric\":\"Water\",\"date\":\"2026-12-07\",\"mode\":\"add\",\"value\":1}"]
text .metric-card:nth-child(1) .metric-value   ->   "3"
text .toast-text   ->   "Water is now 3"
```

### Saving a number

Mounted with the router from `src/router.js`, starting at `/`; with a fresh Pinia; with the clock at 2026-12-07T09:00:00.

The fake server answers (anything else gets a 404):

```text
GET /api/day?date=2026-12-07 -> 200 [{"name": "Water", "kind": "count", "color": "#338ced", "position": 0, "value": 2}, {"name": "Sleep", "kind": "number", "color": "#9b6dff", "position": 1, "value": null}, {"name": "Stretch", "kind": "boolean", "color": "#3fbf7f", "position": 2, "value": null}]
POST /api/log -> 200 {"metric": "Sleep", "date": "2026-12-07", "value": 7.5, "before": null}
```

Steps, and what each check found:

```text
mount src/App.vue
fill .number-input 7.5
click .save
requests   ->   ["GET /api/day?date=2026-12-07", "POST /api/log {\"metric\":\"Sleep\",\"date\":\"2026-12-07\",\"mode\":\"set\",\"value\":7.5}"]
text .metric-card:nth-child(2) .metric-value   ->   "7.5"
value .number-input   ->   ""
```

### Ticking off a yes / no

Mounted with the router from `src/router.js`, starting at `/`; with a fresh Pinia; with the clock at 2026-12-07T09:00:00.

The fake server answers (anything else gets a 404):

```text
GET /api/day?date=2026-12-07 -> 200 [{"name": "Water", "kind": "count", "color": "#338ced", "position": 0, "value": 2}, {"name": "Sleep", "kind": "number", "color": "#9b6dff", "position": 1, "value": null}, {"name": "Stretch", "kind": "boolean", "color": "#3fbf7f", "position": 2, "value": null}]
POST /api/log -> 200 {"metric": "Stretch", "date": "2026-12-07", "value": 1, "before": null}
```

Steps, and what each check found:

```text
mount src/App.vue
click .toggle
requests   ->   ["GET /api/day?date=2026-12-07", "POST /api/log {\"metric\":\"Stretch\",\"date\":\"2026-12-07\",\"mode\":\"set\",\"value\":1}"]
attr .toggle aria-pressed   ->   "true"
text .metric-card:nth-child(3) .metric-value   ->   "Yes"
```

### Undo

Mounted with the router from `src/router.js`, starting at `/`; with a fresh Pinia; with the clock at 2026-12-07T09:00:00.

The fake server answers (anything else gets a 404):

```text
GET /api/day?date=2026-12-07 -> 200 [{"name": "Water", "kind": "count", "color": "#338ced", "position": 0, "value": 2}, {"name": "Sleep", "kind": "number", "color": "#9b6dff", "position": 1, "value": null}, {"name": "Stretch", "kind": "boolean", "color": "#3fbf7f", "position": 2, "value": null}]
POST /api/log -> in turn:
    1. 200 {"metric": "Water", "date": "2026-12-07", "value": 3, "before": 2}
    2. 200 {"metric": "Water", "date": "2026-12-07", "value": 2, "before": 3}
    (the last answer repeats)
```

Steps, and what each check found:

```text
mount src/App.vue
click .metric-card:nth-child(1) .plus
text .metric-card:nth-child(1) .metric-value   ->   "3"
click .undo
requests   ->   ["GET /api/day?date=2026-12-07", "POST /api/log {\"metric\":\"Water\",\"date\":\"2026-12-07\",\"mode\":\"add\",\"value\":1}", "POST /api/log {\"metric\":\"Water\",\"date\":\"2026-12-07\",\"mode\":\"set\",\"value\":2}"]
text .metric-card:nth-child(1) .metric-value   ->   "2"
count .toast   ->   0
```

### Switching to cells

Mounted with the router from `src/router.js`, starting at `/`; with a fresh Pinia; with the clock at 2026-12-07T09:00:00.

The fake server answers (anything else gets a 404):

```text
GET /api/day?date=2026-12-07 -> 200 [{"name": "Water", "kind": "count", "color": "#338ced", "position": 0, "value": 2}, {"name": "Sleep", "kind": "number", "color": "#9b6dff", "position": 1, "value": null}, {"name": "Stretch", "kind": "boolean", "color": "#3fbf7f", "position": 2, "value": null}]
```

Steps, and what each check found:

```text
mount src/App.vue
click .layout-cells
classes .metric-list   ->   ["cells", "metric-list"]
attr .layout-cells aria-pressed   ->   "true"
storage minikiro.layout   ->   "\"cells\""
```

### What was there before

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

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 2}
```

Answer 2:

```text
200

{"metric": "Water", "date": "2026-12-07", "value": 2.0, "before": null}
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

{"metric": "Water", "date": "2026-12-07", "value": 3.0, "before": 2.0}
```

## Edge cases

### Before the server answers

Mounted with the router from `src/router.js`, starting at `/`; with a fresh Pinia; with the clock at 2026-12-07T09:00:00.

The fake server answers (anything else gets a 404):

```text
GET /api/day?date=2026-12-07 -> 200 [{"name": "Water", "kind": "count", "color": "#338ced", "position": 0, "value": 2}, {"name": "Sleep", "kind": "number", "color": "#9b6dff", "position": 1, "value": null}, {"name": "Stretch", "kind": "boolean", "color": "#3fbf7f", "position": 2, "value": null}]
POST /api/log -> 200 {"metric": "Water", "date": "2026-12-07", "value": 3, "before": 2}   (held until `release`)
```

Steps, and what each check found:

```text
mount src/App.vue
click .metric-card:nth-child(1) .plus
text .metric-card:nth-child(1) .metric-value   ->   "3"
classes .metric-card:nth-child(1)   ->   ["metric-card", "saving"]
count .toast   ->   0
release
classes .metric-card:nth-child(1)   ->   ["metric-card"]
text .toast-text   ->   "Water is now 3"
```

### The server knows better

Mounted with the router from `src/router.js`, starting at `/`; with a fresh Pinia; with the clock at 2026-12-07T09:00:00.

The fake server answers (anything else gets a 404):

```text
GET /api/day?date=2026-12-07 -> 200 [{"name": "Water", "kind": "count", "color": "#338ced", "position": 0, "value": 2}, {"name": "Sleep", "kind": "number", "color": "#9b6dff", "position": 1, "value": null}, {"name": "Stretch", "kind": "boolean", "color": "#3fbf7f", "position": 2, "value": null}]
POST /api/log -> 200 {"metric": "Water", "date": "2026-12-07", "value": 5, "before": 4}
```

Steps, and what each check found:

```text
mount src/App.vue
click .metric-card:nth-child(1) .plus
text .metric-card:nth-child(1) .metric-value   ->   "5"
```

### Cells remembered

Mounted with the router from `src/router.js`, starting at `/`; with a fresh Pinia; with the clock at 2026-12-07T09:00:00; with localStorage `minikiro.layout` = `"cells"`.

The fake server answers (anything else gets a 404):

```text
GET /api/day?date=2026-12-07 -> 200 [{"name": "Water", "kind": "count", "color": "#338ced", "position": 0, "value": 2}, {"name": "Sleep", "kind": "number", "color": "#9b6dff", "position": 1, "value": null}, {"name": "Stretch", "kind": "boolean", "color": "#3fbf7f", "position": 2, "value": null}]
```

Steps, and what each check found:

```text
mount src/App.vue
classes .metric-list   ->   ["cells", "metric-list"]
attr .layout-cells aria-pressed   ->   "true"
```

### The toast goes away

Mounted with the router from `src/router.js`, starting at `/`; with a fresh Pinia; with the clock at 2026-12-07T09:00:00; with a fake clock (`tick` moves it on, in milliseconds).

The fake server answers (anything else gets a 404):

```text
GET /api/day?date=2026-12-07 -> 200 [{"name": "Water", "kind": "count", "color": "#338ced", "position": 0, "value": 2}, {"name": "Sleep", "kind": "number", "color": "#9b6dff", "position": 1, "value": null}, {"name": "Stretch", "kind": "boolean", "color": "#3fbf7f", "position": 2, "value": null}]
POST /api/log -> 200 {"metric": "Water", "date": "2026-12-07", "value": 3, "before": 2}
```

Steps, and what each check found:

```text
mount src/App.vue
click .metric-card:nth-child(1) .plus
count .toast   ->   1
tick 4999
count .toast   ->   1
tick 1
count .toast   ->   0
```

### Nothing there before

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

{"metric": "Sleep", "date": "2026-12-07", "mode": "set", "value": 7.5}
```

Answer 2:

```text
200

{"metric": "Sleep", "date": "2026-12-07", "value": 7.5, "before": null}
```

Request 3:

```http
POST /api/log
X-Kiro: 1

{"metric": "Sleep", "date": "2026-12-07", "mode": "set", "value": null}
```

Answer 3:

```text
200

{"metric": "Sleep", "date": "2026-12-07", "value": null, "before": 7.5}
```

## Invalid input

### Rolling back

Mounted with the router from `src/router.js`, starting at `/`; with a fresh Pinia; with the clock at 2026-12-07T09:00:00.

The fake server answers (anything else gets a 404):

```text
GET /api/day?date=2026-12-07 -> 200 [{"name": "Water", "kind": "count", "color": "#338ced", "position": 0, "value": 2}, {"name": "Sleep", "kind": "number", "color": "#9b6dff", "position": 1, "value": null}, {"name": "Stretch", "kind": "boolean", "color": "#3fbf7f", "position": 2, "value": null}]
POST /api/log -> 500 {"error": "database is locked"}   (held until `release`)
```

Steps, and what each check found:

```text
mount src/App.vue
click .metric-card:nth-child(1) .plus
text .metric-card:nth-child(1) .metric-value   ->   "3"
release
text .metric-card:nth-child(1) .metric-value   ->   "2"
text .error   ->   "Couldn't save Water: database is locked"
count .toast   ->   0
```

### No number typed

Mounted with the router from `src/router.js`, starting at `/`; with a fresh Pinia; with the clock at 2026-12-07T09:00:00.

The fake server answers (anything else gets a 404):

```text
GET /api/day?date=2026-12-07 -> 200 [{"name": "Water", "kind": "count", "color": "#338ced", "position": 0, "value": 2}, {"name": "Sleep", "kind": "number", "color": "#9b6dff", "position": 1, "value": null}, {"name": "Stretch", "kind": "boolean", "color": "#3fbf7f", "position": 2, "value": null}]
```

Steps, and what each check found:

```text
mount src/App.vue
fill .number-input   
click .save
requests   ->   ["GET /api/day?date=2026-12-07"]
text .hint   ->   "Type a number first"
```

### A broken stored layout

Mounted with the router from `src/router.js`, starting at `/`; with a fresh Pinia; with the clock at 2026-12-07T09:00:00; with localStorage `minikiro.layout` = `"tiles"`.

The fake server answers (anything else gets a 404):

```text
GET /api/day?date=2026-12-07 -> 200 [{"name": "Water", "kind": "count", "color": "#338ced", "position": 0, "value": 2}, {"name": "Sleep", "kind": "number", "color": "#9b6dff", "position": 1, "value": null}, {"name": "Stretch", "kind": "boolean", "color": "#3fbf7f", "position": 2, "value": null}]
```

Steps, and what each check found:

```text
mount src/App.vue
classes .metric-list   ->   ["cards", "metric-list"]
attr .layout-cards aria-pressed   ->   "true"
```
