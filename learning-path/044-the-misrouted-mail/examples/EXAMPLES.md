# Examples: 044 The Misrouted Mail

Each case starts your server and sends real requests (see assignment 41). The server starts with 3 entries every time.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

### All entries

Request 1:

```http
GET /api/entries
```

Answer 1:

```text
200 application/json

[{"id": 1, "metric": "water", "value": 3}, {"id": 2, "metric": "steps", "value": 9000}, {"id": 3, "metric": "water", "value": 5}]
```

### One entry

Request 1:

```http
GET /api/entries/2
```

Answer 1:

```text
200 application/json

{"id": 2, "metric": "steps", "value": 9000}
```

### The latest entry

Request 1:

```http
GET /api/entries/latest
```

Answer 1:

```text
200 application/json

{"id": 3, "metric": "water", "value": 5}
```

### Delete an entry

Request 1:

```http
DELETE /api/entries/2
```

Answer 1:

```text
200 application/json

{"deleted": 2}
```

Request 2:

```http
GET /api/entries
```

Answer 2:

```text
200 application/json

[{"id": 1, "metric": "water", "value": 3}, {"id": 3, "metric": "water", "value": 5}]
```

### One metric's entries

Request 1:

```http
GET /api/metrics/water/entries
```

Answer 1:

```text
200 application/json

[{"id": 1, "metric": "water", "value": 3}, {"id": 3, "metric": "water", "value": 5}]
```

## Edge cases

### An entry that doesn't exist

Request 1:

```http
GET /api/entries/99
```

Answer 1:

```text
404 application/json

{"error": "no entry 99"}
```

Request 2:

```http
DELETE /api/entries/99
```

Answer 2:

```text
404 application/json

{"error": "no entry 99"}
```

### Look-alike paths

Request 1:

```http
GET /api/entries/
```

Answer 1:

```text
404 application/json

{"error": "nothing at /api/entries/"}
```

Request 2:

```http
GET /api/entriesXYZ
```

Answer 2:

```text
404 application/json

{"error": "nothing at /api/entriesXYZ"}
```

Request 3:

```http
GET /api/entries/2/extra
```

Answer 3:

```text
404 application/json

{"error": "nothing at /api/entries/2/extra"}
```

### Deleting twice

Request 1:

```http
DELETE /api/entries/3
```

Answer 1:

```text
200 application/json

{"deleted": 3}
```

Request 2:

```http
DELETE /api/entries/3
```

Answer 2:

```text
404 application/json

{"error": "no entry 3"}
```

## Invalid input

### The wrong method

Request 1:

```http
POST /api/entries
```

Answer 1:

```text
405 application/json

{"error": "method not allowed"}
```

Request 2:

```http
DELETE /api/entries/latest
```

Answer 2:

```text
405 application/json

{"error": "method not allowed"}
```

### An id that isn't a number

Request 1:

```http
GET /api/entries/two
```

Answer 1:

```text
404 application/json

{"error": "nothing at /api/entries/two"}
```

Request 2:

```http
DELETE /api/entries/two
```

Answer 2:

```text
404 application/json

{"error": "nothing at /api/entries/two"}
```

### Capitals in a metric name

Request 1:

```http
GET /api/metrics/WATER/entries
```

Answer 1:

```text
404 application/json

{"error": "nothing at /api/metrics/WATER/entries"}
```
