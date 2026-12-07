"""
parcels.py: the Post Office's parcel API.

    python3 parcels.py      then open http://localhost:8045/api/parcels
"""

import json
import re
from http.server import BaseHTTPRequestHandler, HTTPServer

PORT = 8045

PARCELS = [
    {"id": 1, "to": "Grace", "weight": 1.5},
    {"id": 2, "to": "Alan", "weight": 12},
]

ROUTES = []


def route(method, pattern):
    """Register the function below for this method and path pattern.
    Route functions get the handler first, then the path's named groups."""
    def register(function):
        ROUTES.append((method, re.compile(f"^{pattern}$"), function))
        return function
    return register


def find(parcel_id):
    for parcel in PARCELS:
        if parcel["id"] == int(parcel_id):
            return parcel
    return None


def next_id():
    return max([parcel["id"] for parcel in PARCELS] + [0]) + 1


def check_parcel(data, partial):
    """The cleaned fields of a parcel: "to" (text, stripped, not empty) and
    "weight" (a number above 0, at most 30). Unknown keys are an error.
    partial=False: both are required. partial=True: only check those given.
    Raises ValueError for anything wrong."""
    return {}  # TODO


@route("GET", "/api/parcels")
def list_parcels(handler):
    return 200, PARCELS


@route("GET", r"/api/parcels/(?P<parcel_id>\d+)")
def get_parcel(handler, parcel_id):
    parcel = find(parcel_id)
    if parcel is None:
        return 404, {"error": f"no parcel {parcel_id}"}
    return 200, parcel


# TODO: POST /api/parcels and PUT /api/parcels/<id>


class Handler(BaseHTTPRequestHandler):

    def send_json(self, status, data):
        body = json.dumps(data).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def read_json(self):
        """The request body as a dictionary ({} if there's no body).
        Raises ValueError if it isn't JSON, or isn't a JSON object."""
        return {}  # TODO

    def answer(self, method):
        path = self.path.split("?")[0]
        path_matched = False
        for route_method, pattern, function in ROUTES:
            match = pattern.match(path)
            if match:
                if route_method == method:
                    try:
                        status, data = function(self, **match.groupdict())
                    except ValueError as error:
                        status, data = 400, {"error": str(error)}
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


def main():
    server = HTTPServer(("127.0.0.1", PORT), Handler)
    print(f"Parcel API: http://localhost:{PORT}/api/parcels  (Ctrl+C stops it)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print()


if __name__ == "__main__":
    main()
