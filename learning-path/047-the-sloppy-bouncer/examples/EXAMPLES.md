# Examples: 047 The Sloppy Bouncer

Most cases call the `clean_` functions directly. The `POST /api/guests` cases start your server and send real requests (see assignment 41).

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

| Case | Call | Result |
|------|------|--------|
| A tidy name | `clean_name('  Ada Lovelace ')` | `'Ada Lovelace'` |
| A real birthday | `clean_date('2001-12-07')` | `'2001-12-07'` |
| A colour in capitals | `clean_color('#FFaa00')` | `'#ffaa00'` |

### Admitting a guest

Request 1:

```http
POST /api/guests

{"name": " Grace ", "birthday": "1990-06-15", "wristband": "#00FF7F"}
```

Answer 1:

```text
201 application/json

{"name": "Grace", "birthday": "1990-06-15", "wristband": "#00ff7f"}
```

Request 2:

```http
GET /api/guests
```

Answer 2:

```text
200 application/json

[{"name": "Grace", "birthday": "1990-06-15", "wristband": "#00ff7f"}]
```

## Edge cases

| Case | Call | Result |
|------|------|--------|
| A leap day | `clean_date('2024-02-29')` | `'2024-02-29'` |
| Exactly 30 characters | `clean_name('Abcdefghijklmnopqrstuvwxyzabcd')` | `'Abcdefghijklmnopqrstuvwxyzabcd'` |
| Not a leap year | `clean_date('2025-02-29')` | raises `ValueError` |

## Invalid input

| Case | Call | Result |
|------|------|--------|
| Only spaces | `clean_name('   ')` | raises `ValueError` |
| Impossible dates | `clean_date('2026-02-30')` | raises `ValueError` |
| Letters past F | `clean_color('#GGGGGG')` | raises `ValueError` |
| Punctuation | `clean_color('#[]^_^]')` | raises `ValueError` |
| Not text at all | `clean_date(20011207)` | raises `ValueError` |

### Admitting a blank name

Request 1:

```http
POST /api/guests

{"name": "   ", "birthday": "1990-06-15", "wristband": "#00ff7f"}
```

Answer 1:

```text
400 application/json

{"error": "a name is 1-30 characters"}
```

Request 2:

```http
GET /api/guests
```

Answer 2:

```text
200 application/json

[]
```

### Admitting a bad wristband

Request 1:

```http
POST /api/guests

{"name": "Zed", "birthday": "1990-13-01", "wristband": "#00ff7f"}
```

Answer 1:

```text
400 application/json

{"error": "a birthday looks like 2001-12-07"}
```

Request 2:

```http
POST /api/guests

{"name": "Zed", "birthday": "1990-12-01", "wristband": "#ZZZZZZ"}
```

Answer 2:

```text
400 application/json

{"error": "a colour looks like #ff8800"}
```

Request 3:

```http
GET /api/guests
```

Answer 3:

```text
200 application/json

[]
```
