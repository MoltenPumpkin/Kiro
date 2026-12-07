# 097 · mini-Kiro Shields Up

**Unit 10: Rebuild mini-Kiro, then level it up** · Assignment 97 of 100 · Type: **Extend** · Time: about 100 minutes

## Mission

mini-Kiro already refuses strangers (only `localhost`, only with
`X-Kiro: 1`). Now raise the rest of the shields. Every answer tells the
browser how to protect the page (**security headers**), a request that
claims a giant body is turned away before it's read (**413**), and a
runaway script that hammers the API with changes gets told to slow down
(**429**). Then write the tests that prove each shield is up.

## What you'll learn

- Security headers: `Content-Security-Policy`, `X-Content-Type-Options`,
  `X-Frame-Options`, `Referrer-Policy`, `Cache-Control`.
- Refusing a request *before* reading its body: `Content-Length` and 413.
- Rate limiting with a **sliding window**, 429 and `Retry-After`.
- Making code testable by passing in the clock.
- Thread safety: a `threading.Lock` around shared state.

## Why it matters

Kiro's `backend/api.py` already has two of these shields: it only answers
requests for `localhost` (`ALLOWED_HOSTS`) and only accepts changes that
carry `X-Kiro: 1`. It caps request bodies too, but at 300 MB
(`MAX_BODY`), because it takes big imports. It sends no security headers
and has no rate limit: those you add to mini-Kiro. Even an app that only
runs on your laptop is open to any web page you visit (a page can send
requests to `localhost`). Each shield is cheap, and together they close
the easy doors.

## The concept

**Security headers** are instructions to the browser:

| Header | Says |
|--------|------|
| `Content-Security-Policy: default-src 'self'; ...` | only load scripts, styles and pictures from this server: an injected `<script src="https://evil...">` won't run |
| `frame-ancestors 'none'` (in the CSP) and `X-Frame-Options: DENY` | never show this page inside another site's frame (no "clickjacking") |
| `X-Content-Type-Options: nosniff` | trust my `Content-Type`; don't guess that some text is a script |
| `Referrer-Policy: no-referrer` | don't tell other sites which page a link came from |
| `Cache-Control: no-store` | don't keep copies of API answers |

**413 before reading.** `Content-Length` arrives with the headers. If it's
too big (or not a number), answer straight away and close the
connection: the body is never read, so it can't fill memory.

**A sliding window**, on a different app:

```python
# At most 5 messages a minute for each user of a chat app.
def may_send(user, now):
    times = recent[user]                        # a deque, oldest first
    while times and times[0] <= now - 60:       # forget anything older than the window
        times.popleft()
    if len(times) >= 5:
        return False
    times.append(now)
    return True
```

Passing `now` in (instead of calling `time.monotonic()` inside) lets a test
move time forward without waiting. `time.monotonic()` is right for
measuring gaps: unlike the wall clock, it never jumps back.

**Threads.** `ThreadingHTTPServer` answers requests in parallel, so two
threads can update `recent` at once. A `threading.Lock` (`with
self.lock:`) lets only one in at a time.

## Your tasks

Work in `starter/` (mini-Kiro after 96).

1. **`shields.py`** (new):
   - `MAX_BODY = 64 * 1024` and `SECURITY_HEADERS`, a dict with exactly
     the four headers in the examples (copy the CSP from them);
   - `check_length(text)`: `None` if fine (or no `Content-Length`);
     `(400, "Content-Length must be a whole number")`; or
     `(413, "request body too large (the limit is 65536 bytes)")`;
   - `class RateLimiter(limit, window, clock=time.monotonic)` with
     `wait(client)`: `0` and counts the request, or the whole seconds
     (rounded up, at least 1) until the oldest request leaves the window.
     Refused requests aren't counted. Use a lock.
2. **`server.py`**:
   - every answer (JSON and files) gets `SECURITY_HEADERS`; JSON answers
     also get `Cache-Control: no-store`;
   - `CHANGES = shields.RateLimiter(limit=30, window=10)`; every change
     (not `GET`) that passed the `X-Kiro` check is counted per client IP
     (`self.client_address[0]`). Over the limit: `429`,
     `{"error": "too many changes: try again in N s"}` and `Retry-After: N`;
   - then `check_length` on the `Content-Length` header (for every
     request), answering 400 or 413 if it says so;
   - after a 413 or 429, set `self.close_connection = True`.
3. **Tests in your project**: `tests/test_shields.py` with a fake clock
   (a class whose `__call__` returns `self.now`), and in
   `tests/test_server.py` tests for the headers, a 413 and a 429. Give
   each server test a fresh `RateLimiter` in `setUp`.
4. Build and try it: `npm run build`, run the server, open the app with
   the browser's console open: the CSP must not block anything. Your e2e
   tests from 95 should still pass.

## Done when

All 10 cases in `examples/EXAMPLES.md` pass and your own tests pass.
Three of the cases:

| Case | Result |
|------|--------|
| `GET /api/metrics` | `200` with `X-Content-Type-Options: nosniff` and `Cache-Control: no-store` |
| the 31st change in a row | `429`, `Retry-After: 10`, and Water stays at `29.0` |
| `Content-Length: 100000` | `413`, and no metric is made |

```bash
python3 -m unittest discover -s tests -v
```

## Stretch goal

Open DevTools on mini-Kiro, then remove `'self'` from the CSP's
`default-src` and reload: read the console's complaints and see what
stops working. Put it back. Then check your headers at a scanner-style
level: `curl -sI http://localhost:8100/`.

## Reflect

- A web page on another site can send requests to `localhost:8100`.
  Which shields stop it doing damage, and which only slow it down?
- Why count changes *after* the `X-Kiro` check rather than before?
- Your limit is per IP address. What goes wrong with that behind a proxy?

## Hints

<details><summary>Hint 1</summary>

`send_body` is the one place every answer goes through. Give it an extra
`headers=None` argument for things like `Retry-After`, and send
`SECURITY_HEADERS` there.

</details>

<details><summary>Hint 2</summary>

`collections.defaultdict(collections.deque)` gives each client an empty
deque the first time it's used. The wait is
`math.ceil(times[0] + window - now)`.

</details>

<details><summary>Hint 3</summary>

In the tests, send a header saying `Content-Length: 100000` with a tiny
body: `http.client` uses your header instead of measuring the body. The
server must answer without trying to read 100000 bytes, or the test hangs.

</details>
