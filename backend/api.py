"""
===============================================================================
 backend/api.py  -  the web server: requests in, JSON out
===============================================================================

 The page (web/) and the backend only talk through these JSON routes, so a
 different front end (a desktop app, a phone app) could use them too.

   Metrics
     GET    /api/trackers                 every metric
     POST   /api/trackers                 create   {name, color, icon, kind, unit, settings}
     PUT    /api/trackers/order           reorder  {names: [...]}
     PUT    /api/trackers/<name>          change   any of the create fields (name = rename)
     DELETE /api/trackers/<name>          delete it and all its entries

   Daily values
     GET    /api/overview?start=&end=&today=   every metric with its daily
                                          values and stats (store.overview)

   Entries
     GET    /api/entries?tracker=&start=&end=&source=&limit=&offset=
     POST   /api/entries                  add      {tracker, date, time, value, notes}
     PUT    /api/entries/<id>             change   {date, time, value, notes}
     DELETE /api/entries/<id>             delete (answers with the deleted entry)
     POST   /api/log                      quick log {tracker, date, mode, value, time}

   Import and export
     POST   /api/import/preview           the file itself as the body, its name
                                          in the X-Filename header
     POST   /api/import/commit            save a preview with your choices
     GET    /api/imports                  import history
     GET    /api/export.json              full backup
     GET    /api/export.csv               all entries as a spreadsheet

   Strava
     GET    /api/strava                   connection status
     PUT    /api/strava                   save Client ID and Secret
     GET    /api/strava/connect           go to Strava to approve (a link)
     GET    /api/strava/callback          where Strava sends you back
     POST   /api/strava/sync              download new activities {full}
     DELETE /api/strava                   disconnect

   Anything else is a file from web/ (the page itself).

 Errors come back as plain text with a status code: 400 bad input,
 403 refused, 404 not found, 409 clashes with existing data, 502 Strava
 problem, 500 a bug (details printed in the terminal).

 Safety: the server only listens on this computer. Requests must name
 localhost as their host (stops other websites reaching it through DNS
 tricks), and anything that changes data must carry an "X-Kiro: 1" header,
 which other websites' pages can't add. The page's api.js adds it.
===============================================================================
"""

import json
import mimetypes
import re
import sqlite3
import traceback
from http.server import BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs, unquote, quote

from . import db, store, importers, strava


WEB_DIR = db.ROOT / "web"
MAX_BODY = 300 * 1024 * 1024          # biggest upload accepted: 300 MB
ALLOWED_HOSTS = {"localhost", "127.0.0.1", "[::1]"}

# File types for the page's files (some systems' guesses are wrong for .js).
CONTENT_TYPES = {
    ".html": "text/html; charset=utf-8", ".js": "text/javascript; charset=utf-8",
    ".css": "text/css; charset=utf-8", ".svg": "image/svg+xml",
    ".json": "application/json", ".png": "image/png", ".ico": "image/x-icon",
}


# -----------------------------------------------------------------------------
# Checking input. Each returns a cleaned value or raises ValueError, which
# becomes a "400 Bad input" answer with the message.
# -----------------------------------------------------------------------------

DATE_PATTERN = re.compile(r"^\d{4}-\d{2}-\d{2}$")
TIME_PATTERN = re.compile(r"^(\d{2}:\d{2}(:\d{2})?)?$")
COLOR_PATTERN = re.compile(r"^#[0-9a-fA-F]{6}$")
ICON_PATTERN = re.compile(r"^[a-z0-9_-]{1,30}$")


def clean_name(raw):
    """A metric name: lowercase, 1-40 letters, numbers, spaces, - or _."""
    name = str(raw or "").strip().lower()
    if not importers.NAME_PATTERN.match(name):
        raise ValueError("names must be 1-40 characters: letters, numbers, spaces, - or _")
    return name


def clean_date(raw):
    text = str(raw or "")
    if not DATE_PATTERN.match(text):
        raise ValueError("dates must look like YYYY-MM-DD")
    return text


def clean_time(raw):
    """'HH:MM' or 'HH:MM:SS', or '' for no time."""
    text = str(raw or "")
    if not TIME_PATTERN.match(text):
        raise ValueError("times must look like HH:MM")
    return text


def clean_value(raw):
    """A number, or None for empty."""
    if raw is None or raw == "":
        return None
    value = float(raw)
    if value != value or value in (float("inf"), float("-inf")):
        raise ValueError("value must be a number")
    return value


def clean_notes(raw):
    text = str(raw or "").strip()
    return text[:2000] or None


def clean_color(raw):
    text = str(raw or "")
    if not COLOR_PATTERN.match(text):
        raise ValueError("colors must look like #rrggbb")
    return text.lower()


