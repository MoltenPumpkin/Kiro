# Examples: 050 Boss: The Kiro API

Each case starts your server in an empty folder (so a fresh `mini_kiro.db`) and sends real requests (see assignment 41). Requests that change something carry `X-Kiro: 1` unless the case is about leaving it out. Values come back as decimals (`1.0`) because the storage layer keeps them as REAL.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

### Create and list metrics

Request 1:

```http
POST /api/metrics
X-Kiro: 1

{"name": "Water"}
```

Answer 1:

```text
201 application/json

{"name": "Water", "kind": "count", "aggregate": "sum"}
```

Request 2:

```http
POST /api/metrics
X-Kiro: 1

{"name": "Weight", "kind": "number", "aggregate": "last"}
```

Answer 2:

```text
201 application/json

{"name": "Weight", "kind": "number", "aggregate": "last"}
```

Request 3:

```http
GET /api/metrics
```

Answer 3:

```text
200 application/json

[{"name": "Water", "kind": "count", "aggregate": "sum"}, {"name": "Weight", "kind": "number", "aggregate": "last"}]
```

### Quick logging and the day's value

Request 1:

```http
POST /api/metrics
X-Kiro: 1

{"name": "Water"}
```

Answer 1:

```text
201
```

Request 2:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 1}
```

Answer 2:

```text
200 application/json

{"value": 1.0, "entries": 1}
```

Request 3:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 2}
```

Answer 3:

```text
200 application/json

{"value": 3.0, "entries": 1}
```

Request 4:

```http
GET /api/day?metric=Water&date=2026-12-07
```

Answer 4:

```text
200 application/json

{"value": 3.0, "entries": 1}
```

### Entries, filtered and paged

Request 1:

```http
POST /api/metrics
X-Kiro: 1

{"name": "Water"}
```

Answer 1:

```text
201
```

Request 2:

```http
POST /api/entries
X-Kiro: 1

{"metric": "Water", "date": "2026-12-05", "value": 3}
```

Answer 2:

```text
201 application/json

{"id": 1}
```

Request 3:

```http
POST /api/entries
X-Kiro: 1

{"metric": "Water", "date": "2026-12-06", "value": 2, "time": "08:15"}
```

Answer 3:

```text
201 application/json

{"id": 2}
```

Request 4:

```http
POST /api/entries
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "value": 4}
```

Answer 4:

```text
201 application/json

{"id": 3}
```

Request 5:

```http
GET /api/entries?metric=Water&per_page=2
```

Answer 5:

```text
200 application/json

[{"id": 3, "metric": "Water", "date": "2026-12-07", "time": "", "value": 4.0}, {"id": 2, "metric": "Water", "date": "2026-12-06", "time": "08:15", "value": 2.0}]
```

Request 6:

```http
GET /api/entries?per_page=2&page=2
```

Answer 6:

```text
200 application/json

[{"id": 1, "metric": "Water", "date": "2026-12-05", "time": "", "value": 3.0}]
```

Request 7:

```http
GET /api/entries?start=2026-12-06&end=2026-12-06
```

Answer 7:

```text
200 application/json

[{"id": 2, "metric": "Water", "date": "2026-12-06", "time": "08:15", "value": 2.0}]
```

### Delete an entry

Request 1:

```http
POST /api/metrics
X-Kiro: 1

{"name": "Water"}
```

Answer 1:

```text
201
```

Request 2:

```http
POST /api/entries
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "value": 3}
```

Answer 2:

```text
201 application/json

{"id": 1}
```

Request 3:

```http
DELETE /api/entries/1
X-Kiro: 1
```

Answer 3:

```text
200 application/json

{"deleted": 1}
```

Request 4:

```http
DELETE /api/entries/1
X-Kiro: 1
```

Answer 4:

```text
404 application/json

{"error": "no entry 1"}
```

### Set, then set to null

Request 1:

```http
POST /api/metrics
X-Kiro: 1

{"name": "Weight", "kind": "number", "aggregate": "last"}
```

Answer 1:

```text
201
```

Request 2:

```http
POST /api/log
X-Kiro: 1

{"metric": "Weight", "date": "2026-12-07", "mode": "set", "value": 80.5}
```

Answer 2:

```text
200 application/json

{"value": 80.5, "entries": 1}
```

Request 3:

```http
POST /api/log
X-Kiro: 1

{"metric": "Weight", "date": "2026-12-07", "mode": "set", "value": null}
```

Answer 3:

