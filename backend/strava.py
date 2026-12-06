"""
===============================================================================
 backend/strava.py  -  syncing activities from your Strava account
===============================================================================

 How connecting works (OAuth):
   1. You create a free "API application" at strava.com/settings/api, with
      "Authorization Callback Domain" set to: localhost
   2. You paste its Client ID and Client Secret into Kiro's Import page;
      save_app() stores them.
   3. "Connect" sends your browser to Strava (authorize_url) to approve
      read access. Strava sends you back to Kiro with a one-time code, and
      finish_connect() trades it for login tokens.
   4. "Sync" (sync) downloads activities newer than the last sync, using
      the tokens; an expired token is renewed automatically.

 Everything is stored in the connections table of your own my_data.db and
 only sent to Strava. Disconnecting deletes the tokens.

 Downloaded activities become the same activity dictionaries as file
 imports (see importers.py), so they use the same import rules.
===============================================================================
"""

import json
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime

from .db import open_db, load_json, dump_json
from .importers import make_activity, parse_when

AUTHORIZE_URL = "https://www.strava.com/oauth/authorize"
TOKEN_URL = "https://www.strava.com/oauth/token"
ACTIVITIES_URL = "https://www.strava.com/api/v3/athlete/activities"
SCOPE = "activity:read_all"          # read access, including private activities
PAGE_SIZE = 100                      # activities per request (Strava allows up to 200)
MAX_PAGES = 100                      # stop after this many pages (10,000 activities)


class StravaError(Exception):
    """Something went wrong talking to Strava; the message says what."""


# -----------------------------------------------------------------------------
# Stored settings (connections table, name 'strava')
# -----------------------------------------------------------------------------

def load():
    """The stored Strava settings as a dictionary ({} if never set up)."""
    with open_db() as con:
        row = con.execute("SELECT settings FROM connections WHERE name = 'strava'").fetchone()
    return load_json(row[0]) if row else {}


def save(settings):
    """Replace the stored Strava settings."""
    with open_db() as con:
        con.execute(
            """INSERT INTO connections (name, settings) VALUES ('strava', ?)
               ON CONFLICT (name) DO UPDATE SET settings = excluded.settings""",
            (dump_json(settings),),
        )


def status():
    """What the Import page shows. Never includes the secret or tokens."""
    settings = load()
    return {
        "configured": bool(settings.get("client_id") and settings.get("client_secret")),
        "connected": bool(settings.get("refresh_token")),
        "client_id": settings.get("client_id", ""),
        "athlete": settings.get("athlete"),
        "last_sync": settings.get("last_sync_at"),
    }


def save_app(client_id, client_secret):
    """Store the API application's Client ID and Secret (step 2)."""
    settings = load()
    settings.update({"client_id": str(client_id).strip(), "client_secret": str(client_secret).strip()})
    save(settings)


def disconnect():
    """Forget the login tokens (the Client ID and Secret are kept)."""
    settings = load()
    for key in ("access_token", "refresh_token", "expires_at", "athlete", "after", "last_sync_at"):
        settings.pop(key, None)
    save(settings)


# -----------------------------------------------------------------------------
# Talking to Strava
# -----------------------------------------------------------------------------

def request_json(url, data=None, token=None):
    """
    GET (or POST, when `data` is given) a Strava URL and return its JSON.
    Raises StravaError with Strava's own message when it says no.
    """
    body = urllib.parse.urlencode(data).encode() if data is not None else None
    request = urllib.request.Request(url, data=body)
    if token:
        request.add_header("Authorization", f"Bearer {token}")
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            return json.loads(response.read())
    except urllib.error.HTTPError as error:
        try:
            detail = json.loads(error.read()).get("message", "")
        except ValueError:
            detail = ""
        if error.code == 429:
            raise StravaError("Strava's rate limit was reached. Try again in 15 minutes.")
        raise StravaError(f"Strava said {error.code} {detail}".strip())
    except urllib.error.URLError as error:
        raise StravaError(f"Couldn't reach Strava: {error.reason}")


