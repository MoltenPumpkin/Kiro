# Examples: 092 mini-Kiro Metrics

The API cases start `server.py` in an empty folder and send it requests (changes carry `X-Kiro: 1`; `%20` is a space in an address). The page cases mount `App.vue` at `/metrics` with a fake API whose `GET /api/metrics` answers Water (count), Steps (count) and Sleep (number), in that order.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

### Reordering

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
POST /api/metrics
X-Kiro: 1

{"name": "Sleep", "kind": "number"}
```

Answer 3:

```text
201

{"name": "Sleep", "kind": "number", "color": "#338ced", "position": 2}
```

Request 4:

```http
POST /api/metrics/order
X-Kiro: 1

{"names": ["Sleep", "Water", "Steps"]}
```

Answer 4:

```text
200

[{"name": "Sleep", "kind": "number", "color": "#338ced", "position": 0}, {"name": "Water", "kind": "count", "color": "#338ced", "position": 1}, {"name": "Steps", "kind": "count", "color": "#338ced", "position": 2}]
```

Request 5:

```http
GET /api/metrics
```

Answer 5:

```text
200

[{"name": "Sleep", "kind": "number", "color": "#338ced", "position": 0}, {"name": "Water", "kind": "count", "color": "#338ced", "position": 1}, {"name": "Steps", "kind": "count", "color": "#338ced", "position": 2}]
```

### Renaming keeps the entries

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

{"metric": "Water", "date": "2026-12-07", "value": 2.0}
```

Request 3:

```http
PATCH /api/metrics/Water
X-Kiro: 1

{"name": "Glasses"}
```

Answer 3:

```text
200

{"name": "Glasses", "kind": "count", "color": "#338ced", "position": 0}
```

Request 4:

```http
POST /api/log
X-Kiro: 1

{"metric": "Glasses", "date": "2026-12-07", "mode": "add", "value": 1}
```

Answer 4:

```text
200

{"metric": "Glasses", "date": "2026-12-07", "value": 3.0}
```

Request 5:

```http
GET /api/day?date=2026-12-07
```

Answer 5:

```text
200

[{"name": "Glasses", "kind": "count", "color": "#338ced", "position": 0, "value": 3.0}]
```

### A new colour, and a name with a space

Request 1:

```http
POST /api/metrics
X-Kiro: 1

{"name": "Deep sleep", "kind": "number"}
```

Answer 1:

```text
201

{"name": "Deep sleep", "kind": "number", "color": "#338ced", "position": 0}
```

Request 2:

```http
PATCH /api/metrics/Deep%20sleep
X-Kiro: 1

{"color": "#9B6DFF"}
```

Answer 2:

```text
200

{"name": "Deep sleep", "kind": "number", "color": "#9b6dff", "position": 0}
```

Request 3:

```http
GET /api/metrics
```

Answer 3:

```text
200

[{"name": "Deep sleep", "kind": "number", "color": "#9b6dff", "position": 0}]
```

### Deleting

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

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 2}
```

Answer 3:

```text
200

{"metric": "Water", "date": "2026-12-07", "value": 2.0}
```

Request 4:

```http
DELETE /api/metrics/Water
X-Kiro: 1
```

Answer 4:

```text
200

{"deleted": "Water"}
```

Request 5:

```http
GET /api/metrics
```

Answer 5:

```text
200

[{"name": "Steps", "kind": "count", "color": "#338ced", "position": 1}]
```

Request 6:

```http
GET /api/day?date=2026-12-07
```

Answer 6:

```text
200

