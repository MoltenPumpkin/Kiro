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
    values as ''."""
    values = parse_qs(urlparse(path).query, keep_blank_values=True)
    return {name: value_list[0] for name, value_list in values.items()}


def search(query):
    """Answer a treasure search: returns (status, data)."""
    try:
        most = int(query.get("max", "5"))
    except ValueError:
        most = 0
    if not 1 <= most <= 20:
        return 400, {"error": "max must be a whole number from 1 to 20"}
    try:
        min_value = int(query.get("min_value", "0"))
    except ValueError:
        return 400, {"error": "min_value must be a whole number"}
    island = query.get("island")
    found = []
    for thing in LOOT:
        if island is not None and thing["island"].lower() != island.lower():
            continue
        if thing["value"] >= min_value:
            found.append(thing)
    found = sorted(found, key=lambda thing: (-thing["value"], thing["item"]))
    return 200, found[:most]


class Handler(BaseHTTPRequestHandler):

    def send_json(self, status, data):
        body = json.dumps(data).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        path = urlparse(self.path).path
        if path == "/api/treasure":
            status, data = search(parse_query(self.path))
            self.send_json(status, data)
        else:
            self.send_json(404, {"error": f"nothing at {path}"})


def main():
    server = HTTPServer(("127.0.0.1", PORT), Handler)
    print(f"Treasure API: http://localhost:{PORT}/api/treasure?island=skull  (Ctrl+C stops it)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print()


if __name__ == "__main__":
    main()
