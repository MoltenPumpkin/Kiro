"""
server.py: mini-Kiro. The JSON API, and the built Vue app from dist/.

    python3 server.py [--port 8100] [--db minikiro.db]

While developing, run this AND `npm run dev` (Vite forwards /api/... here).
For production, `npm run build`, then only this.
"""

import argparse
import json
import pathlib
import re
import traceback
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, unquote, urlparse

import db
import store

PORT = 8100
DB_PATH = "minikiro.db"
DIST = (pathlib.Path(__file__).parent / "dist").resolve()
ALLOWED_HOSTS = {"localhost", "127.0.0.1", "[::1]"}
TYPES = {".html": "text/html; charset=utf-8", ".js": "text/javascript; charset=utf-8",
         ".css": "text/css; charset=utf-8", ".svg": "image/svg+xml", ".png": "image/png",
         ".ico": "image/x-icon", ".json": "application/json"}
STATUS_FOR = [(ValueError, 400), (LookupError, 404)]

ROUTES = []


def route(method, pattern):
    """Register the function below for this method and path, e.g. route("GET", "/api/metrics")."""
    def register(function):
        ROUTES.append((method, re.compile(f"^{pattern}$"), function))
        return function
    return register


class Request:
    """What a route gets: the open database, the query and the JSON body."""

    def __init__(self, handler, con, query):
        self.handler = handler
        self.con = con
        self.query = query

    def json(self):
        length = int(self.handler.headers.get("Content-Length") or 0)
        try:
            data = json.loads(self.handler.rfile.read(length) or b"{}")
        except ValueError:
            raise ValueError("the body must be JSON") from None
        if not isinstance(data, dict):
            raise ValueError("the body must be a JSON object")
        return data


# ---- the API ----------------------------------------------------------------------

@route("GET", "/api/metrics")
def get_metrics(request):
    return 200, store.list_metrics(request.con)


@route("POST", "/api/metrics")
def post_metric(request):
    body = request.json()
    return 201, store.create_metric(request.con, body.get("name"), body.get("kind", "count"),
                                    body.get("color", "#338ced"))


@route("POST", "/api/metrics/order")
def post_order(request):
    return 200, store.reorder(request.con, request.json().get("names"))


@route("PATCH", "/api/metrics/(?P<name>[^/]+)")
def patch_metric(request, name):
    return 200, store.update_metric(request.con, unquote(name), request.json())


@route("DELETE", "/api/metrics/(?P<name>[^/]+)")
def delete_metric(request, name):
    return 200, store.delete_metric(request.con, unquote(name))


@route("GET", "/api/day")
def get_day(request):
    return 200, store.day(request.con, request.query.get("date"))


@route("GET", "/api/year")
def get_year(request):
    query = request.query
    return 200, store.year(request.con, query.get("metric"), query.get("year"))


@route("POST", "/api/log")
def post_log(request):
    body = request.json()
    return 200, store.log(request.con, body.get("metric"), body.get("date"), body.get("mode"), body.get("value"))


# ---- the handler ------------------------------------------------------------------

def host_name(host):
    host = host.lower()
    return host.split("]")[0] + "]" if host.startswith("[") else host.split(":")[0]


class Handler(BaseHTTPRequestHandler):

    def send_body(self, status, body, content_type):
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def send_json(self, status, data):
        self.send_body(status, json.dumps(data).encode("utf-8"), "application/json")

    def answer(self, method):
        if host_name(self.headers.get("Host", "")) not in ALLOWED_HOSTS:
            return self.send_json(403, {"error": "mini-Kiro only answers on localhost"})
        url = urlparse(self.path)
        if not url.path.startswith("/api/"):
            if method == "GET":
                return self.serve_file(url.path)
            return self.send_json(405, {"error": "method not allowed"})
        if method != "GET" and self.headers.get("X-Kiro") != "1":
            return self.send_json(403, {"error": "missing X-Kiro header"})
        query = {name: values[0] for name, values in parse_qs(url.query, keep_blank_values=True).items()}
        path_matched = False
        for route_method, pattern, function in ROUTES:
            match = pattern.match(url.path)
            if match:
                if route_method == method:
                    return self.run(function, query, match.groupdict())
                path_matched = True
        if path_matched:
            return self.send_json(405, {"error": "method not allowed"})
        self.send_json(404, {"error": f"nothing at {url.path}"})

    def run(self, function, query, params):
        con = db.connect(DB_PATH)
        try:
            status, data = function(Request(self, con, query), **params)
        except Exception as error:
            status = next((code for kind, code in STATUS_FOR if isinstance(error, kind)), 500)
            if status == 500:
                traceback.print_exc()
                data = {"error": "server error"}
            else:
                data = {"error": str(error)}
        finally:
            con.close()
        self.send_json(status, data)

    def serve_file(self, path):
        target = (DIST / unquote(path).lstrip("/")).resolve()
        if not target.is_relative_to(DIST):
            return self.send_json(404, {"error": "not found"})
        if not target.is_file():
            if target.suffix:
                return self.send_json(404, {"error": "not found"})
            target = DIST / "index.html"         # a page address: the app's router shows it
        if not target.is_file():
            return self.send_json(404, {"error": "no dist/ yet: run npm run build"})
        self.send_body(200, target.read_bytes(), TYPES.get(target.suffix, "application/octet-stream"))

    def do_GET(self):
        self.answer("GET")

    def do_POST(self):
        self.answer("POST")

    def do_PATCH(self):
        self.answer("PATCH")

    def do_DELETE(self):
        self.answer("DELETE")

    def log_message(self, format, *args):
        pass


def main(argv=None):
    global DB_PATH
    parser = argparse.ArgumentParser(description="Run mini-Kiro.")
    parser.add_argument("--port", type=int, default=PORT)
    parser.add_argument("--db", default=DB_PATH)
    args = parser.parse_args(argv)
    DB_PATH = args.db
    server = ThreadingHTTPServer(("127.0.0.1", args.port), Handler)
    print(f"mini-Kiro: http://localhost:{args.port}  (Ctrl+C stops it)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print()


if __name__ == "__main__":
    main()