[{"name": "Steps", "kind": "count", "color": "#338ced", "position": 1, "value": null}]
```

### The Metrics page

Mounted with the router from `src/router.js`, starting at `/metrics`; with a fresh Pinia; with the clock at 2026-12-07T09:00:00.

The fake server answers (anything else gets a 404):

```text
GET /api/metrics -> 200 [{"name": "Water", "kind": "count", "color": "#338ced", "position": 0}, {"name": "Steps", "kind": "count", "color": "#e0a030", "position": 1}, {"name": "Sleep", "kind": "number", "color": "#9b6dff", "position": 2}]
```

Steps, and what each check found:

```text
mount src/App.vue
texts .metric-item .metric-name   ->   ["Water", "Steps", "Sleep"]
texts .metric-kind   ->   ["Count", "Count", "Number"]
attr .metric-item:first-child .up disabled   ->   ""
attr .metric-item:last-child .down disabled   ->   ""
texts nav a   ->   ["Today", "Metrics"]
```

### Adding a metric

Mounted with the router from `src/router.js`, starting at `/metrics`; with a fresh Pinia; with the clock at 2026-12-07T09:00:00.

The fake server answers (anything else gets a 404):

```text
GET /api/metrics -> 200 [{"name": "Water", "kind": "count", "color": "#338ced", "position": 0}, {"name": "Steps", "kind": "count", "color": "#e0a030", "position": 1}, {"name": "Sleep", "kind": "number", "color": "#9b6dff", "position": 2}]
POST /api/metrics -> 201 {"name": "Reading", "kind": "number", "color": "#338ced", "position": 3}
```

Steps, and what each check found:

```text
mount src/App.vue
fill #new-name   Reading 
select #new-kind number
click .add
requests   ->   ["GET /api/metrics", "POST /api/metrics {\"name\":\"Reading\",\"kind\":\"number\",\"color\":\"#338ced\"}"]
texts .metric-name   ->   ["Water", "Steps", "Sleep", "Reading"]
value #new-name   ->   ""
```

### Moving Sleep up

Mounted with the router from `src/router.js`, starting at `/metrics`; with a fresh Pinia; with the clock at 2026-12-07T09:00:00.

The fake server answers (anything else gets a 404):

```text
GET /api/metrics -> 200 [{"name": "Water", "kind": "count", "color": "#338ced", "position": 0}, {"name": "Steps", "kind": "count", "color": "#e0a030", "position": 1}, {"name": "Sleep", "kind": "number", "color": "#9b6dff", "position": 2}]
POST /api/metrics/order -> 200 [{"name": "Water", "kind": "count", "color": "#338ced", "position": 0}, {"name": "Sleep", "kind": "number", "color": "#9b6dff", "position": 1}, {"name": "Steps", "kind": "count", "color": "#e0a030", "position": 2}]
```

Steps, and what each check found:

```text
mount src/App.vue
click .metric-item:last-child .up
requests   ->   ["GET /api/metrics", "POST /api/metrics/order {\"names\":[\"Water\",\"Sleep\",\"Steps\"]}"]
texts .metric-name   ->   ["Water", "Sleep", "Steps"]
```

### Deleting after asking

Mounted with the router from `src/router.js`, starting at `/metrics`; with a fresh Pinia; with the clock at 2026-12-07T09:00:00.

The fake server answers (anything else gets a 404):

```text
GET /api/metrics -> 200 [{"name": "Water", "kind": "count", "color": "#338ced", "position": 0}, {"name": "Steps", "kind": "count", "color": "#e0a030", "position": 1}, {"name": "Sleep", "kind": "number", "color": "#9b6dff", "position": 2}]
DELETE /api/metrics/Water -> 200 {"deleted": "Water"}
```

Steps, and what each check found:

```text
mount src/App.vue
click .metric-item:first-child .delete
text .modal h2   ->   "Delete Water?"
click .confirm-delete
requests   ->   ["GET /api/metrics", "DELETE /api/metrics/Water"]
texts .metric-name   ->   ["Steps", "Sleep"]
count .modal   ->   0
```

## Edge cases

### Renaming to the same name in other capitals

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
PATCH /api/metrics/Water
X-Kiro: 1

{"name": "WATER"}
```

Answer 2:

```text
200

{"name": "WATER", "kind": "count", "color": "#338ced", "position": 0}
```

Request 3:

```http
GET /api/metrics
```

Answer 3:

```text
200

[{"name": "WATER", "kind": "count", "color": "#338ced", "position": 0}]
```

### Renaming

Mounted with the router from `src/router.js`, starting at `/metrics`; with a fresh Pinia; with the clock at 2026-12-07T09:00:00.

The fake server answers (anything else gets a 404):

