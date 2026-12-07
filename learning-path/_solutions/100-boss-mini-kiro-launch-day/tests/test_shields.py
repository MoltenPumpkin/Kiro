"""Tests for shields.py.   python3 -m unittest discover -s tests"""

import unittest

import shields


class FakeClock:
    def __init__(self):
        self.now = 1000.0

    def __call__(self):
        return self.now


class Limits(unittest.TestCase):

    def setUp(self):
        self.clock = FakeClock()
        self.limiter = shields.RateLimiter(limit=3, window=10, clock=self.clock)

    def test_up_to_the_limit_goes_ahead(self):
        self.assertEqual([self.limiter.wait("a") for _ in range(4)], [0, 0, 0, 10])

    def test_the_window_slides(self):
        for _ in range(3):
            self.limiter.wait("a")
            self.clock.now += 3                  # requests at 1000, 1003, 1006
        self.assertEqual(self.limiter.wait("a"), 1)      # at 1009: the first leaves at 1010
        self.clock.now += 1
        self.assertEqual(self.limiter.wait("a"), 0)

    def test_each_client_has_its_own_count(self):
        for _ in range(3):
            self.limiter.wait("a")
        self.assertEqual(self.limiter.wait("b"), 0)

    def test_a_refused_request_isnt_counted(self):
        for _ in range(5):
            self.limiter.wait("a")
        self.clock.now += 10
        self.assertEqual([self.limiter.wait("a") for _ in range(4)], [0, 0, 0, 10])


class Lengths(unittest.TestCase):

    def test_lengths(self):
        self.assertIsNone(shields.check_length(None))
        self.assertIsNone(shields.check_length(str(shields.MAX_BODY)))
        self.assertEqual(shields.check_length(str(shields.MAX_BODY + 1))[0], 413)
        self.assertEqual(shields.check_length("-5")[0], 400)
        self.assertEqual(shields.check_length("lots")[0], 400)
