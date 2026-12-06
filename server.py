"""
===============================================================================
 server.py  -  Kiro local web server
===============================================================================

 Why this exists:
     A plain .html file opened from disk can only be *read* by the browser.
     It has no way to talk to Python. To let the page *write* data, Python has
     to be running as a web server that the page can send requests to.

 Run it with:
     python3 server.py
 then open http://localhost:8000 in your browser. Ctrl+C stops it.

 What it answers (all the database work is done by functions from app.py):

   Page files
     GET    /                        the page, built fresh from the database
     GET    /kiro.css                the styles
     GET    /kiro.js                 the script behind the menus

   Entries (one logged value)
     GET    /api/entries             all entries, as JSON
     GET    /api/entries?tracker=lift&date=2026-12-05   only matching ones
     POST   /api/entries             add an entry      {tracker, date, time, value, notes}
     PUT    /api/entries/<id>        edit an entry     {time, value, notes}
     DELETE /api/entries/<id>        delete an entry
     POST   /api/log                 add-or-replace an entry (for scripts)

   Quick log (the colored boxes at the top of the page)
     POST   /api/quick_log           add 1 to a tracker now    {tracker, date, time}
                                     or take it back again     {tracker, date, time, undo: true}
                                     answers the day's new     {total, count}

   Trackers (the metrics you track)
     GET    /api/trackers            all trackers, as JSON
     POST   /api/trackers            add a tracker     {name, color, icon}
     PUT    /api/trackers/<name>     change it         {color} and/or {icon}
     DELETE /api/trackers/<name>     delete it AND all of its entries

 Every /api/ answer is JSON, so a future Vue front end can use the same
 routes. Errors come back as plain text with a status code:
   400 bad input, 404 not found, 409 clashes with existing data.

 Only the standard library is used (plus jinja2, which app.py needs).
===============================================================================
"""

import json
import re
import sqlite3
import traceback
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs, unquote

import app
from icons import ICONS


# -----------------------------------------------------------------------------
# Settings
# -----------------------------------------------------------------------------

HOST = "127.0.0.1"  # only reachable from this computer, not the network
PORT = 8000

# The only files the browser may download. Anything else (app.py,
# my_data.db, ...) is deliberately not served.
STATIC_FILES = {
    "/kiro.css": ("kiro.css", "text/css; charset=utf-8"),
    "/kiro.js":  ("kiro.js",  "text/javascript; charset=utf-8"),
}

# Shapes that incoming values must match.
DATE_PATTERN = re.compile(r"^\d{4}-\d{2}-\d{2}$")          # 2026-12-05
TIME_PATTERN = re.compile(r"^(\d{2}:\d{2})?$")              # 13:00, or empty
COLOR_PATTERN = re.compile(r"^#[0-9a-fA-F]{6}$")            # #ed1c24
NAME_PATTERN = re.compile(r"^[a-z0-9][a-z0-9 _-]{0,39}$")   # lowercase, 1-40 chars


# -----------------------------------------------------------------------------
# Input checking. Each function returns a cleaned-up value or raises
# ValueError, which the handler turns into a "400 Bad Request" answer.
# -----------------------------------------------------------------------------

def clean_tracker_name(raw):
    """Lowercase and trim a tracker name, then check it."""
    name = str(raw or "").strip().lower()
    if not NAME_PATTERN.match(name):
        raise ValueError("tracker name must be 1-40 characters: letters, numbers, spaces, - or _")
    return name


def clean_date(raw):
    """Check a 'YYYY-MM-DD' date."""
    text = str(raw or "")
    if not DATE_PATTERN.match(text):
        raise ValueError("date must look like YYYY-MM-DD")
    return text


def clean_time(raw):
    """Check an 'HH:MM' time. Empty or missing means 'no specific time'."""
    text = str(raw or "")
    if not TIME_PATTERN.match(text):
        raise ValueError("time must look like HH:MM")
    return text


def clean_value(raw):
    """Turn a value into a number. Empty or missing means 'no value'."""
    if raw is None or raw == "":
        return None
    return float(raw)  # raises ValueError for things like "abc"


def clean_notes(raw):
    """Trim notes. Empty becomes None, so the database stores 'no notes'."""
    text = str(raw or "").strip()
    return text or None


def clean_icon(raw):
    """Check an icon name is one of the icons in icons.py."""
    name = str(raw or "")
    if name not in ICONS:
        raise ValueError(f"unknown icon {name!r}")
    return name


def clean_color(raw):
    """Check a '#rrggbb' color and lowercase it."""
    text = str(raw or "")
    if not COLOR_PATTERN.match(text):
        raise ValueError("color must look like #rrggbb")
    return text.lower()


# -----------------------------------------------------------------------------
# The request handler. The standard library calls do_GET, do_POST, do_PUT or
# do_DELETE depending on the kind of request the browser sent.
# -----------------------------------------------------------------------------

