# Examples: 007 Loop-de-Loop Bakery

Each case sets the `days` and `batches` lists at the top of `bakery.py` and compares the whole report.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

### The example week

With these lines at the top of `bakery.py`:

```python
days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
batches = [12, 30, 0, 24, 18, 36, 6]
```

Command:

```bash
python3 bakery.py
```

Output:

```text
Cookie report
Mon: 12 cookies
Tue: 30 cookies
Wed: 0 cookies
Thu: 24 cookies
Fri: 18 cookies
Sat: 36 cookies
Sun: 6 cookies
Total: 126 cookies
Average: 18.0 per day
Busiest day: Sat (36)
Days off: 1
```

### A steady week

With these lines at the top of `bakery.py`:

```python
days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri']
batches = [20, 20, 20, 20, 20]
```

Command:

```bash
python3 bakery.py
```

Output:

```text
Cookie report
Mon: 20 cookies
Tue: 20 cookies
Wed: 20 cookies
Thu: 20 cookies
Fri: 20 cookies
Total: 100 cookies
Average: 20.0 per day
Busiest day: Mon (20)
Days off: 0
```

### Three days

With these lines at the top of `bakery.py`:

```python
days = ['Fri', 'Sat', 'Sun']
batches = [10, 25, 13]
```

Command:

```bash
python3 bakery.py
```

Output:

```text
Cookie report
Fri: 10 cookies
Sat: 25 cookies
Sun: 13 cookies
Total: 48 cookies
Average: 16.0 per day
Busiest day: Sat (25)
Days off: 0
```

### One huge order

With these lines at the top of `bakery.py`:

```python
days = ['Mon', 'Tue', 'Wed', 'Thu']
batches = [0, 0, 144, 0]
```

Command:

```bash
python3 bakery.py
```

Output:

```text
Cookie report
Mon: 0 cookies
Tue: 0 cookies
Wed: 144 cookies
Thu: 0 cookies
Total: 144 cookies
Average: 36.0 per day
Busiest day: Wed (144)
Days off: 3
```

### Weekend only

With these lines at the top of `bakery.py`:

```python
days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
batches = [0, 0, 0, 0, 0, 48, 60]
```

Command:

```bash
python3 bakery.py
```

Output:

```text
Cookie report
Mon: 0 cookies
Tue: 0 cookies
Wed: 0 cookies
Thu: 0 cookies
Fri: 0 cookies
Sat: 48 cookies
Sun: 60 cookies
Total: 108 cookies
Average: 15.4 per day
Busiest day: Sun (60)
Days off: 5
```

## Edge cases

### Nothing baked

With these lines at the top of `bakery.py`:

```python
days = ['Mon', 'Tue']
batches = [0, 0]
```

Command:

```bash
python3 bakery.py
```

Output:

```text
Cookie report
Mon: 0 cookies
Tue: 0 cookies
No baking this week.
Days off: 2
```

### A tie goes to the first day

With these lines at the top of `bakery.py`:

```python
days = ['Mon', 'Tue', 'Wed']
batches = [8, 30, 30]
```

Command:

```bash
python3 bakery.py
```

Output:

```text
Cookie report
Mon: 8 cookies
Tue: 30 cookies
Wed: 30 cookies
Total: 68 cookies
Average: 22.7 per day
Busiest day: Tue (30)
Days off: 0
```

### A single day

With these lines at the top of `bakery.py`:

```python
days = ['Sun']
batches = [7]
```

Command:

```bash
python3 bakery.py
```

Output:

```text
Cookie report
Sun: 7 cookies
Total: 7 cookies
Average: 7.0 per day
Busiest day: Sun (7)
Days off: 0
```

## Invalid input

### Lists of different lengths

With these lines at the top of `bakery.py`:

```python
days = ['Mon', 'Tue', 'Wed']
batches = [5, 9]
```

Command:

```bash
python3 bakery.py
```

Output:

```text
Every day needs a batch count (3 days, 2 counts).
```

### A negative count is skipped

With these lines at the top of `bakery.py`:

```python
days = ['Mon', 'Tue', 'Wed', 'Thu']
batches = [10, 12, -5, 20]
```

Command:

```bash
python3 bakery.py
```

Output:

```text
Cookie report
Mon: 10 cookies
Tue: 12 cookies
Wed: -5 cookies?! Skipped.
Thu: 20 cookies
Total: 42 cookies
Average: 14.0 per day
Busiest day: Thu (20)
Days off: 0
```
