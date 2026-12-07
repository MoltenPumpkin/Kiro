"""
vault.py: the Secret Diary API. Your notes, on your computer.

    python3 vault.py      then open http://localhost:8048/api/notes
"""

import json
import re
from http.server import BaseHTTPRequestHandler, HTTPServer

ADDRESS = "127.0.0.1"        # lock 1: only this computer can connect
PORT = 8048
ALLOWED_HOSTS = {"localhost", "127.0.0.1", "[::1]"}

NOTES = [{"id": 1, "text": "The spare key is under the gnome."}]
ROUTES = []


def route(method, pattern):
    def register(function):
        ROUTES.append((method, re.compile(f"^{pattern}$"), function))
        return function
    return register


def host_name(host):
    """The name part of a Host header, in small letters."""
    host = host.lower()
    if host.startswith("["):
        return host.split("]")[0] + "]"
    return host.split(":")[0]


@route("GET", "/api/notes")
def list_notes(handler):
    return 200, NOTES


@route("POST", "/api/notes")
def add_note(handler):
    text = handler.read_json().get("text")
    if not isinstance(text, str) or not text.strip():
        raise ValueError("a note needs some text")
    note = {"id": len(NOTES) + 1, "text": text.strip()}
    NOTES.append(note)
    return 201, note


class Handler(BaseHTTPRequestHandler):

    def send_json(self, status, data):
        body = json.dumps(data).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def read_json(self):
        length = int(self.headers.get("Content-Length") or 0)
        try:
            data = json.loads(self.rfile.read(length) if length else b"{}")
        except ValueError:
            raise ValueError("the body must be JSON") from None
        if not isinstance(data, dict):
            raise ValueError("the body must be a JSON object")
        return data

    def answer(self, method):
        # Lock 2: only answer requests addressed to this computer by name.
        if host_name(self.headers.get("Host", "")) not in ALLOWED_HOSTS:
            return self.send_json(403, {"error": "this server only answers on localhost"})
        # Lock 3: changes need a header other websites can't send.
        if method != "GET" and self.headers.get("X-Kiro") != "1":
            return self.send_json(403, {"error": "missing X-Kiro header"})
        path = self.path.split("?")[0]
        for route_method, pattern, function in ROUTES:
            if route_method == method and pattern.match(path):
                try:
                    status, data = function(self)
                except ValueError as error:
                    status, data = 400, {"error": str(error)}
                return self.send_json(status, data)
        self.send_json(404, {"error": f"nothing at {path}"})

    def do_GET(self):
        self.answer("GET")

    def do_POST(self):
        self.answer("POST")


def main():
    server = HTTPServer((ADDRESS, PORT), Handler)
    print(f"Secret Diary on {ADDRESS}:{PORT}  (Ctrl+C stops it)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print()


if __name__ == "__main__":
    main()
