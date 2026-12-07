"""
shop.py: the gift shop's API.

    python3 shop.py      then open http://localhost:8046/api/items
"""

import json
import re
import traceback
from http.server import BaseHTTPRequestHandler, HTTPServer

PORT = 8046

ITEMS = {
    "mug": {"name": "mug", "price": 8},
    "tote": {"name": "tote", "price": 12},
    "badge": {"name": "badge", "price": 2},
}

ROUTES = []


class AlreadyExists(Exception):
    """The thing being created clashes with one that's already there."""


# Most specific first: isinstance() also matches subclasses.
STATUS_FOR = [
    (ValueError, 400),
    (LookupError, 404),
    (AlreadyExists, 409),
]


def status_for(error):
    for kind, status in STATUS_FOR:
        if isinstance(error, kind):
            return status
    return 500


def route(method, pattern):
    def register(function):
        ROUTES.append((method, re.compile(f"^{pattern}$"), function))
        return function
    return register


def check_price(raw):
    """A price: a whole number from 1 to 500. Raises ValueError."""
    if isinstance(raw, bool) or not isinstance(raw, int) or not 1 <= raw <= 500:
        raise ValueError("price must be a whole number from 1 to 500")
    return raw


def find(name):
    if name not in ITEMS:
        raise LookupError(f"no item {name!r}")
    return ITEMS[name]


@route("GET", "/api/items")
def list_items(handler):
    return 200, [ITEMS[name] for name in sorted(ITEMS)]


@route("GET", r"/api/items/(?P<name>[a-z]+)")
def get_item(handler, name):
    return 200, find(name)


@route("POST", "/api/items")
def post_item(handler):
    data = handler.read_json()
    name = data.get("name")
    if not isinstance(name, str) or not re.fullmatch(r"[a-z]+", name):
        raise ValueError("name must be lowercase letters")
    price = check_price(data.get("price"))
    if name in ITEMS:
        raise AlreadyExists(f"{name!r} already exists")
    ITEMS[name] = {"name": name, "price": price}
    return 201, ITEMS[name]


@route("PUT", r"/api/items/(?P<name>[a-z]+)")
def put_item(handler, name):
    item = find(name)
    item["price"] = check_price(handler.read_json().get("price"))
    return 200, item


@route("DELETE", r"/api/items/(?P<name>[a-z]+)")
def delete_item(handler, name):
    find(name)
    del ITEMS[name]
    return 200, {"deleted": name}


@route("GET", "/api/stats/average-price")
def average_price(handler):
    prices = [item["price"] for item in ITEMS.values()]
    return 200, {"average": round(sum(prices) / len(prices), 2)}


class Handler(BaseHTTPRequestHandler):

    def send_json(self, status, data):
        body = json.dumps(data).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def read_json(self):
        length = int(self.headers.get("Content-Length") or 0)
        raw = self.rfile.read(length) if length else b""
        try:
            data = json.loads(raw or b"{}")
        except ValueError:
            raise ValueError("the body must be JSON") from None
        if not isinstance(data, dict):
            raise ValueError("the body must be a JSON object")
        return data

    def run(self, function, params):
        """Call a route; turn any exception into the right status."""
        try:
            status, data = function(self, **params)
        except Exception as error:
            status = status_for(error)
            if status == 500:
                traceback.print_exc()
                data = {"error": "server error"}
            else:
                data = {"error": str(error)}
        self.send_json(status, data)

    def answer(self, method):
        path = self.path.split("?")[0]
        path_matched = False
        for route_method, pattern, function in ROUTES:
            match = pattern.match(path)
            if match:
                if route_method == method:
                    return self.run(function, match.groupdict())
                path_matched = True
        if path_matched:
            return self.send_json(405, {"error": "method not allowed"})
        self.send_json(404, {"error": f"nothing at {path}"})

    def do_GET(self):
        self.answer("GET")

    def do_POST(self):
        self.answer("POST")

    def do_PUT(self):
        self.answer("PUT")

    def do_DELETE(self):
        self.answer("DELETE")


def main():
    server = HTTPServer(("127.0.0.1", PORT), Handler)
    print(f"Gift shop API: http://localhost:{PORT}/api/items  (Ctrl+C stops it)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print()


if __name__ == "__main__":
    main()
