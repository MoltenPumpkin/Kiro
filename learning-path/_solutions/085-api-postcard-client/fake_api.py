"""
fake_api.py: a pretend postcard service, for the client to talk to.

    python3 fake_api.py        then try http://localhost:8085/api/postcards?page=1
                               (with the header  Authorization: Bearer letmein)

GET /api/postcards?page=N[&after=ID] answers up to 3 postcards, oldest
first. Without the right token: 401. Pages listed in LIMITED answer 429
(with Retry-After: 0): once for each time they're listed.
"""

import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

PORT = 8085
TOKEN = "letmein"
PAGE_SIZE = 3

POSTCARDS = [
    {"id": 1, "from": "Ana", "place": "Lisbon", "text": "Sunny!"},
    {"id": 2, "from": "Bo", "place": "Oslo", "text": "Snow everywhere"},
    {"id": 3, "from": "Cy", "place": "Kyoto", "text": "Temples and tea"},
    {"id": 4, "from": "Ana", "place": "Porto", "text": "More sun"},
    {"id": 5, "from": "Di", "place": "Cairo", "text": "Pyramids!"},
]
LIMITED = []             # page numbers that answer 429, once per listing
SEEN = []                # every request, e.g. "GET /api/postcards?page=1"


def set_up(postcards=None, limited=()):
    """Start again with these postcards, and these pages answering 429 once."""
    POSTCARDS[:] = POSTCARDS if postcards is None else postcards
    LIMITED[:] = list(limited)
    SEEN.clear()


class Handler(BaseHTTPRequestHandler):

    def send_json(self, status, data, headers=()):
        body = json.dumps(data).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        for name, value in headers:
            self.send_header(name, value)
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        SEEN.append(f"GET {self.path}")
        url = urlparse(self.path)
        if url.path != "/api/postcards":
            return self.send_json(404, {"error": "nothing here"})
        if self.headers.get("Authorization") != f"Bearer {TOKEN}":
            return self.send_json(401, {"error": "a valid token is needed"})
        query = {name: values[0] for name, values in parse_qs(url.query).items()}
        try:
            page = int(query.get("page", "1"))
            after = int(query.get("after", "0"))
        except ValueError:
            return self.send_json(400, {"error": "page and after must be whole numbers"})
        if page in LIMITED:
            LIMITED.remove(page)
            return self.send_json(429, {"error": "slow down"}, [("Retry-After", "0")])
        newer = [card for card in POSTCARDS if card["id"] > after]
        start = (page - 1) * PAGE_SIZE
        self.send_json(200, newer[start:start + PAGE_SIZE])

    def log_message(self, format, *args):
        pass


def main():
    server = ThreadingHTTPServer(("127.0.0.1", PORT), Handler)
    print(f"Postcard service: http://localhost:{PORT}/api/postcards?page=1  (Ctrl+C stops it)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print()


if __name__ == "__main__":
    main()
