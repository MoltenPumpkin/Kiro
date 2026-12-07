"""
bouncer.py: the Moonlight Club's guest list API, and its bouncer.

    python3 bouncer.py      then POST guests to http://localhost:8047/api/guests
"""

import datetime
import json
import re
from http.server import BaseHTTPRequestHandler, HTTPServer

PORT = 8047
DATE_PATTERN = re.compile(r"^\d{4}-\d{2}-\d{2}$")
COLOR_PATTERN = re.compile(r"^#[0-9a-fA-F]{6}$")
GUESTS = []


def clean_name(raw):
    """A guest's name: text, stripped, 1-30 characters."""
    if not isinstance(raw, str):
        raise ValueError("a name is 1-30 characters")
    name = raw.strip()
    if not 1 <= len(name) <= 30:
        raise ValueError("a name is 1-30 characters")
    return name


def clean_date(raw):
    """A birthday: text like 2001-12-07, and a date that really exists."""
    if not isinstance(raw, str) or not DATE_PATTERN.match(raw):
        raise ValueError("a birthday looks like 2001-12-07")
    try:
        datetime.date.fromisoformat(raw)
    except ValueError:
        raise ValueError("a birthday looks like 2001-12-07") from None
    return raw


def clean_color(raw):
    """A wristband colour: # and 6 hex digits (0-9, a-f, A-F), returned
    in small letters."""
    if not isinstance(raw, str) or not COLOR_PATTERN.match(raw):
        raise ValueError("a colour looks like #ff8800")
    return raw.lower()


def admit(data):
    """A cleaned guest from a request body, added to the list."""
    guest = {
        "name": clean_name(data.get("name")),
        "birthday": clean_date(data.get("birthday")),
        "wristband": clean_color(data.get("wristband")),
    }
    GUESTS.append(guest)
    return guest


class Handler(BaseHTTPRequestHandler):

    def send_json(self, status, data):
        body = json.dumps(data).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/api/guests":
            return self.send_json(200, GUESTS)
        self.send_json(404, {"error": "nothing here"})

    def do_POST(self):
        if self.path != "/api/guests":
            return self.send_json(404, {"error": "nothing here"})
        try:
            length = int(self.headers.get("Content-Length") or 0)
            data = json.loads(self.rfile.read(length) or b"{}")
            if not isinstance(data, dict):
                raise ValueError("send a JSON object")
            self.send_json(201, admit(data))
        except ValueError as error:
            self.send_json(400, {"error": str(error)})


def main():
    server = HTTPServer(("127.0.0.1", PORT), Handler)
    print(f"Guest list: http://localhost:{PORT}/api/guests  (Ctrl+C stops it)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print()


if __name__ == "__main__":
    main()
