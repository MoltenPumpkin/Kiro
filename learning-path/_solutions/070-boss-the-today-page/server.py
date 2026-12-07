"""
server.py: mini-Kiro in production. The API (api.py, from assignment 50)
and the built page (dist/, from `npm run build`) on one port.

    python3 server.py      then open http://localhost:8070

While developing, run this AND `npm run dev`: Vite forwards /api/... here.
Addresses with no file (like /day/2026-12-06) get index.html, so the
router can show them.
"""

import pathlib
from http.server import ThreadingHTTPServer
from urllib.parse import unquote, urlparse

import api

PORT = 8070
DIST = (pathlib.Path(__file__).parent / "dist").resolve()
TYPES = {
    ".html": "text/html; charset=utf-8",
    ".css": "text/css; charset=utf-8",
    ".js": "text/javascript; charset=utf-8",
    ".svg": "image/svg+xml",
    ".png": "image/png",
    ".ico": "image/x-icon",
}


class Handler(api.Handler):

    def answer(self, method):
        path = urlparse(self.path).path
        if method == "GET" and not path.startswith("/api/"):
            return self.serve_file(path)
        super().answer(method)

    def serve_file(self, path):
        target = (DIST / unquote(path).lstrip("/")).resolve()
        if not target.is_relative_to(DIST):
            return self.send_json(404, {"error": "not found"})
        if not target.is_file():
            if target.suffix:                       # a missing file
                return self.send_json(404, {"error": "not found"})
            target = DIST / "index.html"            # a page address: the app handles it
        if not target.is_file():
            return self.send_json(404, {"error": "no dist/ yet: run npm run build"})
        body = target.read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", TYPES.get(target.suffix, "application/octet-stream"))
        self.send_header("Content-Length", str(len(body)))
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
