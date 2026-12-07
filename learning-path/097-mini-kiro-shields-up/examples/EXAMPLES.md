# Examples: 097 mini-Kiro Shields Up

The cases start `server.py` in an empty folder and send it requests (changes carry `X-Kiro: 1`). The limit on changes is 30 per 10 seconds; every case starts with a fresh count.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

### The API's shields

Request 1:

```http
GET /api/metrics
```

Answer 1:

```text
200
Content-Security-Policy: default-src 'self'; base-uri 'none'; object-src 'none'; form-action 'self'; frame-ancestors 'none'
X-Content-Type-Options: nosniff
X-Frame-Options: DENY
Referrer-Policy: no-referrer
Cache-Control: no-store

[]
```

### The page's shields

`dist/index.html` is a small page for this case.

File `dist/index.html` in the folder first:

```
<!doctype html><title>mini-Kiro</title><div id=app></div>
```

Request 1:

```http
GET /
```

Answer 1:

```text
200 text/html
Content-Security-Policy: default-src 'self'; base-uri 'none'; object-src 'none'; form-action 'self'; frame-ancestors 'none'
X-Content-Type-Options: nosniff
X-Frame-Options: DENY
Referrer-Policy: no-referrer
Cache-Control: None
```

Request 2:

```http
GET /insights
```

Answer 2:

```text
200
Content-Security-Policy: default-src 'self'; base-uri 'none'; object-src 'none'; form-action 'self'; frame-ancestors 'none'
```

### Errors are shielded too

Request 1:

```http
GET /api/nothing
```

Answer 1:

```text
404
Content-Security-Policy: default-src 'self'; base-uri 'none'; object-src 'none'; form-action 'self'; frame-ancestors 'none'
X-Content-Type-Options: nosniff
X-Frame-Options: DENY
Referrer-Policy: no-referrer

{"error": "nothing at /api/nothing"}
```

Request 2:

```http
POST /api/metrics
X-Kiro: 0

{"name": "Water"}
```

Answer 2:

```text
403
X-Frame-Options: DENY
```

### A busy day is fine

29 changes in a row: all allowed.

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
```

Request 5:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 1}
```

Answer 5:

```text
200
```

Request 6:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 1}
```

Answer 6:

```text
200
```

Request 7:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 1}
```

Answer 7:

```text
200
```

Request 8:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 1}
```

Answer 8:

```text
200
```

Request 9:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 1}
```

Answer 9:

```text
200
```

Request 10:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 1}
```

Answer 10:

```text
200
```

Request 11:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 1}
```

Answer 11:

```text
200
```

Request 12:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 1}
```

Answer 12:

```text
200
```

Request 13:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 1}
```

Answer 13:

```text
200
```

Request 14:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 1}
```

Answer 14:

```text
200
```

Request 15:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 1}
```

Answer 15:

```text
200
```

Request 16:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 1}
```

Answer 16:

```text
200
```

Request 17:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 1}
```

Answer 17:

```text
200
```

Request 18:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 1}
```

Answer 18:

```text
200
```

Request 19:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 1}
```

Answer 19:

```text
200
```

Request 20:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 1}
```

Answer 20:

```text
200
```

Request 21:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 1}
```

Answer 21:

```text
200
```

Request 22:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 1}
```

Answer 22:

```text
200
```

Request 23:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 1}
```

Answer 23:

```text
200
```

Request 24:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 1}
```

Answer 24:

```text
200
```

Request 25:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 1}
```

Answer 25:

```text
200
```

Request 26:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 1}
```

Answer 26:

```text
200
```

Request 27:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 1}
```

Answer 27:

```text
200
```

Request 28:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 1}
```

Answer 28:

```text
200
```

Request 29:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 1}
```

Answer 29:

```text
200
```

Request 30:

```http
GET /api/day?date=2026-12-07
```

Answer 30:

```text
200

[{"name": "Water", "kind": "count", "color": "#338ced", "position": 0, "value": 28.0}]
```

## Edge cases

### The 31st change waits

Changes 1 to 30 go ahead (the metric and 29 logs); the 31st is refused, and nothing changes.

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
```

Request 5:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 1}
```

