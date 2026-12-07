"""
An example of the learner's own tests (task 5). Copy into tests/ to run.
"""

import unittest

from harness import run_case

KIRO = {"X-Kiro": "1"}


class MyApi(unittest.TestCase):

    def test_set_then_read_the_day(self):
        result = run_case({"http": "api", "requests": [
            {"method": "POST", "path": "/api/metrics", "headers": KIRO, "json": {"name": "Sleep", "kind": "number", "aggregate": "last"}},
            {"method": "POST", "path": "/api/log", "headers": KIRO, "json": {"metric": "Sleep", "date": "2026-12-07", "mode": "set", "value": 7.5}},
            {"path": "/api/day?metric=Sleep&date=2026-12-07", "show": ["status", "body"]},
        ]})
        self.assertEqual(result["answers"][-1], {"status": 200, "body": {"value": 7.5, "entries": 1}})

    def test_a_duplicate_metric_is_a_400(self):
        result = run_case({"http": "api", "requests": [
            {"method": "POST", "path": "/api/metrics", "headers": KIRO, "json": {"name": "Sleep"}},
            {"method": "POST", "path": "/api/metrics", "headers": KIRO, "json": {"name": "Sleep"}, "show": ["status"]},
        ]})
        self.assertEqual(result["answers"][-1], {"status": 400})

    def test_put_is_not_allowed_on_metrics(self):
        result = run_case({"http": "api", "requests": [
            {"method": "PUT", "path": "/api/metrics", "headers": KIRO, "show": ["status"]},
        ]})
        self.assertEqual(result["answers"], [{"status": 405}])


if __name__ == "__main__":
    unittest.main()
