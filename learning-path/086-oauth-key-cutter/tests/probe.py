"""
probe.py: runs the OAuth steps against a fake Lockbox, for the example cases.

play(steps, settings=None) starts with `settings` (default: the Client ID
"kiro-123" and Secret "s3cret", not connected yet) at time NOW, then runs
each step:
  ["authorize_url", redirect_uri, state]   -> the URL, taken apart into its parameters
  ["finish_connect", code, state, expected_state]
  ["access_token", seconds]                -> the token, `seconds` after NOW
  ["status"]                               -> what status() shows
  ["tokens"]                               -> the stored tokens (expires_at as seconds after NOW)
  ["calls"]                                -> what Lockbox was asked since the last ["calls"]
A step that raises gives {"error": "ErrorName", "message": "..."}.

The fake Lockbox accepts the code "good-code", answers with tokens A1/R1,
A2/R2 ... that last 6 hours, and only accepts the newest refresh token.
"""

from urllib.parse import parse_qsl, urlsplit

import harness  # noqa: F401  (lets `import keycutter` find the code being checked)
import keycutter

NOW = 1_800_000_000
LIFETIME = 6 * 3600


class Lockbox:
    def __init__(self):
        self.now = NOW
        self.issued = 0
        self.refresh = None
        self.calls = []

    def __call__(self, grant_type, data):
        self.calls.append([grant_type, sorted(data)])
        if data.get("client_id") != "kiro-123" or data.get("client_secret") != "s3cret":
            raise keycutter.OAuthError("Lockbox said 401: unknown app")
        if grant_type == "authorization_code" and data.get("code") != "good-code":
            raise keycutter.OAuthError("Lockbox said 400: that code isn't valid")
        if grant_type == "refresh_token" and data.get("refresh_token") != self.refresh:
            raise keycutter.OAuthError("Lockbox said 400: that refresh token isn't valid")
        self.issued += 1
        self.refresh = f"R{self.issued}"
        return {"access_token": f"A{self.issued}", "refresh_token": self.refresh,
                "expires_at": self.now + LIFETIME}


def play(steps, settings=None):
    settings = dict({"client_id": "kiro-123", "client_secret": "s3cret"} if settings is None else settings)
    lockbox = Lockbox()
    results = []
    for name, *args in steps:
        try:
            results.append(step(settings, lockbox, name, args))
        except Exception as error:
            results.append({"error": type(error).__name__, "message": str(error)})
    return results


def step(settings, lockbox, name, args):
    if name == "authorize_url":
        url = urlsplit(keycutter.authorize_url(settings, *args))
        return {"address": f"{url.scheme}://{url.netloc}{url.path}", "parameters": dict(parse_qsl(url.query))}
    if name == "finish_connect":
        keycutter.finish_connect(settings, *args, lockbox)
        return "connected"
    if name == "access_token":
        lockbox.now = NOW + args[0]
        return keycutter.access_token(settings, lockbox.now, lockbox)
    if name == "status":
        return keycutter.status(settings)
    if name == "tokens":
        shown = {key: settings.get(key) for key in ("access_token", "refresh_token")}
        shown["expires_in"] = settings["expires_at"] - NOW if "expires_at" in settings else None
        return shown
    if name == "calls":
        calls = list(lockbox.calls)
        lockbox.calls.clear()
        return calls
    raise ValueError(f"unknown step {name}")
