# Examples: 021 Test Pilot Academy

Each case runs your tests (`starter/test_flight.py`) against one version of `flight.py` using `check(name)` from `tests/mutation.py`. On the original your tests must pass; on each mutant they must fail, which means they **caught** the bug. The note says what each mutant changed.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

| Case | Call | Result |
|------|------|--------|
| The real flight.py | `check('original')` | `'passes'` |
| Low fuel means below 10 (fuel < 10) | `check('m02_fuel_threshold')` | `'caught'` |
| Weather is case-sensitive (no .lower()) | `check('m05_weather_case')` | `'caught'` |
| Fog forgotten (STORMY = ("storm",)) | `check('m06_forgot_fog')` | `'caught'` |
| Door check upside down (if doors_closed:) | `check('m07_doors_flipped')` | `'caught'` |
| Only the first problem (returns problems[:1]) | `check('m09_first_problem_only')` | `'caught'` |
| Take-off allows one problem (len(...) <= 1) | `check('m10_take_off_lenient')` | `'caught'` |

## Edge cases

| Case | Call | Result |
|------|------|--------|
| Fuel boundary (fuel <= 20) | `check('m01_fuel_boundary')` | `'caught'` |
| Passenger boundary (passengers >= 180) | `check('m03_passenger_boundary')` | `'caught'` |
| Crew boundary (crew <= 2) | `check('m08_crew_boundary')` | `'caught'` |

## Invalid input

| Case | Call | Result |
|------|------|--------|
| Negative passengers allowed (no ValueError) | `check('m04_no_negative_check')` | `'caught'` |
