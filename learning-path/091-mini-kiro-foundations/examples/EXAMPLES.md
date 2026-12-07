# Examples: 091 mini-Kiro Foundations

The API cases start `server.py` in an empty folder (a fresh `minikiro.db`) and send it requests; changes carry the `X-Kiro: 1` header. The page cases mount `App.vue` with your router at an address and a fake API, on 7 December 2026.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

### Creating and listing metrics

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

{"name": "Stretch", "kind": "boolean", "color": "#2E7D32"}
```

Answer 2:

```text
201

{"name": "Stretch", "kind": "boolean", "color": "#2e7d32", "position": 1}
```

Request 3:

```http
GET /api/metrics
```

Answer 3:

```text
200

[{"name": "Water", "kind": "count", "color": "#338ced", "position": 0}, {"name": "Stretch", "kind": "boolean", "color": "#2e7d32", "position": 1}]
```

### Counting glasses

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

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 1}
```

Answer 2:

```text
200

{"metric": "Water", "date": "2026-12-07", "value": 1.0}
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

{"metric": "Water", "date": "2026-12-07", "value": 3.0}
```

Request 4:

```http
GET /api/day?date=2026-12-07
```

Answer 4:

```text
200

[{"name": "Water", "kind": "count", "color": "#338ced", "position": 0, "value": 3.0}]
```

### Yes/no and numbers

Request 1:

```http
POST /api/metrics
X-Kiro: 1

{"name": "Stretch", "kind": "boolean"}
```

Answer 1:

```text
201

{"name": "Stretch", "kind": "boolean", "color": "#338ced", "position": 0}
```

Request 2:

```http
POST /api/metrics
X-Kiro: 1

{"name": "Weight", "kind": "number"}
```

Answer 2:

```text
201

{"name": "Weight", "kind": "number", "color": "#338ced", "position": 1}
```

Request 3:

```http
POST /api/log
X-Kiro: 1

{"metric": "Stretch", "date": "2026-12-07", "mode": "set", "value": 1}
```

Answer 3:

```text
200

{"metric": "Stretch", "date": "2026-12-07", "value": 1.0}
```

Request 4:

```http
POST /api/log
X-Kiro: 1

{"metric": "Weight", "date": "2026-12-07", "mode": "set", "value": 80.5}
```

Answer 4:

```text
200

{"metric": "Weight", "date": "2026-12-07", "value": 80.5}
```

Request 5:

```http
POST /api/log
X-Kiro: 1

{"metric": "Weight", "date": "2026-12-07", "mode": "set", "value": 80.1}
```

Answer 5:

```text
200

{"metric": "Weight", "date": "2026-12-07", "value": 80.1}
```

Request 6:

```http
GET /api/day?date=2026-12-07
```

Answer 6:

```text
200

[{"name": "Stretch", "kind": "boolean", "color": "#338ced", "position": 0, "value": 1.0}, {"name": "Weight", "kind": "number", "color": "#338ced", "position": 1, "value": 80.1}]
```

### The Today page

Mounted with the router from `src/router.js`, starting at `/`; with a fresh Pinia; with the clock at 2026-12-07T09:00:00.

The fake server answers (anything else gets a 404):

```text
GET /api/day?date=2026-12-07 -> 200 [{"name": "Water", "kind": "count", "color": "#338ced", "position": 0, "value": 3}, {"name": "Stretch", "kind": "boolean", "color": "#2e7d32", "position": 1, "value": 1}, {"name": "Weight", "kind": "number", "color": "#e0a030", "position": 2, "value": null}]
```

Steps, and what each check found:

```text
mount src/App.vue
text .date-title   ->   "Monday 7 December 2026"
texts .metric-row   ->   ["Water3", "StretchYes", "Weight–"]
count .message   ->   0
texts nav a   ->   ["Today"]
```

### Nothing yet

Mounted with the router from `src/router.js`, starting at `/`; with a fresh Pinia; with the clock at 2026-12-07T09:00:00.

The fake server answers (anything else gets a 404):

```text
GET /api/day?date=2026-12-07 -> 200 []
```

Steps, and what each check found:

```text
mount src/App.vue
text .message   ->   "No metrics yet."
count .metric-row   ->   0
requests   ->   ["GET /api/day?date=2026-12-07"]
```

## Edge cases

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

{"name": "Weight", "kind": "number"}
```

Answer 2:

```text
201

{"name": "Weight", "kind": "number", "color": "#338ced", "position": 1}
```

Request 3:

```http
GET /api/day?date=2026-01-01
```

Answer 3:

```text
200

