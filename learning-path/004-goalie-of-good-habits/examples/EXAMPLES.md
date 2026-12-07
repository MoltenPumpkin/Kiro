# Examples: 004 Goalie of Good Habits

Each case changes `habit`, `goal` and `done` at the top of `goalie.py` and compares everything it prints.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

### A near miss is a save

With these lines at the top of `goalie.py`:

```python
habit = 'push-ups'
goal = 20
done = 18
```

Command:

```bash
python3 goalie.py
```

Output:

```text
Habit: push-ups
Done 18 of 20
[SAVE] So close! 2 to go.
```

### Right on goal

With these lines at the top of `goalie.py`:

```python
habit = 'push-ups'
goal = 20
done = 20
```

Command:

```bash
python3 goalie.py
```

Output:

```text
Habit: push-ups
Done 20 of 20
[GOAL] You hit your goal!
```

### More than double

With these lines at the top of `goalie.py`:

```python
habit = 'push-ups'
goal = 20
done = 45
```

Command:

```bash
python3 goalie.py
```

Output:

```text
Habit: push-ups
Done 45 of 20
[HAT TRICK] You doubled your goal!
```

### Keep playing

With these lines at the top of `goalie.py`:

```python
habit = 'pages read'
goal = 30
done = 10
```

Command:

```bash
python3 goalie.py
```

Output:

```text
Habit: pages read
Done 10 of 30
[KEEP PLAYING] 20 to go.
```

### Missed

With these lines at the top of `goalie.py`:

```python
habit = 'pages read'
goal = 30
done = 0
```

Command:

```bash
python3 goalie.py
```

Output:

```text
Habit: pages read
Done 0 of 30
[MISSED] Tomorrow is a new match.
```

## Edge cases

### Exactly 80% is a save

With these lines at the top of `goalie.py`:

```python
habit = 'squats'
goal = 20
done = 16
```

Command:

```bash
python3 goalie.py
```

Output:

```text
Habit: squats
Done 16 of 20
[SAVE] So close! 4 to go.
```

### Exactly double is a hat trick

With these lines at the top of `goalie.py`:

```python
habit = 'squats'
goal = 20
done = 40
```

Command:

```bash
python3 goalie.py
```

Output:

```text
Habit: squats
Done 40 of 20
[HAT TRICK] You doubled your goal!
```

### Just below 80%

With these lines at the top of `goalie.py`:

```python
habit = 'glasses of water'
goal = 8
done = 6
```

Command:

```bash
python3 goalie.py
```

Output:

```text
Habit: glasses of water
Done 6 of 8
[KEEP PLAYING] 2 to go.
```

## Invalid input

### A goal of zero

With these lines at the top of `goalie.py`:

```python
habit = 'push-ups'
goal = 0
done = 5
```

Command:

```bash
python3 goalie.py
```

Output:

```text
Habit: push-ups
[REF] Set a goal above zero first.
```

### Negative done

With these lines at the top of `goalie.py`:

```python
habit = 'push-ups'
goal = 20
done = -3
```

Command:

```bash
python3 goalie.py
```

Output:

```text
Habit: push-ups
[REF] Done can't be negative.
```

### Both wrong: the goal is checked first

With these lines at the top of `goalie.py`:

```python
habit = 'push-ups'
goal = -1
done = -1
```

Command:

```bash
python3 goalie.py
```

Output:

```text
Habit: push-ups
[REF] Set a goal above zero first.
```
