"""
test_flight.py: tests for flight.py. Run them inside this folder:

    python3 -m unittest test_flight -v
"""

import unittest

from flight import can_take_off, preflight


def check(fuel=80, passengers=120, weather="sunny", doors_closed=True, crew=2):
    """preflight with sensible defaults, so each test changes one thing."""
    return preflight(fuel, passengers, weather, doors_closed, crew)


class PreflightTests(unittest.TestCase):
    def test_a_good_flight_has_no_problems(self):
        self.assertEqual(check(), [])

    def test_very_low_fuel(self):
        self.assertEqual(check(fuel=5), ["low fuel"])

    def test_fuel_boundary(self):
        self.assertEqual(check(fuel=20), [])
        self.assertEqual(check(fuel=19), ["low fuel"])

    def test_fuel_between_10_and_20_is_low(self):
        self.assertEqual(check(fuel=15), ["low fuel"])

    def test_passenger_boundary(self):
        self.assertEqual(check(passengers=180), [])
        self.assertEqual(check(passengers=181), ["too many passengers"])

    def test_negative_passengers_raise(self):
        with self.assertRaises(ValueError):
            check(passengers=-1)

    def test_zero_passengers_is_fine(self):
        self.assertEqual(check(passengers=0), [])

    def test_storm_and_fog(self):
        self.assertEqual(check(weather="storm"), ["bad weather"])
        self.assertEqual(check(weather="fog"), ["bad weather"])

    def test_weather_ignores_capitals(self):
        self.assertEqual(check(weather="FOG"), ["bad weather"])
        self.assertEqual(check(weather="Storm"), ["bad weather"])

    def test_doors_open(self):
        self.assertEqual(check(doors_closed=False), ["doors open"])

    def test_crew_boundary(self):
        self.assertEqual(check(crew=2), [])
        self.assertEqual(check(crew=1), ["not enough crew"])

    def test_every_problem_in_rule_order(self):
        self.assertEqual(
            check(fuel=0, passengers=200, weather="storm", doors_closed=False, crew=0),
            ["low fuel", "too many passengers", "bad weather", "doors open", "not enough crew"],
        )


class TakeOffTests(unittest.TestCase):
    def test_can_take_off_when_all_is_well(self):
        self.assertTrue(can_take_off(80, 120, "sunny", True))

    def test_one_problem_grounds_the_plane(self):
        self.assertFalse(can_take_off(80, 120, "fog", True))


if __name__ == "__main__":
    unittest.main()
