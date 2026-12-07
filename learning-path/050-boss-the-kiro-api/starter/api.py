"""
api.py: mini-Kiro's JSON API, on top of storage.py.

    python3 api.py      then open http://localhost:8050/api/metrics

The full list of addresses, and the rules, are in the handout's table.
Changes need the X-Kiro: 1 header, so use curl, e.g.

    curl -X POST -H 'X-Kiro: 1' -d '{"name": "Water"}' http://localhost:8050/api/metrics
"""

import json
import re
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import storage

PORT = 8050
DB_FILE = "mini_kiro.db"
ALLOWED_HOSTS = {"localhost", "127.0.0.1", "[::1]"}

ROUTES = []


def route(method, pattern):
    """Register the function below for this method and path pattern."""
    def register(function):
        ROUTES.append((method, re.compile(f"^{pattern}$"), function))
        return function
    return register


# TODO: cleaning helpers, the routes, the locks and the error statuses.


class Handler(BaseHTTPRequestHandler):

    def send_json(self, status, data):
        body = json.dumps(data).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def answer(self, method):
        self.send_json(501, {"error": "not written yet"})  # TODO

    def do_GET(self):
        self.answer("GET")

    def do_POST(self):
        self.answer("POST")

    def do_PUT(self):
        self.answer("PUT")

    def do_DELETE(self):
        self.answer("DELETE")


def main():
    server = ThreadingHTTPServer(("127.0.0.1", PORT), Handler)
    print(f"mini-Kiro API: http://localhost:{PORT}/api/metrics  (Ctrl+C stops it)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print()


if __name__ == "__main__":
    main()
