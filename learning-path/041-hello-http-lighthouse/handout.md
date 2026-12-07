# 041 · Hello HTTP Lighthouse

**Unit 5: The web backend** · Assignment 41 of 100 · Type: **Build** · Time: about 45 minutes

## Mission

Light the lighthouse! Write a tiny **web server** that serves the
lighthouse's web page to your own browser, plus a couple of plain-text
answers: is the beam on, and who's the keeper on duty? Then open
`http://localhost:8041` and see your page.

## What you'll learn

- How a browser and a server talk: **HTTP requests** and **responses**.
- **Methods** (GET), **paths**, **status codes** (200, 404) and
  **headers** (`Content-Type`, `Content-Length`).
- Python's built-in `http.server`: `BaseHTTPRequestHandler` and `do_GET`.

## Why it matters

Kiro *is* a web server. `python3 server.py` starts Python's own
`ThreadingHTTPServer`, and the `Handler` class in `backend/api.py` answers
every request: its `do_GET` sends the files in `web/` to your browser, and
its `send()` method is very close to the one you'll write today.

## The concept

When you open a web address, your browser (the **client**) sends a
**request** to a **server**, and the server sends back a **response**.
Both are just text with a fixed shape:

```http
GET /menu HTTP/1.1                  <- method, path, version
Host: localhost:8000                <- headers: "Name: value" lines
                                    <- a blank line ends the headers
```

```http
HTTP/1.1 200 OK                     <- status code and reason
Content-Type: text/plain; charset=utf-8
Content-Length: 13

Soup, Salad.                        <- the body: the actual content
```

- The **method** says what the client wants: `GET` means "please send me".
- The **path** says which thing: `/menu`.
- The **status code** says how it went: `200` OK, `404` Not Found, `501`
  Not Implemented.
- **Headers** describe the body: `Content-Type` says what kind of thing it
  is (`text/html` for a page, `text/css`, `text/plain`) and
  `Content-Length` how many bytes it has.

Python's `http.server` does the talking. You write a class whose `do_GET`
method runs for every GET request. `self.path` is the path that was asked
for:

```python
from http.server import BaseHTTPRequestHandler, HTTPServer

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        body = f"You asked for {self.path}\n".encode("utf-8")   # text -> bytes
        self.send_response(200)                                 # the status line
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()                                      # the blank line
        self.wfile.write(body)                                  # the body

HTTPServer(("127.0.0.1", 8000), Handler).serve_forever()
```

`127.0.0.1` (also called `localhost`) means "this computer only". `8000` is
the **port**: a numbered door on your computer; each running server uses its
own. A class with no `do_POST` answers POST requests with `501`.

A path can end in a **query string** after a `?` (`/beam?visit=1`). It's
not part of the page's name, so cut it off with `self.path.split("?")[0]`.

## Your tasks

Finish `starter/lighthouse.py`:

1. Write `send(self, status, body, content_type)`: send one complete answer
   (status, `Content-Type`, `Content-Length`, then the body as UTF-8 bytes).
2. Write `do_GET` so that (ignoring any `?...`):

   | Path | Status | Content-Type | Body |
   |------|--------|--------------|------|
   | `/` or `/index.html` | 200 | `text/html; charset=utf-8` | the file `index.html` |
   | `/style.css` | 200 | `text/css; charset=utf-8` | the file `style.css` |
   | `/beam` | 200 | `text/plain; charset=utf-8` | `The light is on.` and a newline |
   | `/keeper` | 200 | `text/plain; charset=utf-8` | `Keeper on duty: Morag` and a newline |
   | anything else | 404 | `text/plain; charset=utf-8` | `No ship here.` and a newline |

3. Run `python3 lighthouse.py` and open `http://localhost:8041` in your
   browser. Stop the server with Ctrl+C.

## Done when

All 11 cases in `examples/EXAMPLES.md` pass. Each case starts your server,
sends real requests and compares the answers. Three of them:

| Request | Answer |
|---------|--------|
| `GET /beam` | `200 text/plain`, `The light is on.` |
| `GET /beam/` | `404 text/plain`, `No ship here.` |
| `POST /` | `501` (you didn't write `do_POST`, and that's right) |

```bash
python3 -m unittest discover -s tests -v
```

## Stretch goal

Make `/keeper` read the keeper's name from a file `keeper.txt`, so you can
change it without restarting the server.

## Reflect

- What does your browser do with the same text when `Content-Type` is
  `text/plain` instead of `text/html`? Try it!
- Why does the server need to say `Content-Length`?

## Hints

<details><summary>Hint 1</summary>

`send` is the five lines in the worked example, with `status`,
`content_type` and `body.encode("utf-8")` in the right places.

</details>

<details><summary>Hint 2</summary>

Read the page with `(HERE / "index.html").read_text(encoding="utf-8")`.
`HERE` is the folder `lighthouse.py` lives in, so it works from anywhere.

</details>

<details><summary>Hint 3</summary>

```python
path = self.path.split("?")[0]
if path == "/" or path == "/index.html":
    ...
elif path == "/beam":
    self.send(200, "The light is on.\n", TEXT)
```

</details>