Answer 5:

```text
200
```

Request 6:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 1}
```

Answer 6:

```text
200
```

Request 7:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 1}
```

Answer 7:

```text
200
```

Request 8:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 1}
```

Answer 8:

```text
200
```

Request 9:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 1}
```

Answer 9:

```text
200
```

Request 10:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 1}
```

Answer 10:

```text
200
```

Request 11:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 1}
```

Answer 11:

```text
200
```

Request 12:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 1}
```

Answer 12:

```text
200
```

Request 13:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 1}
```

Answer 13:

```text
200
```

Request 14:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 1}
```

Answer 14:

```text
200
```

Request 15:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 1}
```

Answer 15:

```text
200
```

Request 16:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 1}
```

Answer 16:

```text
200
```

Request 17:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 1}
```

Answer 17:

```text
200
```

Request 18:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 1}
```

Answer 18:

```text
200
```

Request 19:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 1}
```

Answer 19:

```text
200
```

Request 20:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 1}
```

Answer 20:

```text
200
```

Request 21:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 1}
```

Answer 21:

```text
200
```

Request 22:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 1}
```

Answer 22:

```text
200
```

Request 23:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 1}
```

Answer 23:

```text
200
```

Request 24:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 1}
```

Answer 24:

```text
200
```

Request 25:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 1}
```

Answer 25:

```text
200
```

Request 26:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 1}
```

Answer 26:

```text
200
```

Request 27:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 1}
```

Answer 27:

```text
200
```

Request 28:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 1}
```

Answer 28:

```text
200
```

Request 29:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 1}
```

Answer 29:

```text
200
```

Request 30:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 1}
```

Answer 30:

```text
200
```

Request 31:

```http
POST /api/log
X-Kiro: 1