```text
200 application/json

{"value": null, "entries": 0}
```

## Edge cases

### An empty database

Request 1:

```http
GET /api/metrics
```

Answer 1:

```text
200 application/json

[]
```

Request 2:

```http
GET /api/entries
```

Answer 2:

```text
200 application/json

[]
```

### Other ways to say localhost

Request 1:

```http
GET /api/metrics
Host: localhost:8050
```

Answer 1:

```text
200
```

Request 2:

```http
GET /api/metrics
Host: [::1]:8050
```

Answer 2:

```text
200
```

### A leap day and a time

Request 1:

```http
POST /api/metrics
X-Kiro: 1

{"name": "Mood", "kind": "number", "aggregate": "avg"}
```

Answer 1:

```text
201
```

Request 2:

```http
POST /api/entries
X-Kiro: 1

{"metric": "Mood", "date": "2024-02-29", "value": 7, "time": "21:00"}
```

Answer 2:

```text
201 application/json

{"id": 1}
```

Request 3:

```http
GET /api/entries
```

Answer 3:

```text
200 application/json

[{"id": 1, "metric": "Mood", "date": "2024-02-29", "time": "21:00", "value": 7.0}]
```

## Invalid input

### The locks

Request 1:

```http
GET /api/metrics
Host: evil.example
```

Answer 1:

```text
403 application/json

{"error": "this server only answers on localhost"}
```

Request 2:

```http
POST /api/metrics

{"name": "Water"}
```

Answer 2:

```text
403 application/json

{"error": "missing X-Kiro header"}
```

Request 3:

```http
GET /api/metrics
```

Answer 3:

```text
200 application/json

[]
```

### Bad dates, times and values

Request 1:

```http
POST /api/metrics
X-Kiro: 1

{"name": "Water"}
```

Answer 1:

```text
201
```

Request 2:

```http
POST /api/entries
X-Kiro: 1

{"metric": "Water", "date": "2026-02-30", "value": 1}
```

Answer 2:

```text
400 application/json

{"error": "date must be a date like 2026-12-07"}
```

Request 3:

```http
POST /api/entries
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "value": 1, "time": "7:5"}
```

Answer 3:

```text
400 application/json

{"error": "time must look like 07:30"}
```

Request 4:

```http
POST /api/entries
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "value": "1"}
```

Answer 4:

```text
400 application/json

{"error": "value must be a number"}
```

Request 5:

```http
POST /api/entries
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "value": true}
```

Answer 5:

```text
400 application/json

{"error": "value must be a number"}
```

### Unknown metrics

Request 1:

```http
POST /api/log
X-Kiro: 1

{"metric": "Nope", "date": "2026-12-07", "mode": "add", "value": 1}
```

Answer 1:

```text
404 application/json

{"error": "no metric called 'Nope'"}
```

Request 2:

```http
GET /api/day?metric=Nope&date=2026-12-07
```

Answer 2:

```text
404 application/json

{"error": "no metric called 'Nope'"}
```

### Bad metrics and modes

Request 1:

```http
POST /api/metrics
X-Kiro: 1

{"name": "Water", "kind": "liquid"}
```

Answer 1:

```text
400 application/json

{"error": "kind must be one of ('count', 'number', 'boolean')"}
```

Request 2:

```http
POST /api/metrics
X-Kiro: 1

{"name": 7}
```

Answer 2:

```text
400 application/json

{"error": "metric must be a name"}
```

Request 3:

```http
POST /api/metrics
X-Kiro: 1

{"name": "Water"}
```

Answer 3:

```text
201
```

Request 4:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "mode": "double", "value": 1}
```

Answer 4:

```text
400 application/json

{"error": "mode must be 'add' or 'set'"}
```

### Bad requests

Request 1:

```http
POST /api/metrics
X-Kiro: 1

name=Water
```

Answer 1:

```text
400 application/json

{"error": "the body must be JSON"}
```

Request 2:

```http
GET /api/entries?page=abc
```

Answer 2:

```text
400 application/json

{"error": "page must be a whole number"}
```

Request 3:

```http
GET /api/entries?page=0
```

Answer 3:

```text
400 application/json

{"error": "page and per_page start at 1"}
```

Request 4:

```http
PUT /api/metrics
X-Kiro: 1
```

Answer 4:

```text
405 application/json

{"error": "method not allowed"}
```

Request 5:

```http
GET /api/nothing
```

Answer 5:

```text
404 application/json

{"error": "nothing at /api/nothing"}
```
