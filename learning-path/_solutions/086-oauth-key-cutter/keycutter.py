"""
keycutter.py: connect mini-Kiro to the Lockbox service with OAuth 2.

`settings` is a dict mini-Kiro keeps in its database:
    {"client_id": ..., "client_secret": ...,
     "access_token": ..., "refresh_token": ..., "expires_at": ...}

`service(grant_type, data)` sends a request to Lockbox's token address
and returns its JSON answer (or raises OAuthError). The real one does an
HTTP POST; the checks use a fake one.
"""

from urllib.parse import urlencode

AUTHORIZE_URL = "https://lockbox.example/oauth/authorize"
SCOPE = "activity:read"
REFRESH_MARGIN = 60                  # refresh when the token expires within 60 s


class OAuthError(Exception):
    """Connecting or refreshing went wrong; the message says what."""


def authorize_url(settings, redirect_uri, state):
    """The Lockbox page that asks you to allow mini-Kiro (step 1)."""
    if not settings.get("client_id"):
        raise OAuthError("Add the Client ID and Secret first.")
    return AUTHORIZE_URL + "?" + urlencode({
        "client_id": settings["client_id"],
        "redirect_uri": redirect_uri,
        "response_type": "code",
        "scope": SCOPE,
        "state": state,
    })


def store_tokens(settings, answer):
    """Keep the tokens from one of Lockbox's token answers."""
    settings["access_token"] = answer["access_token"]
    settings["refresh_token"] = answer["refresh_token"]
    settings["expires_at"] = answer["expires_at"]


def finish_connect(settings, code, state, expected_state, service):
    """
    Step 4: Lockbox sent the browser back with ?code=...&state=...
    Trade the code for tokens, if this login really started here.
    """
    if not state or state != expected_state:
        raise OAuthError("This login didn't start here (the state doesn't match).")
    answer = service("authorization_code", {
        "client_id": settings.get("client_id"),
        "client_secret": settings.get("client_secret"),
        "code": code,
    })
    store_tokens(settings, answer)


def access_token(settings, now, service):
    """A working access token at time `now` (Unix seconds), refreshed if needed."""
    if not settings.get("refresh_token"):
        raise OAuthError("Not connected to Lockbox.")
    if settings.get("expires_at", 0) < now + REFRESH_MARGIN:
        answer = service("refresh_token", {
            "client_id": settings.get("client_id"),
            "client_secret": settings.get("client_secret"),
            "refresh_token": settings["refresh_token"],
        })
        store_tokens(settings, answer)
    return settings["access_token"]


def status(settings):
    """What the settings page shows. Never the secret or the tokens."""
    return {
        "configured": bool(settings.get("client_id") and settings.get("client_secret")),
        "connected": bool(settings.get("refresh_token")),
        "client_id": settings.get("client_id", ""),
    }
