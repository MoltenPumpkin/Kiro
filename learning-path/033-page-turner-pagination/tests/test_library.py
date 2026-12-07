"""
Checks for assignment 033. Run them from the assignment folder:

    python3 -m unittest discover -s tests -v
"""

import unittest

from harness import load_cases, run_case


class Examples(unittest.TestCase):
    """Every case in examples/cases.json."""

    maxDiff = None

    def test_examples(self):
        for case in load_cases():
            with self.subTest(case["name"]):
                self.assertEqual(run_case(case["input"]), case["expected"])


class Pages(unittest.TestCase):
    def test_pages_add_up_to_everything(self):
        import probe
        pages = probe.play([["search", {"page": p, "per_page": 4}] for p in (1, 2, 3, 4)])
        self.assertEqual(sum(pages, []), probe.play([["all_titles", {}]])[0])


if __name__ == "__main__":
    unittest.main()
