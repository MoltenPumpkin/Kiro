"""
treasure.py: the pirates' treasure API.

    python3 treasure.py   then open http://localhost:8043/api/treasure?island=skull&max=3
"""

import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse

PORT = 8043

LOOT = [
    {"item": "gold crown", "island": "Skull", "value": 90},
    {"item": "silver goblet", "island": "Skull", "value": 40},
    {"item": "ruby ring", "island": "Skull", "value": 75},
    {"item": "old boot", "island": "Skull", "value": 1},
    {"item": "pearl necklace", "island": "Turtle Bay", "value": 60},
    {"item": "brass compass", "island": "Turtle Bay", "value": 25},
    {"item": "glass eye", "island": "Turtle Bay", "value": 40},
    {"item": "emerald", "island": "Parrot", "value": 80},
    {"item": "map fragment", "island": "Parrot", "value": 55},
    {"item": "doubloon", "island": "Parrot", "value": 10},
]


def parse_query(path):
    """The query string of `path` as {name: first value}, keeping blank
    values as ''. "/x?a=1&a=2&b=" gives {"a": "1", "b": ""}."""
    return {}  # TODO


def search(query):
    """Answer a treasure search: returns (status, data). See the handout."""
    return 501, {"error": "not written yet"}  # TODO


class Handler(BaseHTTPRequestHandler):

    def send_json(self, status, data):
        body = json.dumps(data).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        # TODO: /api/treasure -> search(parse_query(self.path));
        # anything else -> 404 {"error": "nothing at <path>"}
        self.send_json(501, {"error": "not written yet"})


def main():
    server = HTTPServer(("127.0.0.1", PORT), Handler)
    print(f"Treasure API: http://localhost:{PORT}/api/treasure?island=skull  (Ctrl+C stops it)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print()


if __name__ == "__main__":
    main()
