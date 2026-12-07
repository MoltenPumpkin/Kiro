# 048 · Locks on Localhost

**Unit 5: The web backend** · Assignment 48 of 100 · Type: **Extend** · Time: about 60 minutes

## Mission

The Secret Diary API works perfectly, for anyone, anywhere. It listens on
every network your computer is on, answers any website that asks, and
lets any web page you visit quietly add notes. Fit the **three locks** that
Kiro uses: only this computer, only addressed by its own name, and only
changes from a page that knows the secret handshake.

## What you'll learn

- **Binding**: `127.0.0.1` (this computer) versus `0.0.0.0` (every network).
- The `Host` header, and why checking it blocks **DNS rebinding**.
- **Cross-site requests (CSRF)**, and a custom header as a defence.
- Status `403 Forbidden`.

## Why it matters

Kiro runs on your computer with your personal data and no password, so it
leans on exactly these three locks. `server.py` binds to `127.0.0.1`.
`Handler.handle_any()` in `backend/api.py` refuses any `Host` not in
`ALLOWED_HOSTS` (with `host_name()`), and refuses any change that doesn't
carry `X-Kiro: 1`, a header Kiro's own page always sends
(`web/js/api.js`).

## The concept

**Lock 1: bind to localhost.** A server **binds** to an address. `0.0.0.0`
means "every network this computer is on": anyone on the same Wi-Fi can
connect. `127.0.0.1` means "only programs on this computer".

**Lock 2: check the `Host` header.** Every request says which name it was
sent to: `Host: localhost:8048`. In a **DNS rebinding** attack, a website
like `evil.example` tricks your browser into sending its requests to
`127.0.0.1`, which gets past lock 1. But the browser still writes
`Host: evil.example`, so a server that only answers `localhost`,
`127.0.0.1` and `[::1]` (the IPv6 way to say localhost) is safe. The port
isn't part of the name: `localhost:8048` → `localhost`, and IPv6 names
come in brackets: `[::1]:8048` → `[::1]`.

**Lock 3: require a custom header for changes.** Any web page you visit
can make your browser send a simple POST (a form, say) to
`http://localhost:8048`: that's **cross-site request forgery** (CSRF). But
browsers don't let a page on another site add a **custom header** like
`X-Kiro: 1` without the server's permission, which this server never gives.
So: every request that changes something (anything but GET) must carry
`X-Kiro: 1`, or gets `403 Forbidden`.

```python
if self.headers.get("X-Secret-Knock") != "tap-tap":
    return self.send_json(403, {"error": "who's there?"})
```

`403 Forbidden` means "I understood, and the answer is no".

## Your tasks

In `starter/vault.py`:

1. Make `ADDRESS` (used by `main()`) `"127.0.0.1"`.
2. Write `host_name(host)`: the name part of a `Host` header, in small
   letters: `"LocalHost:8048"` → `"localhost"`, `"[::1]:8048"` → `"[::1]"`,
   `"example.com"` → `"example.com"`.
3. In `answer()`, before routing: if the host name isn't in
   `ALLOWED_HOSTS`, send `403 {"error": "this server only answers on
   localhost"}`.
4. Then, for every method except GET: if `X-Kiro` isn't exactly `"1"`, send
   `403 {"error": "missing X-Kiro header"}`.

## Done when

All 13 cases in `examples/EXAMPLES.md` pass. Three of them:

| Request | Answer |
|---------|--------|
| `GET /api/notes` with `Host: evil.example` | `403`, the localhost error |
| `POST /api/notes` without `X-Kiro` | `403`, `{"error": "missing X-Kiro header"}` |
| `POST /api/notes` with `X-Kiro: 1` | `201`, the new note |

```bash
python3 -m unittest discover -s tests -v
```

## Stretch goal

Add a fourth lock: refuse request bodies bigger than 10 KB with
`413 Payload Too Large` before reading them (look at `MAX_BODY` in Kiro).

## Reflect

- Lock 1 alone seems enough. Explain to a friend why it isn't.
- Why are GET requests allowed without `X-Kiro`? What must a GET request
  never do, then?

## Hints

<details><summary>Hint 1</summary>

`host_name`: lowercase it first. If it starts with `[`, keep everything up
to and including `]`; otherwise keep everything before the first `:`.

</details>

<details><summary>Hint 2</summary>

```python
if host.startswith("["):
    return host.split("]")[0] + "]"
return host.split(":")[0]
```

</details>

<details><summary>Hint 3</summary>

At the top of `answer()`: `if host_name(self.headers.get("Host", "")) not
in ALLOWED_HOSTS:` and `if method != "GET" and self.headers.get("X-Kiro")
!= "1":`, each sending its 403 and returning.

</details>
