"""
mini-Kiro's API tests: a real server on a spare port, a fresh database each test.

    python3 -m unittest discover -s tests
"""

import http.client
import json
import os
import tempfile
import threading
import unittest
from http.server import ThreadingHTTPServer

import server


class API(unittest.TestCase):

    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.old_db = server.DB_PATH
        server.DB_PATH = os.path.join(folder.name, "test.db")
        self.httpd = ThreadingHTTPServer(("127.0.0.1", 0), server.Handler)   # port 0: any free port
        threading.Thread(target=self.httpd.serve_forever, args=(0.05,), daemon=True).start()

    def tearDown(self):
        self.httpd.shutdown()
        self.httpd.server_close()
        server.DB_PATH = self.old_db

    def ask(self, method, path, body=None, headers=None):
        """(status, JSON answer) for one request."""
        con = http.client.HTTPConnection("localhost", self.httpd.server_address[1], timeout=5)
        sent = {"X-Kiro": "1"} if method != "GET" else {}
        sent.update(headers or {})
        data = None
        if body is not None:
            data = json.dumps(body)
            sent["Content-Type"] = "application/json"
        con.request(method, path, data, sent)
        response = con.getresponse()
        answer = (response.status, json.loads(response.read() or "null"))
        con.close()
        return answer

    def test_create_then_list(self):
        status, _ = self.ask("POST", "/api/metrics", {"name": "Water", "kind": "count"})
        self.assertEqual(status, 201)
        status, metrics = self.ask("GET", "/api/metrics")
        self.assertEqual((status, [m["name"] for m in metrics]), (200, ["Water"]))

    def test_logging_adds_up(self):
        self.ask("POST", "/api/metrics", {"name": "Water", "kind": "count"})
        self.ask("POST", "/api/log", {"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 2})
        status, answer = self.ask("POST", "/api/log",
                                  {"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 1})
        self.assertEqual((status, answer["value"], answer["before"]), (200, 3, 2))

    def test_changes_need_the_x_kiro_header(self):
        status, answer = self.ask("POST", "/api/metrics", {"name": "Water", "kind": "count"},
                                  headers={"X-Kiro": "0"})
        self.assertEqual(status, 403)
        self.assertEqual(self.ask("GET", "/api/metrics"), (200, []))

    def test_only_localhost(self):
        status, _ = self.ask("GET", "/api/metrics", headers={"Host": "evil.example:8100"})
        self.assertEqual(status, 403)

    def test_unknown_metric_is_404(self):
        status, answer = self.ask("GET", "/api/year?metric=Nope&year=2026")
        self.assertEqual(status, 404)
        self.assertIn("Nope", answer["error"])

    def test_bad_input_is_400(self):
        status, _ = self.ask("POST", "/api/metrics", {"name": "", "kind": "count"})
        self.assertEqual(status, 400)

    def test_wrong_method_is_405(self):
        self.assertEqual(self.ask("DELETE", "/api/day")[0], 405)


if __name__ == "__main__":
    unittest.main()
