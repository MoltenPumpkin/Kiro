# 021 · Test Pilot Academy

**Unit 3: The brain: logic and tests** · Assignment 21 of 100 · Type: **Extend** · Time: about 40 minutes

## Mission

Skylark Air's preflight check (`flight.py`) decides whether a plane may take
off. The code is correct, but nobody has proven it. Your job at Test Pilot
Academy: write the **tests** that prove every rule works. To graduate, your
tests must catch ten sneaky, broken copies of `flight.py` that we've planted.

## What you'll learn

- Writing tests with **`unittest`**: test classes, `test_` methods,
  `assertEqual`, `assertTrue`, `assertFalse`, `assertRaises`.
- Testing **boundaries**: the values right at the edge of a rule.
- How **mutation testing** shows whether tests are any good.

## Why it matters

Kiro has no automated tests: every change was checked by clicking around.
That's how bugs like the stuck tooltip slip in. From now on, every
assignment's checks are `unittest` tests like the ones you'll write, and in
assignment 95 you'll write a full test suite for your own mini-Kiro.

## The concept

A **test** is code that runs your code with a known input and checks the
result. With `unittest` (built into Python), tests are methods whose names
start with `test_`, inside a class that extends `unittest.TestCase`:

```python
import unittest
from shop import price_with_discount

class DiscountTests(unittest.TestCase):
    def test_no_discount_under_100(self):
        self.assertEqual(price_with_discount(99), 99)

    def test_ten_percent_from_100(self):
        self.assertEqual(price_with_discount(100), 90)     # exactly at the edge

    def test_negative_prices_are_refused(self):
        with self.assertRaises(ValueError):
            price_with_discount(-5)

if __name__ == "__main__":
    unittest.main()
```

Run them with `python3 -m unittest test_shop -v`. Each test reports `ok` or
`FAIL` with what was expected and what came out.

Good tests check **boundaries**. If the rule is "discount from 100", test
99 and 100. A bug like `> 100` instead of `>= 100` only shows up exactly at
the edge.

**Mutation testing** checks the tests themselves: make a small change to the
code (a **mutant**), such as `>=` → `>`, and run the tests. If they still
pass, they missed the bug, so they need another case.

## Your tasks

1. Read `starter/flight.py`: five rules and one function built on them.
   It's correct, so don't change it.
2. Open `starter/test_flight.py`. It has three tests. Run them:
   `python3 -m unittest test_flight -v` (inside `starter/`).
3. Add tests until every rule is covered, including its boundary, the
   error for negative passengers, the order of problems when there are
   several, and `can_take_off`.
4. Run this assignment's checks: they run your tests against the real
   `flight.py` (they must pass) and against ten mutants (they must fail).

## Done when

All 11 cases in `examples/EXAMPLES.md` pass: your tests pass on the
original and **catch** every mutant. Three of them:

| Case | Mutant's change | Result |
|------|-----------------|--------|
| `check('original')` | none | `'passes'` |
| `check('m01_fuel_boundary')` | `fuel <= 20` instead of `fuel < 20` | `'caught'` |
| `check('m04_no_negative_check')` | no error for negative passengers | `'caught'` |

```bash
python3 -m unittest discover -s tests -v
```

## Stretch goal

Write a mutant of your own (copy `flight.py`, change one character) that
your tests *don't* catch. Then add the test that catches it.

## Reflect

- Which mutant was hardest to catch? What kind of test caught it?
- Tests passing doesn't prove code is correct. What does it prove?

## Hints

<details><summary>Hint 1</summary>

The mutant names say what they changed. Look in `tests/mutants/` and
compare a mutant with `flight.py` to see the one difference.

</details>

<details><summary>Hint 2</summary>

Boundaries: test fuel exactly `20` (fine) and `19` (low); passengers exactly
`180` (fine) and `181`; crew exactly `2` (fine) and `1`.

</details>

<details><summary>Hint 3</summary>

Test a case with several problems at once and compare the whole list:
`["low fuel", "bad weather", "doors open"]`. Test weather in capitals
(`"FOG"`) and `can_take_off` with exactly one problem.

</details>