def authorize_url(redirect_uri):
    """The Strava page that asks you to approve Kiro (step 3)."""
    settings = load()
    if not settings.get("client_id"):
        raise StravaError("Add your Strava Client ID and Secret first.")
    return AUTHORIZE_URL + "?" + urllib.parse.urlencode({
        "client_id": settings["client_id"],
        "redirect_uri": redirect_uri,
        "response_type": "code",
        "approval_prompt": "auto",
        "scope": SCOPE,
    })


def store_tokens(settings, answer):
    """Keep the tokens from a Strava token answer."""
    settings.update({
        "access_token": answer["access_token"],
        "refresh_token": answer["refresh_token"],
        "expires_at": answer["expires_at"],
    })
    athlete = answer.get("athlete")
    if athlete:
        settings["athlete"] = " ".join(filter(None, [athlete.get("firstname"), athlete.get("lastname")]))


def finish_connect(code):
    """Trade the one-time code from Strava's redirect for login tokens."""
    settings = load()
    answer = request_json(TOKEN_URL, {
        "client_id": settings.get("client_id"),
        "client_secret": settings.get("client_secret"),
        "code": code,
        "grant_type": "authorization_code",
    })
    store_tokens(settings, answer)
    save(settings)


def access_token(settings):
    """A working access token, renewing it first if it has (nearly) expired."""
    if not settings.get("refresh_token"):
        raise StravaError("Strava isn't connected.")
    if settings.get("expires_at", 0) < time.time() + 60:
        answer = request_json(TOKEN_URL, {
            "client_id": settings.get("client_id"),
            "client_secret": settings.get("client_secret"),
            "refresh_token": settings["refresh_token"],
            "grant_type": "refresh_token",
        })
        store_tokens(settings, answer)
        save(settings)
    return settings["access_token"]


# -----------------------------------------------------------------------------
# Downloading activities
# -----------------------------------------------------------------------------

def to_activity(item):
    """One activity from Strava's API -> an importers.py activity dictionary."""
    # start_date_local is your local time, written with a misleading "Z".
    when = parse_when(str(item.get("start_date_local", "")).replace("Z", ""))
    return make_activity(
        item.get("id"),
        item.get("sport_type") or item.get("type"),
        item.get("name"),
        when,
        duration_s=item.get("moving_time") or item.get("elapsed_time"),
        distance_m=item.get("distance"),
        elevation_m=item.get("total_elevation_gain"),
        # The activity list has no calories, but rides report kilojoules,
        # which is close to the calories burned.
        calories=item.get("calories") or item.get("kilojoules"),
        avg_hr=item.get("average_heartrate"),
    )


def start_epoch(item):
    """An activity's start as seconds since 1970 (from its UTC start_date)."""
    try:
        return int(datetime.fromisoformat(item["start_date"].replace("Z", "+00:00")).timestamp())
    except (KeyError, ValueError):
        return 0


def sync(full=False):
    """
    Download activities started after the last sync (or all of them, when
    full=True) and return them as activity dictionaries. The caller saves
    them; remember_sync() then moves the "last sync" mark forward.
    """
    settings = load()
    token = access_token(settings)
    after = 0 if full else settings.get("after", 0)

    items = []
    for page in range(1, MAX_PAGES + 1):
        batch = request_json(
            ACTIVITIES_URL + "?" + urllib.parse.urlencode(
                {"after": after, "per_page": PAGE_SIZE, "page": page}),
            token=token,
        )
        items.extend(batch)
        if len(batch) < PAGE_SIZE:
            break

    newest = max((start_epoch(item) for item in items), default=after)
    activities = [a for a in (to_activity(item) for item in items) if a]
    return activities, newest


def remember_sync(newest):
    """Record that everything up to `newest` (seconds since 1970) is synced."""
    settings = load()
    settings["after"] = max(newest, settings.get("after", 0))
    settings["last_sync_at"] = datetime.now().strftime("%Y-%m-%d %H:%M")
    save(settings)
