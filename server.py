"""
server.py - a tiny local web server for Kiro.

Why this exists:
    A plain .html file opened from disk can only be *read* by the browser.
    It has no way to talk to Python. To let the page *write* data, Python has
    to be running as a web server that the page can send requests to.

How it works:
    Browser                          server.py (this file)          SQLite
    -------                          ---------------------          ------
    GET  /             ----------->  render_page()  <-------------  my_data.db
    POST /api/log {json} --------->  log_metric()   ------------->  my_data.db
    GET  /api/entries  ----------->  rows as JSON   <-------------  my_data.db

Run it with:
    python3 server.py
then open http://localhost:8000 in your browser.

This uses only the Python standard library (plus jinja2, which app.py already
needs). The /api/... routes return JSON, so a future Vue front end can use
exactly the same endpoints.
"""

import json
import sqlite3
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from app import DB_FILE, DB_TABLE, initialize_db, log_metric, render_page

HOST = "127.0.0.1"  # only reachable from this computer
PORT = 8000


class KiroHandler(BaseHTTPRequestHandler):

    # ---- helpers ---------------------------------------------------------

    def send(self, status, body, content_type):
        if isinstance(body, str):
            body = body.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def send_json(self, status, obj):
        self.send(status, json.dumps(obj), "application/json")

    # ---- reading (GET) ---------------------------------------------------

    def do_GET(self):
        if self.path == "/":
            self.send(200, render_page(), "text/html; charset=utf-8")

        elif self.path == "/kiro.css":
            with open("kiro.css", "rb") as file:
                self.send(200, file.read(), "text/css")

        elif self.path == "/api/entries":
            con = sqlite3.connect(DB_FILE)
            con.row_factory = sqlite3.Row
            rows = con.execute(f"SELECT * FROM {DB_TABLE} ORDER BY date, time").fetchall()
            con.close()
            self.send_json(200, [dict(row) for row in rows])

        else:
            # Anything else (app.py, my_data.db, ...) is deliberately not served.
            self.send(404, "Not found", "text/plain")

    # ---- writing (POST) --------------------------------------------------

    def do_POST(self):
        if self.path != "/api/log":
            self.send(404, "Not found", "text/plain")
            return

        try:
            length = int(self.headers.get("Content-Length", 0))
            entry = json.loads(self.rfile.read(length))

            tracker = str(entry["tracker"]).strip().lower()
            date = str(entry["date"])  # 'YYYY-MM-DD' from <input type="date">
            if not tracker or len(date) != 10:
                raise ValueError("tracker and date (YYYY-MM-DD) are required")

            value = entry.get("value")
            log_metric(
                tracker,
                date,
                value=None if value is None else float(value),
                time=entry.get("time") or None,
                notes=entry.get("notes"),
                data=json.dumps(entry["data"]) if entry.get("data") is not None else None,
            )
        except (KeyError, ValueError, TypeError) as error:
            self.send(400, f"Bad entry: {error}", "text/plain")
            return

        self.send_json(200, {"ok": True})


if __name__ == "__main__":
    initialize_db()
    print(f"Kiro running at http://localhost:{PORT}  (Ctrl+C to stop)")
    ThreadingHTTPServer((HOST, PORT), KiroHandler).serve_forever()