def clean_icon(raw):
    text = str(raw or "")
    if not ICON_PATTERN.match(text):
        raise ValueError("unknown icon")
    return text


def clean_kind(raw):
    if raw not in store.KINDS:
        raise ValueError("kind must be boolean, count or number")
    return raw


def clean_unit(raw):
    return str(raw or "").strip()[:12]


def clean_settings(raw):
    """Keep only known settings, each checked; anything else is dropped."""
    raw = raw or {}
    if not isinstance(raw, dict):
        raise ValueError("settings must be an object")
    settings = {}
    if "aggregate" in raw:
        if raw["aggregate"] not in store.AGGREGATES + (None,):
            raise ValueError("unknown aggregate")
        settings["aggregate"] = raw["aggregate"]
    if "goal" in raw:
        settings["goal"] = clean_value(raw["goal"])
    if "step" in raw:
        step = clean_value(raw["step"]) or 1
        if step <= 0:
            raise ValueError("step must be more than 0")
        settings["step"] = step
    if "show_values" in raw:
        settings["show_values"] = bool(raw["show_values"])
    if "color_by" in raw:
        if raw["color_by"] not in ("value", "presence"):
            raise ValueError("color_by must be value or presence")
        settings["color_by"] = raw["color_by"]
    return settings


def tracker_fields(body, partial):
    """
    The metric fields from a request, checked. partial=True (editing) keeps
    only the fields that were sent.
    """
    cleaners = {"name": clean_name, "color": clean_color, "icon": clean_icon,
                "kind": clean_kind, "unit": clean_unit, "settings": clean_settings}
    defaults = {"color": db.DEFAULT_COLOR, "icon": db.DEFAULT_ICON, "kind": "count",
                "unit": "", "settings": {}}
    fields = {}
    for key, cleaner in cleaners.items():
        if key in body:
            fields[key] = cleaner(body[key])
        elif not partial:
            if key == "name":
                raise ValueError("a name is required")
            fields[key] = defaults[key]
    return fields


# -----------------------------------------------------------------------------
# Routes: each function gets a Request and returns something to send back
# (a dict/list becomes JSON; a Response is sent as-is).
# -----------------------------------------------------------------------------

ROUTES = []


def route(method, pattern):
    """Register the function below it for this method and address pattern."""
    def register(function):
        ROUTES.append((method, re.compile(f"^{pattern}$"), function))
        return function
    return register


class Response:
    """A non-JSON answer: a file download or a redirect."""
    def __init__(self, status=200, body=b"", content_type="text/plain; charset=utf-8", headers=None):
        self.status, self.body, self.content_type = status, body, content_type
        self.headers = headers or {}


def redirect(location):
    return Response(302, headers={"Location": location})


# ---- metrics ----

@route("GET", "/api/trackers")
def get_trackers(request):
    return store.list_trackers()


@route("POST", "/api/trackers")
def post_tracker(request):
    fields = tracker_fields(request.json(), partial=False)
    store.create_tracker(**fields)
    return {"ok": True, "name": fields["name"]}


@route("PUT", "/api/trackers/order")
def put_order(request):
    names = request.json().get("names")
    if not isinstance(names, list):
        raise ValueError("names must be a list")
    store.reorder_trackers([str(name) for name in names])
    return {"ok": True}


@route("PUT", "/api/trackers/(?P<name>[^/]+)")
def put_tracker(request, name):
    store.update_tracker(name, tracker_fields(request.json(), partial=True))
    return {"ok": True}


@route("DELETE", "/api/trackers/(?P<name>[^/]+)")
def delete_tracker(request, name):
    store.delete_tracker(name)
    return {"ok": True}


# ---- daily values ----

@route("GET", "/api/overview")
def get_overview(request):
    query = request.query
    return store.overview(clean_date(query.get("start")), clean_date(query.get("end")),
                          clean_date(query.get("today")))


# ---- entries ----

@route("GET", "/api/entries")
def get_entries(request):
    query = request.query
    return store.list_entries(
        tracker=query.get("tracker") or None,
        start=clean_date(query["start"]) if query.get("start") else None,
        end=clean_date(query["end"]) if query.get("end") else None,
        source=query.get("source") or None,
        limit=min(int(query.get("limit", 200)), 1000),
        offset=int(query.get("offset", 0)),
        newest_first=query.get("order", "desc") != "asc",
    )


@route("POST", "/api/entries")
def post_entry(request):
    body = request.json()
    new_id = store.add_entry(
        clean_name(body.get("tracker")), clean_date(body.get("date")),
        value=clean_value(body.get("value")), time=clean_time(body.get("time")),
        notes=clean_notes(body.get("notes")),
    )
    return {"ok": True, "id": new_id}


