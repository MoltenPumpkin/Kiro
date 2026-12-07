# Bugs in 086 OAuth Key Cutter

There were **4** bugs.

## Bug 1: the authorize URL isn't encoded

- **Where:** `keycutter.py`, `authorize_url()`: the query string is glued
  together with an f-string.
- **What happened:** a `redirect_uri` like
  `http://localhost:8086/callback?from=import` contains `?` and `=`, and
  `&` in a value would be worse. Lockbox read `redirect_uri` as
  `http://localhost:8086/callback?from` and got an extra parameter, so the
  redirect address didn't match and connecting failed. A state or ID with
  a space or `&` would break the same way.
- **Fix:** build the query with `urllib.parse.urlencode({...})`, which
  percent-encodes every value.
- **Cases that show it:** "A return address with a query".

## Bug 2: the state is never checked

- **Where:** `keycutter.py`, `finish_connect()` takes `state` and
  `expected_state` and ignores both.
- **What happened:** any code was accepted, even one from a login this
  mini-Kiro never started. An attacker could send you a link carrying
  *their* code and connect your mini-Kiro to *their* account (login CSRF).
- **Fix:** before anything else,
  `if not state or state != expected_state: raise OAuthError(...)`.
- **Cases that show it:** "Someone else's login", "No state at all".

## Bug 3: the token is refreshed a minute too late

- **Where:** `keycutter.py`, `access_token()`:
  `if settings.get("expires_at", 0) < now - REFRESH_MARGIN:`.
- **What happened:** that's only true from 60 seconds **after** the token
  expired, so for a whole minute the expired token was handed out and
  every request with it failed (and a request sent just before expiry
  could die on the way).
- **Fix:** `< now + REFRESH_MARGIN`: refresh from 60 seconds **before**
  expiry.
- **Cases that show it:** "Just before it expires", "Just after it
  expired".

## Bug 4: status() leaks the secret and the refresh token

- **Where:** `keycutter.py`, `status()` copied all the settings and only
  removed `access_token`.
- **What happened:** the settings page (and anything that logs or sends
  that answer to the browser) showed `client_secret`, `refresh_token` and
  more. With those, anyone can get fresh access tokens for your account.
- **Fix:** build the answer from what's allowed (`configured`,
  `connected`, `client_id`) instead of removing what isn't: a list of what
  to show can't leak a field added later.
- **Cases that show it:** "The settings page", "Before connecting",
  "Connected, then refreshed".