class KiroHandler(BaseHTTPRequestHandler):

    # ---- sending answers -------------------------------------------------

    def send(self, status, body, content_type):
        """Send an answer: a status code, a content type and the body."""
        if isinstance(body, str):
            body = body.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def send_json(self, status, obj):
        """Send any Python list/dict as JSON."""
        self.send(status, json.dumps(obj), "application/json")

    def send_error_text(self, status, message):
        """Send an error message as plain text; the page shows it to you."""
        self.send(status, message, "text/plain; charset=utf-8")

    # ---- reading requests ------------------------------------------------

    def read_json(self):
        """Read the JSON body the page sent and return it as a dict."""
        length = int(self.headers.get("Content-Length", 0))
        body = json.loads(self.rfile.read(length) or b"{}")
        if not isinstance(body, dict):
            raise ValueError("expected a JSON object")
        return body

    def split_path(self):
        """
        Split the address into parts, plus the ?query values:
            /api/entries/7?x=1  ->  (["api", "entries", "7"], {"x": "1"})
        Parts are URL-decoded, so a tracker named "body fat" arrives intact.
        """
        url = urlparse(self.path)
        parts = [unquote(part) for part in url.path.split("/") if part]
        query = {key: values[0] for key, values in parse_qs(url.query).items()}
        return parts, query

    # ---- one place that runs every request and catches errors -------------

    def handle_request(self, method):
        """
        Call the right route for this request, and turn any error it raises
        into a sensible answer instead of crashing the server.
        """
        try:
            self.route(method)
        except (ValueError, KeyError, TypeError, json.JSONDecodeError) as error:
            self.send_error_text(400, f"Bad input: {error}")
        except LookupError as error:
            self.send_error_text(404, str(error))
        except sqlite3.IntegrityError:
            self.send_error_text(409, "That already exists. Edit the existing one instead.")
        except Exception as error:
            # Anything unexpected: tell the page instead of sending nothing,
            # and print the full details in the terminal running the server.
            self.log_error("unexpected error: %r", error)
            traceback.print_exc()
            self.send_error_text(500, f"Server error: {error}")

    def do_GET(self):
        self.handle_request("GET")

    def do_POST(self):
        self.handle_request("POST")

    def do_PUT(self):
        self.handle_request("PUT")

    def do_DELETE(self):
        self.handle_request("DELETE")

    # ---- the routes --------------------------------------------------------

    def route(self, method):
        """Match the method and address to what should happen."""
        parts, query = self.split_path()

        # ---- page files ----
        if method == "GET" and parts == []:
            self.send(200, app.render_page(), "text/html; charset=utf-8")

        elif method == "GET" and self.path in STATIC_FILES:
            filename, content_type = STATIC_FILES[self.path]
            with open(filename, "rb") as file:
                self.send(200, file.read(), content_type)

        # ---- entries ----
        elif parts == ["api", "entries"] and method == "GET":
            self.send_json(200, app.get_entries(
                tracker=query.get("tracker"),
                date=query.get("date"),
            ))

        elif parts == ["api", "entries"] and method == "POST":
            entry = self.read_json()
            new_id = app.add_entry(
                clean_tracker_name(entry.get("tracker")),
                clean_date(entry.get("date")),
                value=clean_value(entry.get("value")),
                time=clean_time(entry.get("time")),
                notes=clean_notes(entry.get("notes")),
            )
            self.send_json(201, {"ok": True, "id": new_id})

        elif len(parts) == 3 and parts[:2] == ["api", "entries"] and method == "PUT":
            entry = self.read_json()
            app.update_entry(
                int(parts[2]),
                value=clean_value(entry.get("value")),
                time=clean_time(entry.get("time")),
                notes=clean_notes(entry.get("notes")),
            )
            self.send_json(200, {"ok": True})

        elif len(parts) == 3 and parts[:2] == ["api", "entries"] and method == "DELETE":
            app.delete_entry(int(parts[2]))
            self.send_json(200, {"ok": True})

        elif parts == ["api", "log"] and method == "POST":
            # Add-or-replace, kept for scripts and anything automated.
            entry = self.read_json()
            app.log_metric(
                clean_tracker_name(entry.get("tracker")),
                clean_date(entry.get("date")),
                value=clean_value(entry.get("value")),
                time=clean_time(entry.get("time")),
                notes=clean_notes(entry.get("notes")),
                data=json.dumps(entry["data"]) if entry.get("data") is not None else None,
            )
            self.send_json(200, {"ok": True})

        # ---- quick log ----
        elif parts == ["api", "quick_log"] and method == "POST":
            # The browser sends its own date and time, so "today" is the
            # day on your clock, not the server's.
            entry = self.read_json()
            tracker = clean_tracker_name(entry.get("tracker"))
            date = clean_date(entry.get("date"))
            time = clean_time(entry.get("time"))
            if not time:
                raise ValueError("quick log needs a time")
            if entry.get("undo"):
                self.send_json(200, app.undo_quick_log(tracker, date, time))
            else:
                self.send_json(200, app.quick_log(tracker, date, time))

        # ---- trackers ----
        elif parts == ["api", "trackers"] and method == "GET":
            self.send_json(200, app.get_trackers())

        elif parts == ["api", "trackers"] and method == "POST":
            tracker = self.read_json()
            app.add_tracker(
                clean_tracker_name(tracker.get("name")),
                clean_color(tracker.get("color") or app.DEFAULT_COLOR),
                clean_icon(tracker.get("icon") or app.DEFAULT_ICON),
            )
            self.send_json(201, {"ok": True})

        elif len(parts) == 3 and parts[:2] == ["api", "trackers"] and method == "PUT":
            # Only the fields that were sent are changed.
            tracker = self.read_json()
            app.update_tracker(
                parts[2],
                color=clean_color(tracker["color"]) if "color" in tracker else None,
                icon=clean_icon(tracker["icon"]) if "icon" in tracker else None,
            )
            self.send_json(200, {"ok": True})

        elif len(parts) == 3 and parts[:2] == ["api", "trackers"] and method == "DELETE":
            app.delete_tracker(parts[2])
            self.send_json(200, {"ok": True})

        # ---- anything else ----
        else:
            self.send_error_text(404, "Not found")


# -----------------------------------------------------------------------------
# Start the server
# -----------------------------------------------------------------------------

if __name__ == "__main__":
    app.initialize_db()  # create/upgrade the tables before the first request
    print(f"Kiro running at http://localhost:{PORT}  (Ctrl+C to stop)")
    ThreadingHTTPServer((HOST, PORT), KiroHandler).serve_forever()