@route("PUT", "/api/entries/(?P<entry_id>\\d+)")
def put_entry(request, entry_id):
    body = request.json()
    cleaners = {"date": clean_date, "time": clean_time, "value": clean_value, "notes": clean_notes}
    store.update_entry(int(entry_id), {key: clean(body[key]) for key, clean in cleaners.items() if key in body})
    return {"ok": True}


@route("DELETE", "/api/entries/(?P<entry_id>\\d+)")
def delete_entry(request, entry_id):
    return store.delete_entry(int(entry_id))


@route("POST", "/api/log")
def post_log(request):
    body = request.json()
    mode = body.get("mode")
    value = clean_value(body.get("value"))
    if mode == "add" and value is None:
        raise ValueError("add needs a value")
    return store.log(clean_name(body.get("tracker")), clean_date(body.get("date")),
                     mode, value, time=clean_time(body.get("time")))


# ---- import and export ----

@route("POST", "/api/import/preview")
def post_preview(request):
    filename = unquote(request.headers.get("X-Filename", "upload"))
    return importers.preview(filename, request.body())


@route("POST", "/api/import/commit")
def post_commit(request):
    body = request.json()
    kind = body.get("kind")
    filename = str(body.get("filename", ""))[:200]

    if kind == "activities":
        mapping = {}
        for activity_type, rule in (body.get("mapping") or {}).items():
            tracker = clean_name(rule["tracker"]) if rule.get("tracker") else None
            field = rule.get("field") or "count"
            if field not in importers.FIELDS:
                raise ValueError(f"unknown field {field!r}")
            mapping[activity_type] = {"tracker": tracker, "field": field, "create": rule.get("create")}
        return importers.commit_activities(
            str(body.get("source") or "file")[:20], filename, body.get("activities") or [],
            mapping, miles=bool(body.get("miles")),
        )

    if kind == "table":
        cols = {key: (int(value) if value is not None else None)
                for key, value in (body.get("columns") or {}).items()}
        if cols.get("date") is None:
            raise ValueError("choose the date column")
        tracker = clean_name(body["tracker"]) if body.get("tracker") else None
        if tracker is None and cols.get("tracker") is None:
            raise ValueError("choose a metric")
        return importers.commit_table(
            filename, body.get("rows") or [], cols, tracker=tracker,
            create=body.get("create"), date_order="dmy" if body.get("date_order") == "dmy" else "mdy",
        )

    if kind == "backup":
        return importers.commit_backup(filename, body.get("backup") or {})

    raise ValueError("kind must be activities, table or backup")


@route("GET", "/api/imports")
def get_imports(request):
    return store.list_imports()


@route("GET", "/api/export.json")
def get_export_json(request):
    body = json.dumps(store.export_json(), indent=1).encode()
    return Response(body=body, content_type="application/json",
                    headers={"Content-Disposition": 'attachment; filename="kiro-backup.json"'})


@route("GET", "/api/export.csv")
def get_export_csv(request):
    return Response(body=store.export_csv().encode(), content_type="text/csv; charset=utf-8",
                    headers={"Content-Disposition": 'attachment; filename="kiro-entries.csv"'})


# ---- Strava ----

@route("GET", "/api/strava")
def get_strava(request):
    return strava.status()


@route("PUT", "/api/strava")
def put_strava(request):
    body = request.json()
    client_id, secret = str(body.get("client_id", "")).strip(), str(body.get("client_secret", "")).strip()
    if not client_id.isdigit() or not re.match(r"^[0-9a-f]{20,64}$", secret):
        raise ValueError("that doesn't look like a Strava Client ID and Client Secret")
    strava.save_app(client_id, secret)
    return strava.status()


@route("GET", "/api/strava/connect")
def get_strava_connect(request):
    return redirect(strava.authorize_url(f"http://{request.host}/api/strava/callback"))


@route("GET", "/api/strava/callback")
def get_strava_callback(request):
    # Strava adds ?code=... when you approve, or ?error=access_denied.
    if request.query.get("code"):
        try:
            strava.finish_connect(request.query["code"])
            return redirect("/#/import?strava=connected")
        except strava.StravaError as error:
            return redirect("/#/import?strava_error=" + quote(str(error)))
    return redirect("/#/import?strava_error=" + quote(request.query.get("error", "not approved")))


@route("POST", "/api/strava/sync")
def post_strava_sync(request):
    full = bool(request.json().get("full"))
    activities, newest = strava.sync(full=full)

    # Types with a saved rule are saved straight away; the rest come back
    # as a preview for the Import page to ask about.
    with db.open_db() as con:
        rules = store.get_rules(con, "strava")
        known = [a for a in activities if a["type"] in rules]
        counts = importers.save_activities(con, "strava", known, rules)
        store.record_import(con, "strava", "", counts)
    strava.remember_sync(newest)

    unknown = [a for a in activities if a["type"] not in rules]
    unmapped = importers.activities_preview("strava", "strava_api", "", unknown) if unknown else None
    return {**counts, "fetched": len(activities), "unmapped": unmapped}


