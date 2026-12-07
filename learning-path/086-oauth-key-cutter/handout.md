# 086 · OAuth Key Cutter

**Unit 9: Imports, integrations and running for real** · Assignment 86 of 100 · Type: **Debug** (4 bugs) · Time: about 90 minutes

## Mission

mini-Kiro wants to read your workouts from **Lockbox**, a (pretend) fitness
service. You never give mini-Kiro your Lockbox password: instead, Lockbox
cuts it a **key**, an access token, through OAuth 2. The key cutter works
in the demo and then falls apart: connecting breaks when the return
address has a `?` in it, it accepts logins it never started, keys stop
working an hour later, and the settings page shows your secrets to
anyone who looks. Find the **4** bugs.

## What you'll learn

- The **OAuth 2 authorization code flow**: authorize URL, redirect,
  code, token exchange.
- The `state` value, and the attack it stops.
- **Access and refresh tokens**: refreshing a little *before* the access
  token expires.
- Keeping secrets out of anything you show or send.

## Why it matters

This is how Kiro connects to Strava. `authorize_url()` in
`backend/strava.py` builds the approval link with `urlencode`,
`finish_connect()` trades the one-time code for tokens, `access_token()`
renews the token when it expires within 60 seconds, and `status()`
"never includes the secret or tokens". Every service that says "Sign in
with..." works this way.

## The concept

**The flow**, for an app that wants your data from a service:

```text
1. App -> you:      "go to https://service/oauth/authorize?client_id=...&redirect_uri=...&state=XYZ"
2. You -> service:  log in there, click "Allow"
3. Service -> you:  "go back to redirect_uri?code=ONE-TIME-CODE&state=XYZ"
4. App -> service:  POST client_id, client_secret, code       (behind the scenes)
5. Service -> app:  {"access_token": ..., "refresh_token": ..., "expires_at": ...}
```

- The **client ID** is public; the **client secret** proves it's really
  this app. Never show it, log it or send it to the browser.
- The **access token** is the key: sent with every API request, short-lived
  (here 6 hours).
- The **refresh token** gets a new access token when the old one runs
  out, without asking you again. It's as secret as a password.
- `expires_at` is a Unix time (seconds since 1970). Refresh a little
  **before** it, so a request never goes out with a key that dies on the
  way.

**`state`** is a random value the app makes in step 1 and remembers. When
someone arrives at step 3, the app checks that `state` matches. Without
that check, an attacker can send *you* a link with *their* code, and your
mini-Kiro quietly connects to the attacker's account (and uploads your
data there). It's called **login CSRF**.

**URLs need encoding.** In a query string, `&`, `?`, `=` and spaces have
meanings. A value that contains them must be percent-encoded, which
`urllib.parse.urlencode` does for you:

```python
from urllib.parse import urlencode
urlencode({"q": "fish & chips", "next": "/menu?day=fri"})
# 'q=fish+%26+chips&next=%2Fmenu%3Fday%3Dfri'
```

## Your tasks

1. Run the checks and read the failing cases. The tests use a fake
   Lockbox (in `tests/probe.py`) instead of the internet: it hands out
   codes and tokens and records what it was asked.
2. Find and fix the 4 bugs in `starter/keycutter.py`.
3. Write each bug down: where it was, what it did, and how you fixed it.

## Done when

All 14 cases in `examples/EXAMPLES.md` pass. Three of them:

| Steps | Result |
|-------|--------|
| a redirect URI with `?from=import` | it arrives at Lockbox in one piece |
| `finish_connect` with a `state` that doesn't match | `OAuthError`, nothing stored |
| `access_token` 30 seconds before expiry | a refreshed token |

```bash
python3 -m unittest discover -s tests -v
```

## Stretch goal

Make `new_state()` return a fresh random state with `secrets.token_urlsafe(16)`,
and have `finish_connect` use each state only once.

## Reflect

- Which of the four bugs could an attacker use, and which would only
  annoy you?
- Why does the service hand out two tokens instead of one long-lived key?

## Hints

<details><summary>Hint 1</summary>

Print the URL that `authorize_url()` makes for
`http://localhost:8086/callback?from=import`, then look at it the way
Lockbox would: where does `redirect_uri` end?

</details>

<details><summary>Hint 2</summary>

`finish_connect()` is given `state` and `expected_state`. Does it ever
look at them?

</details>

<details><summary>Hint 3</summary>

Draw a time line: `expires_at`, `now`, and `now - 60`. When is
`expires_at < now - 60` first true? It should be true from one minute
**before** expiry.

</details>
