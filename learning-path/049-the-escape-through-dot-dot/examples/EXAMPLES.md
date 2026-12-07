# Examples: 049 The Escape Through Dot-Dot

Each case starts your server and sends real requests (see assignment 41). The folder holds `public/` (index.html, style.css, app.js, notes/today.txt, notes/my list.txt) and, next to it, `secret.txt`, which must never be sent. Paths are sent exactly as written: the test client doesn't tidy them up.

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
```

Request 2:

```http
GET /index.html
```

Answer 2:

```text
200 text/html
```

### Stylesheet and script

Request 1:

```http
GET /style.css
```

Answer 1:

```text
200 text/css

h1 { color: #7a3; }
```

Request 2:

```http
GET /app.js
```

Answer 2:

```text
200 text/javascript
```

### A text file

Request 1:

```http
GET /notes/today.txt
```

Answer 1:

```text
200 text/plain

Today: the button exhibit.
```

### A name with a space

Request 1:

```http
GET /notes/my%20list.txt
```

Answer 1:

```text
200 text/plain

1. Thimbles  2. Buttons  3. Bottle caps
```

## Edge cases

### A folder isn't a file

Request 1:

```http
GET /notes
```

Answer 1:

```text
404 text/plain

Not found
```

Request 2:

```http
GET /notes/
```

Answer 2:

```text
404 text/plain

Not found
```

### A query string

Request 1:

```http
GET /style.css?v=2
```

Answer 1:

```text
200 text/css
```

### A file that isn't there

Request 1:

```http
GET /logo.png
```

Answer 1:

```text
404 text/plain

Not found
```

## Invalid input

### Plain dots

Request 1:

```http
GET /../secret.txt
```

Answer 1:

```text
404 text/plain

Not found
```

### Encoded dots

Request 1:

```http
GET /%2e%2e/secret.txt
```

Answer 1:

```text
404 text/plain

Not found
```

### Encoded dots inside a folder

Request 1:

```http
GET /notes/%2e%2e/%2e%2e/secret.txt
```

Answer 1:

```text
404 text/plain

Not found
```

### Encoded capital dots

Request 1:

```http
GET /%2E%2E/files.py
```

Answer 1:

```text
404
```

### An encoded slash

Request 1:

```http
GET /%2e%2e%2fsecret.txt
```

Answer 1:

```text
404 text/plain

Not found
```
