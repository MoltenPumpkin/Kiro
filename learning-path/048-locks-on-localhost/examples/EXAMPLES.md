# Examples: 048 Locks on Localhost

`host_name` cases call the function directly. The other cases start your server and send real requests (see assignment 41). Without a `Host` header in the request, the test client sends `Host: 127.0.0.1:<port>`, as a browser would.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

| Case | Call | Result |
|------|------|--------|
| A Host with a port | `host_name('localhost:8048')` | `'localhost'` |
| An IPv6 Host | `host_name('[::1]:8048')` | `'[::1]'` |

### Reading from this computer

Request 1:

```http
GET /api/notes
```

Answer 1:

```text
200 application/json

[{"id": 1, "text": "The spare key is under the gnome."}]
```

Request 2:

```http
GET /api/notes
Host: localhost:8048
```

Answer 2:

```text
200 application/json

[{"id": 1, "text": "The spare key is under the gnome."}]
```

Request 3:

```http
GET /api/notes
Host: [::1]:8048
```

Answer 3:

```text
200
```

### Adding a note with the header

Request 1:

```http
POST /api/notes
X-Kiro: 1

{"text": "Buy more gnomes"}
```

Answer 1:

```text
201 application/json

{"id": 2, "text": "Buy more gnomes"}
```

## Edge cases

| Case | Call | Result |
|------|------|--------|
| Capitals and no port | `host_name('LocalHost')` | `'localhost'` |
| A name that starts like localhost | `host_name('localhost.evil.example:8048')` | `'localhost.evil.example'` |

### A capitalised Host is still localhost

Request 1:

```http
GET /api/notes
Host: LOCALHOST:8048
```

Answer 1:

```text
200
```

### Reading doesn't need the header

Request 1:

```http
GET /api/notes
```

Answer 1:

```text
200
```

## Invalid input

### Another website's name

Request 1:

```http
GET /api/notes
Host: evil.example
```

Answer 1:

```text
403 application/json

{"error": "this server only answers on localhost"}
```

Request 2:

```http
GET /api/notes
Host: localhost.evil.example:8048
```

Answer 2:

```text
403 application/json

{"error": "this server only answers on localhost"}
```

### An empty Host

Request 1:

```http
GET /api/notes
Host: 
```

Answer 1:

```text
403 application/json

{"error": "this server only answers on localhost"}
```

### A change without the header

Request 1:

```http
POST /api/notes

{"text": "sneaky"}
```

Answer 1:

```text
403 application/json

{"error": "missing X-Kiro header"}
```

Request 2:

```http
GET /api/notes
```

Answer 2:

```text
200 application/json

[{"id": 1, "text": "The spare key is under the gnome."}]
```

### The wrong header value

Request 1:

```http
POST /api/notes
X-Kiro: yes

{"text": "sneaky"}
```

Answer 1:

```text
403 application/json

{"error": "missing X-Kiro header"}
```

### The right header but the wrong Host

Request 1:

```http
POST /api/notes
X-Kiro: 1
Host: evil.example

{"text": "sneaky"}
```

Answer 1:

```text
403 application/json

{"error": "this server only answers on localhost"}
```
