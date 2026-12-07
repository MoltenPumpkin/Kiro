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


@route("GET", "/api/items")
def list_items(handler):
    try:
        return 200, [ITEMS[name] for name in sorted(ITEMS)]
    except Exception:
        traceback.print_exc()
        return 500, {"error": "server error"}


@route("GET", r"/api/items/(?P<name>[a-z]+)")
def get_item(handler, name):
    try:
        if name not in ITEMS:
            return 404, {"error": f"no item {name!r}"}
        return 200, ITEMS[name]
    except Exception:
        traceback.print_exc()
        return 500, {"error": "server error"}


@route("POST", "/api/items")
def post_item(handler):
    try:
        data = handler.read_json()
    except ValueError as error:
        return 400, {"error": str(error)}
    try:
        name = data.get("name")
        if not isinstance(name, str) or not re.fullmatch(r"[a-z]+", name):
            return 400, {"error": "name must be lowercase letters"}
        price = check_price(data.get("price"))
    except ValueError as error:
        return 400, {"error": str(error)}
    except Exception:
        traceback.print_exc()
        return 500, {"error": "server error"}
    if name in ITEMS:
        return 409, {"error": f"{name!r} already exists"}
    ITEMS[name] = {"name": name, "price": price}
    return 201, ITEMS[name]


@route("PUT", r"/api/items/(?P<name>[a-z]+)")
def put_item(handler, name):
    if name not in ITEMS:
        return 404, {"error": f"no item {name!r}"}
    try:
        data = handler.read_json()
        price = check_price(data.get("price"))
    except ValueError as error:
        return 400, {"error": str(error)}
    except Exception:
        traceback.print_exc()
        return 500, {"error": "server error"}
    ITEMS[name]["price"] = price
    return 200, ITEMS[name]


@route("DELETE", r"/api/items/(?P<name>[a-z]+)")
def delete_item(handler, name):
    try:
        if name not in ITEMS:
            return 404, {"error": f"no item {name!r}"}
        del ITEMS[name]
        return 200, {"deleted": name}
    except Exception:
        traceback.print_exc()
        return 500, {"error": "server error"}


@route("GET", "/api/stats/average-price")
def average_price(handler):
    try:
        prices = [item["price"] for item in ITEMS.values()]
        return 200, {"average": round(sum(prices) / len(prices), 2)}
    except Exception:
        traceback.print_exc()
        return 500, {"error": "server error"}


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

    def answer(self, method):
        path = self.path.split("?")[0]
        path_matched = False
        for route_method, pattern, function in ROUTES:
            match = pattern.match(path)
            if match:
                if route_method == method:
                    status, data = function(self, **match.groupdict())
                    return self.send_json(status, data)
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