[{"name": "Water", "kind": "count", "color": "#338ced", "position": 0, "value": null}, {"name": "Weight", "kind": "number", "color": "#338ced", "position": 1, "value": null}]
```

### Clearing a day

Request 1:

```http
POST /api/metrics
X-Kiro: 1

{"name": "Weight", "kind": "number"}
```

Answer 1:

```text
201

{"name": "Weight", "kind": "number", "color": "#338ced", "position": 0}
```

Request 2:

```http
POST /api/log
X-Kiro: 1

{"metric": "Weight", "date": "2026-12-07", "mode": "set", "value": 80}
```

Answer 2:

```text
200

{"metric": "Weight", "date": "2026-12-07", "value": 80.0}
```

Request 3:

```http
POST /api/log
X-Kiro: 1

{"metric": "Weight", "date": "2026-12-07", "mode": "set", "value": null}
```

Answer 3:

```text
200

{"metric": "Weight", "date": "2026-12-07", "value": null}
```

Request 4:

```http
GET /api/day?date=2026-12-07
```

Answer 4:

```text
200

[{"name": "Weight", "kind": "number", "color": "#338ced", "position": 0, "value": null}]
```

### Names differ only in capitals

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

{"name": "water", "kind": "count"}
```

Answer 2:

```text
400

{"error": "there's already a metric called water"}
```

### An unknown address

Mounted with the router from `src/router.js`, starting at `/settings/nope`; with a fresh Pinia; with the clock at 2026-12-07T09:00:00.

The fake server answers (anything else gets a 404):

```text
GET /api/day?date=2026-12-07 -> 200 []
```

Steps, and what each check found:

```text
mount src/App.vue
route   ->   "/"
text .date-title   ->   "Monday 7 December 2026"
```

## Invalid input

### Not a name

Request 1:

```http
POST /api/metrics
X-Kiro: 1

{"name": "  ", "kind": "count"}
```

Answer 1:

```text
400

{"error": "a metric name is 1-30 letters, digits, spaces, - or _"}
```

Request 2:

```http
POST /api/metrics
X-Kiro: 1

{"name": "Way too long a name for any metric at all", "kind": "count"}
```

Answer 2:

```text
400

{"error": "a metric name is 1-30 letters, digits, spaces, - or _"}
```

Request 3:

```http
POST /api/metrics
X-Kiro: 1

{"name": "Water", "kind": "colour"}
```

Answer 3:

```text
400

{"error": "kind must be count, number or boolean"}
```

### Logging to a metric that doesn't exist

Request 1:

```http
POST /api/log
X-Kiro: 1

{"metric": "Juggling", "date": "2026-12-07", "mode": "add", "value": 1}
```

Answer 1:

```text
404

{"error": "no metric called 'Juggling'"}
```

### Adding to a number

Request 1:

```http
POST /api/metrics
X-Kiro: 1

{"name": "Weight", "kind": "number"}
```

Answer 1:

```text
201

{"name": "Weight", "kind": "number", "color": "#338ced", "position": 0}
```

Request 2:

```http
POST /api/log
X-Kiro: 1

{"metric": "Weight", "date": "2026-12-07", "mode": "add", "value": 1}
```

Answer 2:

```text
400

{"error": "only counts can be added to; use mode set"}
```

Request 3:

```http
POST /api/log
X-Kiro: 1

{"metric": "Weight", "date": "2026-02-30", "mode": "set", "value": 1}
```

Answer 3:

```text
400

{"error": "date must be a real date like 2026-12-07"}
```

### Without the X-Kiro header

Request 1:

```http
POST /api/metrics

{"name": "Sneaky"}
```

Answer 1:

```text
403

{"error": "missing X-Kiro header"}
```

Request 2:

```http
GET /api/metrics
```

Answer 2:

```text
200

[]
```

### No built page yet

Request 1:

```http
GET /
```

Answer 1:

```text
404

{"error": "no dist/ yet: run npm run build"}
```

Request 2:

```http
GET /api/nothing
```

Answer 2:

```text
404

{"error": "nothing at /api/nothing"}
```

### The server is down

Mounted with the router from `src/router.js`, starting at `/`; with a fresh Pinia; with the clock at 2026-12-07T09:00:00.

The fake server answers (anything else gets a 404):

```text
GET /api/day?date=2026-12-07 -> 500 {"error": "server error"}
```

Steps, and what each check found:

```text
mount src/App.vue
text .error   ->   "server error"
count .metric-row   ->   0
```
