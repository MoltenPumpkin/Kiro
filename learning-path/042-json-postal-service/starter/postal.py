"""
postal.py: the Post Office stamp museum's JSON API.

    python3 postal.py        then open http://localhost:8042/api/stamps
"""

import json
from http.server import BaseHTTPRequestHandler, HTTPServer

PORT = 8042

STAMPS = [
    {"id": 1, "name": "Penny Black", "country": "UK", "year": 1840, "pence": 100},
    {"id": 2, "name": "Inverted Jenny", "country": "USA", "year": 1918, "pence": 450},
    {"id": 3, "name": "Blue Mauritius", "country": "Mauritius", "year": 1847, "pence": 900},
    {"id": 4, "name": "Penny Red", "country": "UK", "year": 1841, "pence": 20},
    {"id": 5, "name": "Ceres", "country": "France", "year": 1849, "pence": 35},
    {"id": 6, "name": "Basel Dove", "country": "Switzerland", "year": 1845, "pence": 120},
]


class Handler(BaseHTTPRequestHandler):

    def send_json(self, status, data):
        """Send `data` as a JSON answer."""
        body = json.dumps(data).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        path = self.path.split("?")[0]
        if path == "/api/stamps":
            self.send_json(200, STAMPS)
        elif path == "/api/stamps/oldest":
            oldest = STAMPS[0]
            for stamp in STAMPS:
                if stamp["year"] < oldest["year"]:
                    oldest = stamp
            self.send_json(200, oldest)
        else:
            self.send_json(404, {"error": "not found"})


def main():
    server = HTTPServer(("127.0.0.1", PORT), Handler)
    print(f"Stamp API: http://localhost:{PORT}/api/stamps  (Ctrl+C stops it)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print()


if __name__ == "__main__":
    main()
