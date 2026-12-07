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
        """Send one complete answer: the status, the Content-Type and
        Content-Length headers, then the body (a str) as UTF-8 bytes."""
        # TODO

    # TODO: write do_GET(self). See the table in the handout.


def main():
    server = HTTPServer(("127.0.0.1", PORT), Handler)
    print(f"The lighthouse is lit: http://localhost:{PORT}  (Ctrl+C stops it)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nLights out.")


if __name__ == "__main__":
    main()
