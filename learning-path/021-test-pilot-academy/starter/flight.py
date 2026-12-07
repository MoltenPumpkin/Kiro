"""
flight.py: Skylark Air's preflight check.

This code is CORRECT. Don't change it: your job is to write tests for it,
in test_flight.py.

Rules, checked in this order:
  1. fuel below 20 (percent)       -> "low fuel"
  2. more than 180 passengers      -> "too many passengers"
  3. weather "storm" or "fog"      -> "bad weather"   (capitals don't matter)
  4. doors not closed              -> "doors open"
  5. fewer than 2 crew             -> "not enough crew"
Negative passengers are impossible and raise ValueError.
"""

STORMY = ("storm", "fog")


def preflight(fuel, passengers, weather, doors_closed, crew=2):
    """Return the list of problems, in rule order. An empty list means "go"."""
    if passengers < 0:
        raise ValueError("passengers can't be negative")
    problems = []
    if fuel < 20:
        problems.append("low fuel")
    if passengers > 180:
        problems.append("too many passengers")
    if weather.lower() in STORMY:
        problems.append("bad weather")
    if not doors_closed:
        problems.append("doors open")
    if crew < 2:
        problems.append("not enough crew")
    return problems


def can_take_off(fuel, passengers, weather, doors_closed, crew=2):
    """True only when there are no problems at all."""
    return preflight(fuel, passengers, weather, doors_closed, crew) == []
