# Examples: 002 Water Bottle Math

Each case changes the three numbers at the top of `water.py`, runs it, and compares everything it prints.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

### The example day

With these lines at the top of `water.py`:

```python
goal_ml = 2000
drunk_ml = 750
bottle_ml = 500
```

Command:

```bash
python3 water.py
```

Output:

```text
Goal: 2000 ml
Drunk so far: 750 ml
Still to drink: 1250 ml
That's 2 full bottles and 250 ml more.
Progress: 37.5 %
```

### Nothing drunk yet

With these lines at the top of `water.py`:

```python
goal_ml = 2000
drunk_ml = 0
bottle_ml = 500
```

Command:

```bash
python3 water.py
```

Output:

```text
Goal: 2000 ml
Drunk so far: 0 ml
Still to drink: 2000 ml
That's 4 full bottles and 0 ml more.
Progress: 0.0 %
```

### Big goal, big bottle

With these lines at the top of `water.py`:

```python
goal_ml = 3000
drunk_ml = 1000
bottle_ml = 750
```

Command:

```bash
python3 water.py
```

Output:

```text
Goal: 3000 ml
Drunk so far: 1000 ml
Still to drink: 2000 ml
That's 2 full bottles and 500 ml more.
Progress: 33.3 %
```

### A can-sized bottle

With these lines at the top of `water.py`:

```python
goal_ml = 1500
drunk_ml = 1499
bottle_ml = 330
```

Command:

```bash
python3 water.py
```

Output:

```text
Goal: 1500 ml
Drunk so far: 1499 ml
Still to drink: 1 ml
That's 0 full bottles and 1 ml more.
Progress: 99.9 %
```

### Halfway there

With these lines at the top of `water.py`:

```python
goal_ml = 2500
drunk_ml = 1250
bottle_ml = 1000
```

Command:

```bash
python3 water.py
```

Output:

```text
Goal: 2500 ml
Drunk so far: 1250 ml
Still to drink: 1250 ml
That's 1 full bottles and 250 ml more.
Progress: 50.0 %
```

## Edge cases

### Exactly on goal

With these lines at the top of `water.py`:

```python
goal_ml = 2000
drunk_ml = 2000
bottle_ml = 500
```

Command:

```bash
python3 water.py
```

Output:

```text
Goal: 2000 ml
Drunk so far: 2000 ml
Still to drink: 0 ml
That's 0 full bottles and 0 ml more.
Progress: 100.0 %
```

### Over the goal (never negative)

With these lines at the top of `water.py`:

```python
goal_ml = 2000
drunk_ml = 2600
bottle_ml = 500
```

Command:

```bash
python3 water.py
```

Output:

```text
Goal: 2000 ml
Drunk so far: 2600 ml
Still to drink: 0 ml
That's 0 full bottles and 0 ml more.
Progress: 130.0 %
```

### Bottle bigger than what's left

With these lines at the top of `water.py`:

```python
goal_ml = 2000
drunk_ml = 1900
bottle_ml = 750
```

Command:

```bash
python3 water.py
```

Output:

```text
Goal: 2000 ml
Drunk so far: 1900 ml
Still to drink: 100 ml
That's 0 full bottles and 100 ml more.
Progress: 95.0 %
```

## Invalid input

### A bottle of 0 ml

dividing by zero crashes

With these lines at the top of `water.py`:

```python
goal_ml = 2000
drunk_ml = 750
bottle_ml = 0
```

Command:

```bash
python3 water.py
```

Output:

```text
(nothing)
```

Exit code `1`. Last error line: `ZeroDivisionError: integer division or modulo by zero`

### A goal of 0 ml

the percentage divides by zero

With these lines at the top of `water.py`:

```python
goal_ml = 0
drunk_ml = 500
bottle_ml = 500
```

Command:

```bash
python3 water.py
```

Output:

```text
(nothing)
```

Exit code `1`. Last error line: `ZeroDivisionError: division by zero`
