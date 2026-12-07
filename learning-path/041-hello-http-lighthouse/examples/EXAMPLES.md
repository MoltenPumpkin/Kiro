# Examples: 041 Hello HTTP Lighthouse

Each case starts your server (the `Handler` class in `lighthouse.py`) on a free port, sends the requests in order and records each answer: the status code, the Content-Type (without `; charset=utf-8`) and the body. Some cases only keep part of the answer.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

### The home page

Request 1:

```http
GET /
```

Answer 1:

```text
200 text/html

<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Gull Rock Lighthouse</title>
  <link rel="stylesheet" href="/style.css">
</head>
<body>
  <h1>Gull Rock Lighthouse</h1>
  <p>Shining since 1871. Ask the server: <a href="/beam">is the beam on?</a>
  or <a href="/keeper">who's on duty?</a></p>
</body>
</html>
```

### The page by name

Request 1:

```http
GET /index.html
```

Answer 1:

```text
200 text/html
```

### The stylesheet

Request 1:

```http
GET /style.css
```

Answer 1:

```text
200 text/css

body { font-family: sans-serif; background: #0b1d3a; color: #fdf6d8; padding: 2rem; }
a { color: #ffd34d; }
```

### The beam

Request 1:

```http
GET /beam
```

Answer 1:

```text
200 text/plain

The light is on.
```

### The keeper

Request 1:

```http
GET /keeper
```

Answer 1:

```text
200 text/plain

Keeper on duty: Morag
```

### Content-Length is right

Request 1:

```http
GET /beam
```

Answer 1:

```text
200
Content-Length: 17
```

Request 2:

```http
GET /nowhere
```

Answer 2:

```text
404
Content-Length: 14
```

## Edge cases

### A query string is ignored

Request 1:

```http
GET /?visit=1
```

Answer 1:

```text
200 text/html
```

Request 2:

```http
GET /beam?loud=yes
```

Answer 2:

```text
200 text/plain

The light is on.
```

### A trailing slash

Request 1:

```http
GET /beam/
```

Answer 1:

```text
404 text/plain

No ship here.
```

### Paths are case-sensitive

Request 1:

```http
GET /BEAM
```

Answer 1:

```text
404 text/plain

No ship here.
```

## Invalid input

### POST isn't supported

Request 1:

```http
POST /

hello
```

Answer 1:

```text
501
```

### Sneaking out of the folder

Request 1:

```http
GET /../lighthouse.py
```

Answer 1:

```text
404 text/plain

No ship here.
```

Request 2:

```http
GET /lighthouse.py
```

Answer 2:

```text
404 text/plain

No ship here.
```
