# Examples: 096 mini-Kiro Log and Learn

This is a refactor: these cases pass before you start, and must still pass when you finish. The API cases start `server.py` in an empty folder (changes carry `X-Kiro: 1`); the others open databases with your `db.connect()` (see `tests/probe.py`).

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

| Case | Call | Result |
|------|------|--------|
| A database from before migrations (Made the way 91's `set_up()` made it, with no `user_version`.) | `old_database([['day', '2026-12-07'], ['list_metrics']])` | `[[{'name': 'Water', 'kind': 'count', 'color': '#338ced', 'position': 0, 'value': 2.0}, {'name': 'Sleep', 'kind': 'number', 'color': '#338ced', 'position': 1, 'value': 7.5}], [{'name': 'Water', 'kind': 'count', 'color': '#338ced', 'position': 0}, {'name': 'Sleep', 'kind': 'number', 'color': '#338ced', 'position': 1}]]` |

### Metrics and logging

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

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 2}
```

Answer 3:

```text
200

{"metric": "Water", "date": "2026-12-07", "value": 2.0, "before": null}
```

Request 4:

```http
POST /api/log
X-Kiro: 1

{"metric": "Sleep", "date": "2026-12-07", "mode": "set", "value": 7.5}
```

Answer 4:

```text
200

{"metric": "Sleep", "date": "2026-12-07", "value": 7.5, "before": null}
```

Request 5:

```http
GET /api/day?date=2026-12-07
```

Answer 5:

```text
200

[{"name": "Water", "kind": "count", "color": "#338ced", "position": 0, "value": 2.0}, {"name": "Sleep", "kind": "number", "color": "#338ced", "position": 1, "value": 7.5}]
```

### Renaming and reordering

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
PATCH /api/metrics/Water
X-Kiro: 1

{"name": "Glasses", "color": "#123abc"}
```

Answer 3:

```text
200

{"name": "Glasses", "kind": "count", "color": "#123abc", "position": 0}
```

Request 4:

```http
POST /api/metrics/order
X-Kiro: 1

{"names": ["Steps", "Glasses"]}
```

Answer 4:

```text
200

[{"name": "Steps", "kind": "count", "color": "#338ced", "position": 0}, {"name": "Glasses", "kind": "count", "color": "#123abc", "position": 1}]
```

### A year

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

{"metric": "Water", "date": "2026-01-01", "mode": "add", "value": 1}
```

Answer 2:

```text
200

{"metric": "Water", "date": "2026-01-01", "value": 1.0, "before": null}
```

Request 3:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-31", "mode": "add", "value": 3}
```

Answer 3:

```text
200

{"metric": "Water", "date": "2026-12-31", "value": 3.0, "before": null}
```

Request 4:

```http
GET /api/year?metric=Water&year=2026
```

Answer 4:

```text
200

{"metric": "Water", "year": 2026, "days": {"2026-01-01": 1.0, "2026-12-31": 3.0}}
```

## Edge cases

| Case | Call | Result |
|------|------|--------|
| Changing a database from before | `old_database([['log', 'Water', '2026-12-07', 'add', 1], ['create_metric', 'Reading', 'number'], ['update_metric', 'Sleep', {'name': 'Rest'}], ['day', '2026-12-07']])` | `[{'metric': 'Water', 'date': '2026-12-07', 'value': 3.0, 'before': 2.0}, {'name': 'Reading', 'kind': 'number', 'color': '#338ced', 'position': 2}, {'name': 'Rest', 'kind': 'number', 'color': '#338ced', 'position': 1}, [{'name': 'Water', 'kind': 'count', 'color': '#338ced', 'position': 0, 'value': 3.0}, {'name': 'Rest', 'kind': 'number', 'color': '#338ced', 'position': 1, 'value': 7.5}, {'name': 'Reading', 'kind': 'number', 'color': '#338ced', 'position': 2, 'value': None}]]` |
| Opening a database again and again | `new_database([['create_metric', 'Water'], ['log', 'Water', '2026-12-07', 'add', 1], ['log', 'Water', '2026-12-07', 'add', 1], ['list_metrics'], ['day', '2026-12-07']])` | `[{'name': 'Water', 'kind': 'count', 'color': '#338ced', 'position': 0}, {'metric': 'Water', 'date': '2026-12-07', 'value': 1.0, 'before': None}, {'metric': 'Water', 'date': '2026-12-07', 'value': 2.0, 'before': 1.0}, [{'name': 'Water', 'kind': 'count', 'color': '#338ced', 'position': 0}], [{'name': 'Water', 'kind': 'count', 'color': '#338ced', 'position': 0, 'value': 2.0}]]` |

### Deleting and clearing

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

{"metric": "Sleep", "date": "2026-12-07", "mode": "set", "value": 6}
```

Answer 3:

```text
200

{"metric": "Sleep", "date": "2026-12-07", "value": 6.0, "before": null}
```

Request 4:

```http
POST /api/log
X-Kiro: 1

{"metric": "Sleep", "date": "2026-12-07", "mode": "set", "value": null}
```

Answer 4:

```text
200

{"metric": "Sleep", "date": "2026-12-07", "value": null, "before": 6.0}
```

Request 5:

```http
DELETE /api/metrics/Water
X-Kiro: 1
```

Answer 5:

```text
200

{"deleted": "Water"}
```

Request 6:

```http
GET /api/day?date=2026-12-07
```

Answer 6:

```text
200

[{"name": "Sleep", "kind": "number", "color": "#338ced", "position": 1, "value": null}]
```

## Invalid input

### Bad input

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

Request 3:

```http
POST /api/metrics
X-Kiro: 1

{"name": "Mood", "kind": "colour"}
```

Answer 3:

```text
400

{"error": "kind must be count, number or boolean"}
```

Request 4:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-02-30", "mode": "add", "value": 1}
```

Answer 4:

```text
400

{"error": "date must be a real date like 2026-12-07"}
```

Request 5:

```http
GET /api/year?metric=Water&year=nineteen
```

Answer 5:

```text
400

{"error": "year must be a whole number"}
```

### Not allowed

Request 1:

```http
POST /api/metrics
X-Kiro: 0

{"name": "Water", "kind": "count"}
```

Answer 1:

```text
403

{"error": "missing X-Kiro header"}
```

Request 2:

```http
DELETE /api/day
X-Kiro: 1
```

Answer 2:

```text
405

{"error": "method not allowed"}
```

Request 3:

```http
GET /api/metrics
```

Answer 3:

```text
200

[]
```

### Things that aren't there

Request 1:

```http
GET /api/nothing
```

Answer 1:

```text
404

{"error": "nothing at /api/nothing"}
```

Request 2:

```http
GET /api/year?metric=Nope&year=2026
```

Answer 2:

```text
404

{"error": "no metric called 'Nope'"}
```

Request 3:

```http
PATCH /api/metrics/Nope
X-Kiro: 1

{"color": "#000000"}
```

Answer 3:

```text
404

{"error": "no metric called 'Nope'"}
```
