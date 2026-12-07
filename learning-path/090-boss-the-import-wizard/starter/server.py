"""
server.py: mini-Kiro's import wizard.

    python3 server.py      then open http://localhost:8090

GET  /                      the wizard page (static/index.html)
GET  /api/entries           everything imported so far
POST /api/import/preview    body: a file; header X-Filename: its name
POST /api/import/commit     body: {"source", "activities", "mapping", "remember"}
"""

import json
import sqlite3
from contextlib import closing
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import importer
import wizard  # noqa: F401  (you'll need it)

PORT = 8090
DB_FILE = "wizard.db"
MAX_UPLOAD = 2_000_000               # bytes
PAGE = Path(__file__).parent / "static" / "index.html"


def database():
    con = sqlite3.connect(DB_FILE)
    importer.set_up(con)
    return con


class Handler(BaseHTTPRequestHandler):

    def send_json(self, status, data):
        body = json.dumps(data).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/":
            body = PAGE.read_bytes()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        elif self.path == "/api/entries":
            with closing(database()) as con:
                rows = con.execute("SELECT metric, date, value, source FROM entries ORDER BY date, id").fetchall()
            self.send_json(200, [dict(zip(("metric", "date", "value", "source"), row)) for row in rows])
        else:
            self.send_json(404, {"error": "nothing here"})

    def do_POST(self):
        if self.path == "/api/import/preview":
            self.preview()
        elif self.path == "/api/import/commit":
            self.commit()
        else:
            self.send_json(404, {"error": "nothing here"})

    def preview(self):
        # TODO
        self.send_json(501, {"error": "the preview isn't built yet"})

    def commit(self):
        # TODO
        self.send_json(501, {"error": "the commit isn't built yet"})

    def log_message(self, format, *args):
        pass


def main():
    server = ThreadingHTTPServer(("127.0.0.1", PORT), Handler)
    print(f"Import wizard: http://localhost:{PORT}  (Ctrl+C stops it)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print()


if __name__ == "__main__":
    main()
