"""
api.py: mini-Kiro's JSON API, on top of storage.py (from assignment 50),
with one new address for the Insights page: GET /api/year?metric=Water&year=2026

    python3 api.py      then open http://localhost:8080/api/metrics

The other addresses, and the rules, are in assignment 50's handout.
Changes need the X-Kiro: 1 header, so use curl, e.g.

    curl -X POST -H 'X-Kiro: 1' -d '{"name": "Water"}' http://localhost:8080/api/metrics
    curl -X POST -H 'X-Kiro: 1' -d '{"metric": "Water", "date": "2026-12-06", "mode": "add", "value": 3}' \\
         http://localhost:8080/api/log
"""

import datetime
import json
import re
import sqlite3
import traceback
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

import storage

PORT = 8080
DB_FILE = "mini_kiro.db"
ALLOWED_HOSTS = {"localhost", "127.0.0.1", "[::1]"}
DATE_PATTERN = re.compile(r"\d{4}-\d{2}-\d{2}")
ENTRY_FIELDS = ("id", "metric", "date", "time", "value")
METRIC_FIELDS = ("name", "kind", "aggregate")

# Most specific first: isinstance() also matches subclasses.
STATUS_FOR = [(ValueError, 400), (LookupError, 404)]

ROUTES = []


def route(method, pattern):
    """Register the function below for this method and path pattern."""
    def register(function):
        ROUTES.append((method, re.compile(f"^{pattern}$"), function))
        return function
    return register


# ---- cleaning -------------------------------------------------------------

def clean_date(raw, field="date"):
    """A real date written YYYY-MM-DD."""
    message = f"{field} must be a date like 2026-12-07"
    if not isinstance(raw, str) or not DATE_PATTERN.fullmatch(raw):
        raise ValueError(message)
    try:
        datetime.date.fromisoformat(raw)
    except ValueError:
        raise ValueError(message) from None
    return raw


def clean_time(raw):
    """"" (no time) or HH:MM."""
    if raw is None:
        return ""
    if not isinstance(raw, str) or not re.fullmatch(r"(\d{2}:\d{2})?", raw):
        raise ValueError("time must look like 07:30")
    return raw


def clean_metric(raw):
    if not isinstance(raw, str):
        raise ValueError("metric must be a name")
    return raw


def clean_value(raw, allow_none=False):
    if raw is None and allow_none:
        return None
    if isinstance(raw, bool) or not isinstance(raw, (int, float)):
        raise ValueError("value must be a number")
    return raw


def whole_number(query, name, default):
    try:
        return int(query.get(name, default))
    except ValueError:
        raise ValueError(f"{name} must be a whole number") from None


def host_name(host):
    host = host.lower()
    if host.startswith("["):
        return host.split("]")[0] + "]"
    return host.split(":")[0]


# ---- routes -----------------------------------------------------------------

class Request:
    """What a route gets: the database connection, the query and the body."""

    def __init__(self, handler, con, query):
        self.handler = handler
        self.con = con
        self.query = query

    def json(self):
        length = int(self.handler.headers.get("Content-Length") or 0)
        raw = self.handler.rfile.read(length) if length else b""
        try:
            data = json.loads(raw or b"{}")
        except ValueError:
            raise ValueError("the body must be JSON") from None
        if not isinstance(data, dict):
            raise ValueError("the body must be a JSON object")
        return data


def metric_list(con):
    return [dict(zip(METRIC_FIELDS, row)) for row in storage.list_metrics(con)]


@route("GET", "/api/metrics")
def get_metrics(request):
    return 200, metric_list(request.con)


@route("POST", "/api/metrics")
def post_metric(request):
    body = request.json()
    name = storage.create_metric(
        request.con, clean_metric(body.get("name")),
        body.get("kind", "count"), body.get("aggregate", "sum"),
    )
    for metric in metric_list(request.con):
        if metric["name"] == name:
            return 201, metric


@route("GET", "/api/entries")
def get_entries(request):
    query = request.query
    start = clean_date(query["start"], "start") if "start" in query else None
    end = clean_date(query["end"], "end") if "end" in query else None
    rows = storage.entries(
        request.con, query.get("metric"), start, end,
        whole_number(query, "page", 1), whole_number(query, "per_page", 10),
    )
    return 200, [dict(zip(ENTRY_FIELDS, row)) for row in rows]


@route("POST", "/api/entries")
def post_entry(request):
    body = request.json()
    entry_id = storage.add_entry(
        request.con, clean_metric(body.get("metric")), clean_date(body.get("date")),
        clean_value(body.get("value")), clean_time(body.get("time")),
    )
    return 201, {"id": entry_id}


@route("DELETE", r"/api/entries/(?P<entry_id>\d+)")
def delete_entry(request, entry_id):
    if not storage.delete_entry(request.con, int(entry_id)):
        raise LookupError(f"no entry {int(entry_id)}")
    return 200, {"deleted": int(entry_id)}


@route("POST", "/api/log")
def post_log(request):
    body = request.json()
    return 200, storage.log(
        request.con, clean_metric(body.get("metric")), clean_date(body.get("date")),
        body.get("mode"), clean_value(body.get("value"), allow_none=True),
        clean_time(body.get("time")),
    )


@route("GET", "/api/day")
def get_day(request):
    query = request.query
    return 200, storage.day_value(request.con, clean_metric(query.get("metric")), clean_date(query.get("date")))


@route("GET", "/api/year")
def get_year(request):
    """{"metric", "year", "days": {date: value}}: every day with a value in that year."""
    metric = clean_metric(request.query.get("metric"))
    year = whole_number(request.query, "year", datetime.date.today().year)
    if not 1000 <= year <= 9999:
        raise ValueError("year must be from 1000 to 9999")
    storage.get_metric(request.con, metric)          # LookupError (404) if there's no such metric
    dates = request.con.execute(
        "SELECT DISTINCT date FROM entries WHERE metric = ? AND date LIKE ? ORDER BY date",
        (metric, f"{year:04d}-%"),
    ).fetchall()
    days = {}
    for (day,) in dates:
        value = storage.day_value(request.con, metric, day)["value"]
        if value is not None:
            days[day] = value
    return 200, {"metric": metric, "year": year, "days": days}


# ---- the handler ------------------------------------------------------------

class Handler(BaseHTTPRequestHandler):

    def send_json(self, status, data):
        body = json.dumps(data).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def answer(self, method):
        if host_name(self.headers.get("Host", "")) not in ALLOWED_HOSTS:
            return self.send_json(403, {"error": "this server only answers on localhost"})
        if method != "GET" and self.headers.get("X-Kiro") != "1":
            return self.send_json(403, {"error": "missing X-Kiro header"})

        url = urlparse(self.path)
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
        con = sqlite3.connect(DB_FILE)
        try:
            storage.set_up(con)
            status, data = function(Request(self, con, query), **params)
        except Exception as error:
            status = 500
            for kind, code in STATUS_FOR:
                if isinstance(error, kind):
                    status = code
                    break
            if status == 500:
                traceback.print_exc()
                data = {"error": "server error"}
            else:
                data = {"error": str(error)}
        finally:
            con.close()
        self.send_json(status, data)

    def do_GET(self):
        self.answer("GET")

    def do_POST(self):
        self.answer("POST")

    def do_PUT(self):
        self.answer("PUT")

    def do_DELETE(self):
        self.answer("DELETE")


def main():
    server = ThreadingHTTPServer(("127.0.0.1", PORT), Handler)
    print(f"mini-Kiro API: http://localhost:{PORT}/api/metrics  (Ctrl+C stops it)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print()


if __name__ == "__main__":
    main()
