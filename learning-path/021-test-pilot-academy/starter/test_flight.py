"""
test_flight.py: tests for flight.py. Run them inside this folder:

    python3 -m unittest test_flight -v

Three tests to start you off. Add more until every rule, boundary and error
is covered.
"""

import unittest

from flight import can_take_off, preflight


class PreflightTests(unittest.TestCase):
    def test_a_good_flight_has_no_problems(self):
        self.assertEqual(preflight(fuel=80, passengers=120, weather="sunny", doors_closed=True), [])

    def test_very_low_fuel(self):
        self.assertEqual(preflight(fuel=5, passengers=120, weather="sunny", doors_closed=True), ["low fuel"])

    def test_doors_open(self):
        self.assertEqual(preflight(fuel=80, passengers=120, weather="sunny", doors_closed=False), ["doors open"])

    # TODO: more tests: boundaries, weather, crew, several problems at once,
    #       negative passengers, and can_take_off


if __name__ == "__main__":
    unittest.main()
