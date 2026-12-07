# Examples: 010 Boss: Habit Hamster HQ

Function cases call one function from `hamster_hq.py`. Program cases set `HABITS`, run the whole check-in and type one answer per habit.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

| Case | Call | Result |
|------|------|--------|
| A bar most of the way | `progress_bar(18, 20)` | `'[#########-]'` |
| A save | `verdict(16, 20)` | `'SAVE'` |
| One report line | `report_line('water', 6, 8)` | `'water      [#######---]   6/8   KEEP GOING'` |
| Wider bar | `progress_bar(1, 4, width=20)` | `'[#####---------------]'` |

### The example day

With these lines at the top of `hamster_hq.py`:

```python
HABITS = {'water': 8, 'push-ups': 20, 'pages': 10}
```

Command:

```bash
python3 hamster_hq.py
```

You type (each line ends with Enter):

```
6
20
0
```

Output:

```text
How many water today? How many push-ups today? How many pages today? 
Hammy's report
water      [#######---]   6/8   KEEP GOING
push-ups   [##########]  20/20  GOAL
pages      [----------]   0/10  MISSED
Goals met: 1 of 3
Overall: 68%
Nice work. Squeak!
```

### A perfect day

With these lines at the top of `hamster_hq.py`:

```python
HABITS = {'steps': 8000, 'stretch': 1}
```

Command:

```bash
python3 hamster_hq.py
```

You type (each line ends with Enter):

```
9500
1
```

Output:

```text
How many steps today? How many stretch today? 
Hammy's report
steps      [##########] 9500/8000 GOAL
stretch    [##########]   1/1   GOAL
Goals met: 2 of 2
Overall: 100%
Squeak! Perfect day!
```

## Edge cases

| Case | Call | Result |
|------|------|--------|
| Way past the goal: the bar stays full | `progress_bar(45, 20)` | `'[##########]'` |
| Exactly double | `verdict(40, 20)` | `'HAT TRICK'` |

### A day of nothing

With these lines at the top of `hamster_hq.py`:

```python
HABITS = {'water': 8, 'pages': 10}
```

Command:

```bash
python3 hamster_hq.py
```

You type (each line ends with Enter):

```
0
0
```

Output:

```text
How many water today? How many pages today? 
Hammy's report
water      [----------]   0/8   MISSED
pages      [----------]   0/10  MISSED
Goals met: 0 of 2
Overall: 0%
Tomorrow is a new day.
```

## Invalid input

### A word instead of a number

With these lines at the top of `hamster_hq.py`:

```python
HABITS = {'water': 8, 'pages': 10}
```

Command:

```bash
python3 hamster_hq.py
```

You type (each line ends with Enter):

```
lots
10
```

Output:

```text
How many water today?   Hammy only understands whole numbers. Counting 0.
How many pages today? 
Hammy's report
water      [----------]   0/8   MISSED
pages      [##########]  10/10  GOAL
Goals met: 1 of 2
Overall: 56%
Nice work. Squeak!
```

### A negative number

the minus sign isn't a digit

With these lines at the top of `hamster_hq.py`:

```python
HABITS = {'water': 8}
```

Command:

```bash
python3 hamster_hq.py
```

You type (each line ends with Enter):

```
-3
```

Output:

```text
How many water today?   Hammy only understands whole numbers. Counting 0.

Hammy's report
water      [----------]   0/8   MISSED
Goals met: 0 of 1
Overall: 0%
Tomorrow is a new day.
```

### A decimal

With these lines at the top of `hamster_hq.py`:

```python
HABITS = {'water': 8}
```

Command:

```bash
python3 hamster_hq.py
```

You type (each line ends with Enter):

```
2.5
```

Output:

```text
How many water today?   Hammy only understands whole numbers. Counting 0.

Hammy's report
water      [----------]   0/8   MISSED
Goals met: 0 of 1
Overall: 0%
Tomorrow is a new day.
```