```text
GET /api/metrics -> 200 [{"name": "Water", "kind": "count", "color": "#338ced", "position": 0}, {"name": "Steps", "kind": "count", "color": "#e0a030", "position": 1}, {"name": "Sleep", "kind": "number", "color": "#9b6dff", "position": 2}]
PATCH /api/metrics/Steps -> 200 {"name": "Walking", "kind": "count", "color": "#e0a030", "position": 1}
```

Steps, and what each check found:

```text
mount src/App.vue
click .metric-item:nth-child(2) .rename
fill .rename-input Walking
click .save
requests   ->   ["GET /api/metrics", "PATCH /api/metrics/Steps {\"name\":\"Walking\"}"]
texts .metric-name   ->   ["Water", "Walking", "Sleep"]
count .rename-input   ->   0
```

### Changing my mind

Mounted with the router from `src/router.js`, starting at `/metrics`; with a fresh Pinia; with the clock at 2026-12-07T09:00:00.

The fake server answers (anything else gets a 404):

```text
GET /api/metrics -> 200 [{"name": "Water", "kind": "count", "color": "#338ced", "position": 0}, {"name": "Steps", "kind": "count", "color": "#e0a030", "position": 1}, {"name": "Sleep", "kind": "number", "color": "#9b6dff", "position": 2}]
```

Steps, and what each check found:

```text
mount src/App.vue
click .metric-item:first-child .delete
click .cancel
requests   ->   ["GET /api/metrics"]
count .metric-item   ->   3
```

## Invalid input

### An order that leaves one out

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
POST /api/metrics
X-Kiro: 1

{"name": "Sleep", "kind": "number"}
```

Answer 3:

```text
201

{"name": "Sleep", "kind": "number", "color": "#338ced", "position": 2}
```

Request 4:

```http
POST /api/metrics/order
X-Kiro: 1

{"names": ["Sleep", "Water"]}
```

Answer 4:

```text
400

{"error": "names must list every metric exactly once"}
```

Request 5:

```http
POST /api/metrics/order
X-Kiro: 1

{"names": ["Sleep", "Water", "Water"]}
```

Answer 5:

```text
400

{"error": "names must list every metric exactly once"}
```

Request 6:

```http
GET /api/metrics
```

Answer 6:

```text
200

[{"name": "Water", "kind": "count", "color": "#338ced", "position": 0}, {"name": "Steps", "kind": "count", "color": "#338ced", "position": 1}, {"name": "Sleep", "kind": "number", "color": "#338ced", "position": 2}]
```

### Renaming onto another metric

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
PATCH /api/metrics/Steps
X-Kiro: 1

{"name": "water"}
```

Answer 3:

```text
400

{"error": "there's already a metric called water"}
```

Request 4:

```http
PATCH /api/metrics/Steps
X-Kiro: 1

{"kind": "number"}
```

Answer 4:

```text
400

{"error": "only name and color can change"}
```

### A metric that isn't there

Request 1:

```http
PATCH /api/metrics/Nope
X-Kiro: 1

{"color": "#000000"}
```

Answer 1:

```text
404

{"error": "no metric called 'Nope'"}
```

Request 2:

```http
DELETE /api/metrics/Nope
X-Kiro: 1
```

Answer 2:

```text
404

{"error": "no metric called 'Nope'"}
```

### The server says no

Mounted with the router from `src/router.js`, starting at `/metrics`; with a fresh Pinia; with the clock at 2026-12-07T09:00:00.

The fake server answers (anything else gets a 404):

```text
GET /api/metrics -> 200 [{"name": "Water", "kind": "count", "color": "#338ced", "position": 0}, {"name": "Steps", "kind": "count", "color": "#e0a030", "position": 1}, {"name": "Sleep", "kind": "number", "color": "#9b6dff", "position": 2}]
POST /api/metrics -> 400 {"error": "there's already a metric called Water"}
```

Steps, and what each check found:

```text
mount src/App.vue
fill #new-name Water
click .add
text .error   ->   "there's already a metric called Water"
count .metric-item   ->   3
value #new-name   ->   "Water"
```