@route("DELETE", "/api/strava")
def delete_strava(request):
    strava.disconnect()
    return strava.status()


# -----------------------------------------------------------------------------
# The request handler
# -----------------------------------------------------------------------------

class Request:
    """What a route function gets: the address parts, query and body."""

    def __init__(self, handler, path, query):
        self.handler = handler
        self.path = path
        self.query = query
        self.headers = handler.headers
        self.host = handler.headers.get("Host", "localhost")
        self._body = None

    def body(self):
        """The raw request body (read once, at most MAX_BODY bytes)."""
        if self._body is None:
            length = int(self.headers.get("Content-Length") or 0)
            if length > MAX_BODY:
                raise ValueError("that upload is too big")
            self._body = self.handler.rfile.read(length) if length else b""
        return self._body

    def json(self):
        """The body as JSON (an empty body counts as {})."""
        body = json.loads(self.body() or b"{}")
        if not isinstance(body, dict):
            raise ValueError("expected a JSON object")
        return body


def host_name(host):
    """The name part of a Host header: 'localhost:8000' -> 'localhost', '[::1]:8000' -> '[::1]'."""
    if host.startswith("["):
        return host.split("]")[0] + "]"
    return host.split(":")[0]


class Handler(BaseHTTPRequestHandler):
    """Python's http.server calls do_GET, do_POST ... for each request."""

    def do_GET(self):
        self.handle_any("GET")

    def do_POST(self):
        self.handle_any("POST")

    def do_PUT(self):
        self.handle_any("PUT")

    def do_DELETE(self):
        self.handle_any("DELETE")

    def send(self, status, body=b"", content_type="text/plain; charset=utf-8", headers=None):
        """Send one complete answer."""
        if isinstance(body, str):
            body = body.encode()
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        for name, value in (headers or {}).items():
            self.send_header(name, value)
        self.end_headers()
        self.wfile.write(body)

    def handle_any(self, method):
        url = urlparse(self.path)
        query = {key: values[0] for key, values in parse_qs(url.query).items()}

        # Only answer requests addressed to this computer by name.
        if host_name(self.headers.get("Host", "")) not in ALLOWED_HOSTS:
            return self.send(403, "Kiro only answers on localhost.")

        if not url.path.startswith("/api/"):
            return self.serve_file(url.path) if method == "GET" else self.send(405, "Not allowed")

        # Changes need the X-Kiro header, which other websites can't send.
        if method != "GET" and self.headers.get("X-Kiro") != "1":
            return self.send(403, "Missing X-Kiro header.")

        for route_method, pattern, function in ROUTES:
            match = pattern.match(url.path)
            if route_method == method and match:
                params = {key: unquote(value) for key, value in match.groupdict().items()}
                return self.run(function, Request(self, url.path, query), params)
        self.send(404, "Not found")

    def run(self, function, request, params):
        """Call a route and send its answer, turning errors into messages."""
        try:
            result = function(request, **params)
        except (ValueError, KeyError, TypeError) as error:
            return self.send(400, f"Bad input: {error}")
        except LookupError as error:
            return self.send(404, str(error).strip("'\""))
        except sqlite3.IntegrityError:
            return self.send(409, "That already exists.")
        except strava.StravaError as error:
            return self.send(502, str(error))
        except Exception as error:                      # a bug: say so, and print details
            traceback.print_exc()
            return self.send(500, f"Server error: {error}")

        if isinstance(result, Response):
            return self.send(result.status, result.body, result.content_type, result.headers)
        self.send(200, json.dumps(result), "application/json")

    def serve_file(self, path):
        """A file from web/. Unknown addresses get index.html (the page's own router)."""
        relative = unquote(path).lstrip("/") or "index.html"
        target = (WEB_DIR / relative).resolve()
        # Never serve anything outside web/ (e.g. /../my_data.db).
        if not target.is_relative_to(WEB_DIR.resolve()):
            return self.send(404, "Not found")
        if not target.is_file():
            if "." in relative.rsplit("/", 1)[-1]:
                return self.send(404, "Not found")
            target = WEB_DIR / "index.html"
        content_type = CONTENT_TYPES.get(target.suffix) or mimetypes.guess_type(target.name)[0] \
            or "application/octet-stream"
        self.send(200, target.read_bytes(), content_type)

    def log_message(self, format, *args):
        """Print one short line per request (the default is very chatty)."""
        if "/api/" in self.path:
            print(f"{self.command} {self.path.split('?')[0]} -> {args[1] if len(args) > 1 else ''}")
