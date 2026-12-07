"""
serve.py: serves this folder and a pretend weather API.

    python3 serve.py      then open http://localhost:8058
"""

import json
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

PORT = 8058
WEATHER = {
    "oslo": {"city": "Oslo", "temperature": 3, "sky": "cloudy"},
    "cairo": {"city": "Cairo", "temperature": 24, "sky": "sunny"},
    "rio de janeiro": {"city": "Rio de Janeiro", "temperature": 29, "sky": "stormy"},
}


class Handler(SimpleHTTPRequestHandler):
    def do_GET(self):
        url = urlparse(self.path)
        if url.path != "/api/weather":
            return super().do_GET()
        city = parse_qs(url.query).get("city", [""])[0]
        found = WEATHER.get(city.lower())
        status, data = (200, found) if found else (404, {"error": f"no such city: {city}"})
        body = json.dumps(data).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    server = ThreadingHTTPServer(("127.0.0.1", PORT), partial(Handler, directory="."))
    print(f"Weather widget: http://localhost:{PORT}  (Ctrl+C stops it)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print()
