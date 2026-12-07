"""
router.py: the mail room's entries API, with a decorator-based router.

    python3 router.py      then open http://localhost:8044/api/entries
"""

import json
import re
from http.server import BaseHTTPRequestHandler, HTTPServer

PORT = 8044

ENTRIES = [
    {"id": 1, "metric": "water", "value": 3},
    {"id": 2, "metric": "steps", "value": 9000},
    {"id": 3, "metric": "water", "value": 5},
]

ROUTES = []


def route(method, pattern):
    """Register the function below for this method and path pattern."""
    def register(function):
        ROUTES.append((method, re.compile(f"^{pattern}$"), function))
        return function
    return register


@route("GET", "/api/entries")
def list_entries():
    return 200, ENTRIES


@route("GET", "/api/entries/latest")
def latest_entry():
    return 200, ENTRIES[-1]


@route("GET", r"/api/entries/(?P<entry_id>\d+)")
def get_entry(entry_id):
    number = int(entry_id)
    for entry in ENTRIES:
        if entry["id"] == number:
            return 200, entry
    return 404, {"error": f"no entry {number}"}


@route("DELETE", r"/api/entries/(?P<entry_id>\d+)")
def delete_entry(entry_id):
    number = int(entry_id)
    for entry in ENTRIES:
        if entry["id"] == number:
            ENTRIES.remove(entry)
            return 200, {"deleted": entry["id"]}
    return 404, {"error": f"no entry {number}"}


@route("GET", r"/api/metrics/(?P<name>[a-z]+)/entries")
def metric_entries(name):
    return 200, [entry for entry in ENTRIES if entry["metric"] == name]


def dispatch(method, path):
    """Find the route for a request and run it: returns (status, data).
    A path that matches only other methods' routes gets 405."""
    path_matched = False
    for route_method, pattern, function in ROUTES:
        match = pattern.match(path)
        if match:
            if route_method == method:
                return function(**match.groupdict())
            path_matched = True
    if path_matched:
        return 405, {"error": "method not allowed"}
    return 404, {"error": f"nothing at {path}"}


class Handler(BaseHTTPRequestHandler):

    def send_json(self, status, data):
        body = json.dumps(data).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def answer(self, method):
        status, data = dispatch(method, self.path.split("?")[0])
        self.send_json(status, data)

    def do_GET(self):
        self.answer("GET")

    def do_POST(self):
        self.answer("POST")

    def do_DELETE(self):
        self.answer("DELETE")


def main():
    server = HTTPServer(("127.0.0.1", PORT), Handler)
    print(f"Entries API: http://localhost:{PORT}/api/entries  (Ctrl+C stops it)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print()


if __name__ == "__main__":
    main()
