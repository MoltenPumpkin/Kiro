"""
files.py: the museum's file server. It shows the files in public/.

    python3 files.py      then open http://localhost:8049/
"""

import pathlib
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import unquote

PORT = 8049
PUBLIC = pathlib.Path(__file__).parent / "public"
TEXT = "text/plain; charset=utf-8"

CONTENT_TYPES = {
    "html": "text/html; charset=utf-8",
    "css": "text/css; charset=utf-8",
    "js": "text/javascript; charset=utf-8",
    "txt": "text/plain; charset=utf-8",
}


class Handler(BaseHTTPRequestHandler):

    def send(self, status, body, content_type):
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        path = self.path.split("?")[0]
        if path == "/":
            path = "/index.html"
        self.serve(path)

    def serve(self, path):
        """Send the file at `path` inside public/, or 404."""
        if ".." in path:
            return self.send(404, b"Not found", TEXT)
        target = PUBLIC / unquote(path).lstrip("/")
        if not target.is_file():
            return self.send(404, b"Not found", TEXT)
        content_type = CONTENT_TYPES.get(target.suffix, "application/octet-stream")
        self.send(200, target.read_bytes(), content_type)


def main():
    server = HTTPServer(("127.0.0.1", PORT), Handler)
    print(f"Museum files: http://localhost:{PORT}/  (Ctrl+C stops it)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print()


if __name__ == "__main__":
    main()
