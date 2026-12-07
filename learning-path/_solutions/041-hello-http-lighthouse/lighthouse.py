"""
lighthouse.py: the lighthouse's own little web server.

    python3 lighthouse.py        then open http://localhost:8041

Stop it with Ctrl+C.
"""

import pathlib
from http.server import BaseHTTPRequestHandler, HTTPServer

HERE = pathlib.Path(__file__).parent     # the folder this file is in
PORT = 8041
KEEPER = "Morag"
TEXT = "text/plain; charset=utf-8"


class Handler(BaseHTTPRequestHandler):
    """http.server calls do_GET for every GET request."""

    def send(self, status, body, content_type=TEXT):
        """Send one complete answer."""
        data = body.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        path = self.path.split("?")[0]
        if path == "/" or path == "/index.html":
            self.send(200, (HERE / "index.html").read_text(encoding="utf-8"), "text/html; charset=utf-8")
        elif path == "/style.css":
            self.send(200, (HERE / "style.css").read_text(encoding="utf-8"), "text/css; charset=utf-8")
        elif path == "/beam":
            self.send(200, "The light is on.\n")
        elif path == "/keeper":
            self.send(200, f"Keeper on duty: {KEEPER}\n")
        else:
            self.send(404, "No ship here.\n")


def main():
    server = HTTPServer(("127.0.0.1", PORT), Handler)
    print(f"The lighthouse is lit: http://localhost:{PORT}  (Ctrl+C stops it)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nLights out.")


if __name__ == "__main__":
    main()