{"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 1}
```

Answer 31:

```text
429
Retry-After: 10

{"error": "too many changes: try again in 10 s"}
```

Request 32:

```http
GET /api/day?date=2026-12-07
```

Answer 32:

```text
200

[{"name": "Water", "kind": "count", "color": "#338ced", "position": 0, "value": 29.0}]
```

### Reading is never limited

40 reads in a row.

Request 1:

```http
GET /api/metrics
```

Answer 1:

```text
200
```

Request 2:

```http
GET /api/metrics
```

Answer 2:

```text
200
```

Request 3:

```http
GET /api/metrics
```

Answer 3:

```text
200
```

Request 4:

```http
GET /api/metrics
```

Answer 4:

```text
200
```

Request 5:

```http
GET /api/metrics
```

Answer 5:

```text
200
```

Request 6:

```http
GET /api/metrics
```

Answer 6:

```text
200
```

Request 7:

```http
GET /api/metrics
```

Answer 7:

```text
200
```

Request 8:

```http
GET /api/metrics
```

Answer 8:

```text
200
```

Request 9:

```http
GET /api/metrics
```

Answer 9:

```text
200
```

Request 10:

```http
GET /api/metrics
```

Answer 10:

```text
200
```

Request 11:

```http
GET /api/metrics
```

Answer 11:

```text
200
```

Request 12:

```http
GET /api/metrics
```

Answer 12:

```text
200
```

Request 13:

```http
GET /api/metrics
```

Answer 13:

```text
200
```

Request 14:

```http
GET /api/metrics
```

Answer 14:

```text
200
```

Request 15:

```http
GET /api/metrics
```

Answer 15:

```text
200
```

Request 16:

```http
GET /api/metrics
```

Answer 16:

```text
200
```

Request 17:

```http
GET /api/metrics
```

Answer 17:

```text
200
```

Request 18:

```http
GET /api/metrics
```

Answer 18:

```text
200
```

Request 19:

```http
GET /api/metrics
```

Answer 19:

```text
200
```

Request 20:

```http
GET /api/metrics
```

Answer 20:

```text
200
```

Request 21:

```http
GET /api/metrics
```

Answer 21:

```text
200
```

Request 22:

```http
GET /api/metrics
```

Answer 22:

```text
200
```

Request 23:

```http
GET /api/metrics
```

Answer 23:

```text
200
```

Request 24:

```http
GET /api/metrics
```

Answer 24:

```text
200
```

Request 25:

```http
GET /api/metrics
```

Answer 25:

```text
200
```

Request 26:

```http
GET /api/metrics
```

Answer 26:

```text
200
```

Request 27:

```http
GET /api/metrics
```

Answer 27:

```text
200
```

Request 28:

```http
GET /api/metrics
```

Answer 28:

```text
200
```

Request 29:

```http
GET /api/metrics
```

Answer 29:

```text
200
```

Request 30:

```http
GET /api/metrics
```

Answer 30:

```text
200
```

Request 31:

```http
GET /api/metrics
```

Answer 31:

```text
200
```

Request 32:

```http
GET /api/metrics
```

Answer 32:

```text
200
```

Request 33:

```http
GET /api/metrics
```

Answer 33:

```text
200
```

Request 34:

```http
GET /api/metrics
```

Answer 34:

```text
200
```

Request 35:

```http
GET /api/metrics
```

Answer 35:

```text
200
```

Request 36:

```http
GET /api/metrics
```

Answer 36:

```text
200
```

Request 37:

```http
GET /api/metrics
```

Answer 37:

```text
200
```

Request 38:

```http
GET /api/metrics
```

Answer 38:

```text
200
```

Request 39:

```http
GET /api/metrics
```

Answer 39:

```text
200
```

Request 40:

```http
GET /api/metrics
```

Answer 40:

```text
200
```

### Refused changes aren't counted

35 changes without `X-Kiro: 1` are refused with 403 before the limit counts them.

Request 1:

```http
POST /api/metrics
X-Kiro: 0

{"name": "Water", "kind": "count"}
```

Answer 1:

```text
403
```

Request 2:

```http
POST /api/metrics
X-Kiro: 0

{"name": "Water", "kind": "count"}
```

Answer 2:

```text
403
```

Request 3:

```http
POST /api/metrics
X-Kiro: 0

{"name": "Water", "kind": "count"}
```

Answer 3:

```text
403
```

Request 4:

```http
POST /api/metrics
X-Kiro: 0

{"name": "Water", "kind": "count"}
```

Answer 4:

```text
403
```

Request 5:

```http
POST /api/metrics
X-Kiro: 0

{"name": "Water", "kind": "count"}
```

Answer 5:

```text
403
```

Request 6:

```http
POST /api/metrics
X-Kiro: 0

{"name": "Water", "kind": "count"}
```

Answer 6:

```text
403
```

Request 7:

```http
POST /api/metrics
X-Kiro: 0

{"name": "Water", "kind": "count"}
```

Answer 7:

```text
403
```

Request 8:

```http
POST /api/metrics
X-Kiro: 0

{"name": "Water", "kind": "count"}
```

Answer 8:

```text
403
```

Request 9:

```http
POST /api/metrics
X-Kiro: 0

{"name": "Water", "kind": "count"}
```

Answer 9:

```text
403
```

Request 10:

```http
POST /api/metrics
X-Kiro: 0

{"name": "Water", "kind": "count"}
```

Answer 10:

```text
403
```

Request 11:

```http
POST /api/metrics
X-Kiro: 0

{"name": "Water", "kind": "count"}
```

Answer 11:

```text
403
```

Request 12:

```http
POST /api/metrics
X-Kiro: 0

{"name": "Water", "kind": "count"}
```

Answer 12:

```text
403
```

Request 13:

```http
POST /api/metrics
X-Kiro: 0

{"name": "Water", "kind": "count"}
```

Answer 13:

```text
403
```

Request 14:

```http
POST /api/metrics
X-Kiro: 0

{"name": "Water", "kind": "count"}
```

Answer 14:

```text
403
```

Request 15:

```http
POST /api/metrics
X-Kiro: 0

{"name": "Water", "kind": "count"}
```

Answer 15:

```text
403
```

Request 16:

```http
POST /api/metrics
X-Kiro: 0

{"name": "Water", "kind": "count"}
```

Answer 16:

```text
403
```

Request 17:

```http
POST /api/metrics
X-Kiro: 0

{"name": "Water", "kind": "count"}
```

Answer 17:

```text
403
```

Request 18:

```http
POST /api/metrics
X-Kiro: 0

{"name": "Water", "kind": "count"}
```

Answer 18:

```text
403
```

Request 19:

```http
POST /api/metrics
X-Kiro: 0

{"name": "Water", "kind": "count"}
```

Answer 19:

```text
403
```

Request 20:

```http
POST /api/metrics
X-Kiro: 0

{"name": "Water", "kind": "count"}
```

Answer 20:

```text
403
```

Request 21:

```http
POST /api/metrics
X-Kiro: 0

{"name": "Water", "kind": "count"}
```

Answer 21:

```text
403
```

Request 22:

```http
POST /api/metrics
X-Kiro: 0

{"name": "Water", "kind": "count"}
```

Answer 22:

```text
403
```

Request 23:

```http
POST /api/metrics
X-Kiro: 0

{"name": "Water", "kind": "count"}
```

Answer 23:

```text
403
```

Request 24:

```http
POST /api/metrics
X-Kiro: 0

{"name": "Water", "kind": "count"}
```

Answer 24:

```text
403
```

Request 25:

```http
POST /api/metrics
X-Kiro: 0

{"name": "Water", "kind": "count"}
```

Answer 25:

```text
403
```

Request 26:

```http
POST /api/metrics
X-Kiro: 0

{"name": "Water", "kind": "count"}
```

Answer 26:

```text
403
```

Request 27:

```http
POST /api/metrics
X-Kiro: 0

{"name": "Water", "kind": "count"}
```

Answer 27:

```text
403
```

Request 28:

```http
POST /api/metrics
X-Kiro: 0

{"name": "Water", "kind": "count"}
```

Answer 28:

```text
403
```

Request 29:

```http
POST /api/metrics
X-Kiro: 0

{"name": "Water", "kind": "count"}
```

Answer 29:

```text
403
```

Request 30:

```http
POST /api/metrics
X-Kiro: 0

{"name": "Water", "kind": "count"}
```

Answer 30:

```text
403
```

Request 31:

```http
POST /api/metrics
X-Kiro: 0

{"name": "Water", "kind": "count"}
```

Answer 31:

```text
403
```

Request 32:

```http
POST /api/metrics
X-Kiro: 0

{"name": "Water", "kind": "count"}
```

Answer 32:

```text
403
```

Request 33:

```http
POST /api/metrics
X-Kiro: 0

{"name": "Water", "kind": "count"}
```

Answer 33:

```text
403
```

Request 34:

```http
POST /api/metrics
X-Kiro: 0

{"name": "Water", "kind": "count"}
```

Answer 34:

```text
403
```

Request 35:

```http
POST /api/metrics
X-Kiro: 0

{"name": "Water", "kind": "count"}
```

Answer 35:

```text
403
```

Request 36:

```http
POST /api/metrics
X-Kiro: 1

{"name": "Water", "kind": "count"}
```

Answer 36:

```text
201

{"name": "Water", "kind": "count", "color": "#338ced", "position": 0}
```

## Invalid input

### A body that's too big

The request says its body is 100000 bytes; the server refuses without reading it.

Request 1:

```http
POST /api/metrics
X-Kiro: 1
Content-Length: 100000

{}
```

Answer 1:

```text
413

{"error": "request body too large (the limit is 65536 bytes)"}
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

### A Content-Length that isn't a number

Request 1:

```http
POST /api/metrics
X-Kiro: 1
Content-Length: lots
```

Answer 1:

```text
400

{"error": "Content-Length must be a whole number"}
```

Request 2:

```http
POST /api/metrics
X-Kiro: 1
Content-Length: -1
```

Answer 2:

```text
400

{"error": "Content-Length must be a whole number"}
```

### A body that isn't JSON

Request 1:

```http
POST /api/metrics
X-Kiro: 1
Content-Type: application/json

name=Water
```

Answer 1:

```text
400

{"error": "the body must be JSON"}
```
