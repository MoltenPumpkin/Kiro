# Examples: 042 JSON Postal Service

Each case starts your server and sends real requests (see assignment 41). JSON bodies are shown decoded.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

### All stamps still work

Request 1:

```http
GET /api/stamps
```

Answer 1:

```text
200 application/json
```

Request 2:

```http
GET /api/stamps/oldest
```

Answer 2:

```text
200 application/json

{"id": 1, "name": "Penny Black", "country": "UK", "year": 1840, "pence": 100}
```

### Count

Request 1:

```http
GET /api/stamps/count
```

Answer 1:

```text
200 application/json

{"count": 6}
```

### Total value

Request 1:

```http
GET /api/stamps/total
```

Answer 1:

```text
200 application/json

{"pence": 1625}
```

### One stamp

Request 1:

```http
GET /api/stamps/3
```

Answer 1:

```text
200 application/json

{"id": 3, "name": "Blue Mauritius", "country": "Mauritius", "year": 1847, "pence": 900}
```

Request 2:

```http
GET /api/stamps/6
```

Answer 2:

```text
200 application/json

{"id": 6, "name": "Basel Dove", "country": "Switzerland", "year": 1845, "pence": 120}
```

### Countries

Request 1:

```http
GET /api/countries
```

Answer 1:

```text
200 application/json

["France", "Mauritius", "Switzerland", "UK", "USA"]
```

## Edge cases

### A stamp that doesn't exist

Request 1:

```http
GET /api/stamps/9
```

Answer 1:

```text
404 application/json

{"error": "no stamp 9"}
```

Request 2:

```http
GET /api/stamps/0
```

Answer 2:

```text
404 application/json

{"error": "no stamp 0"}
```

### A query string is ignored

Request 1:

```http
GET /api/stamps/count?fresh=1
```

Answer 1:

```text
200 application/json

{"count": 6}
```

### A leading zero

Request 1:

```http
GET /api/stamps/002
```

Answer 1:

```text
200 application/json

{"id": 2, "name": "Inverted Jenny", "country": "USA", "year": 1918, "pence": 450}
```

## Invalid input

### Not a number

Request 1:

```http
GET /api/stamps/abc
```

Answer 1:

```text
404 application/json

{"error": "nothing at /api/stamps/abc"}
```

Request 2:

```http
GET /api/stamps/-1
```

Answer 2:

```text
404 application/json

{"error": "nothing at /api/stamps/-1"}
```

### An empty id

Request 1:

```http
GET /api/stamps/
```

Answer 1:

```text
404 application/json

{"error": "nothing at /api/stamps/"}
```

### Nothing there

Request 1:

```http
GET /api/parcels
```

Answer 1:

```text
404 application/json

{"error": "nothing at /api/parcels"}
```
