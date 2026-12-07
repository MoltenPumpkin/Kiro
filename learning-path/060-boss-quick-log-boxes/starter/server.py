"""
server.py: mini-Kiro's page and its API (from assignment 50), together.

    python3 server.py      then open http://localhost:8060

Addresses starting /api/ go to api.py; anything else is a file from this
folder (only .html, .css, .js and .svg files).
"""

import pathlib
from http.server import ThreadingHTTPServer
from urllib.parse import unquote, urlparse

import api

PORT = 8060
HERE = pathlib.Path(__file__).parent.resolve()
TYPES = {
    ".html": "text/html; charset=utf-8",
    ".css": "text/css; charset=utf-8",
    ".js": "text/javascript; charset=utf-8",
    ".svg": "image/svg+xml",
}


class Handler(api.Handler):

    def answer(self, method):
        path = urlparse(self.path).path
        if method == "GET" and not path.startswith("/api/"):
            return self.serve_file(path)
        super().answer(method)

    def serve_file(self, path):
        target = (HERE / (unquote(path).lstrip("/") or "index.html")).resolve()
        if not target.is_relative_to(HERE) or not target.is_file() or target.suffix not in TYPES:
            return self.send_json(404, {"error": "not found"})
        body = target.read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", TYPES[target.suffix])
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format, *args):
        pass


def main():
    server = ThreadingHTTPServer(("127.0.0.1", PORT), Handler)
    print(f"mini-Kiro: http://localhost:{PORT}  (Ctrl+C stops it)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print()


if __name__ == "__main__":
    main()
