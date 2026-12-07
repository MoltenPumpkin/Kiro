# Examples: 012 Modules Moving Day

Each case sets `boxes` and `van_capacity` at the top of `planner.py` and compares everything it prints. These outputs must stay exactly the same through your refactor.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

### The example move

With these lines at the top of `planner.py`:

```python
boxes = [['books', 18], ['kitchen', 12], ['clothes', 7], ['lamp', 3]]
van_capacity = 30
```

Command:

```bash
python3 planner.py
```

Output:

```text
LABELS
Box 1: BOOKS (18 kg) [HEAVY]
Box 2: KITCHEN (12 kg)
Box 3: CLOTHES (7 kg)
Box 4: LAMP (3 kg)
Total: 40 kg
Heaviest: books (18 kg)
Front door: Box 1: BOOKS (18 kg) [HEAVY]
Trips needed: 2
Trip 1: books, kitchen
Trip 2: clothes, lamp
```

### A small flat

With these lines at the top of `planner.py`:

```python
boxes = [['plants', 6], ['games', 4]]
van_capacity = 20
```

Command:

```bash
python3 planner.py
```

Output:

```text
LABELS
Box 1: PLANTS (6 kg)
Box 2: GAMES (4 kg)
Total: 10 kg
Heaviest: plants (6 kg)
Front door: Box 1: PLANTS (6 kg)
Trips needed: 1
Trip 1: plants, games
```

### Lots of heavy boxes

With these lines at the top of `planner.py`:

```python
boxes = [['records', 22], ['tools', 25], ['books', 18], ['desk', 28]]
van_capacity = 50
```

Command:

```bash
python3 planner.py
```

Output:

```text
LABELS
Box 1: RECORDS (22 kg) [HEAVY]
Box 2: TOOLS (25 kg) [HEAVY]
Box 3: BOOKS (18 kg) [HEAVY]
Box 4: DESK (28 kg) [HEAVY]
Total: 93 kg
Heaviest: desk (28 kg)
Front door: Box 4: DESK (28 kg) [HEAVY]
Trips needed: 2
Trip 1: records, tools
Trip 2: books, desk
```

### A tiny van

With these lines at the top of `planner.py`:

```python
boxes = [['a', 5], ['b', 5], ['c', 5], ['d', 5]]
van_capacity = 10
```

Command:

```bash
python3 planner.py
```

Output:

```text
LABELS
Box 1: A (5 kg)
Box 2: B (5 kg)
Box 3: C (5 kg)
Box 4: D (5 kg)
Total: 20 kg
Heaviest: a (5 kg)
Front door: Box 1: A (5 kg)
Trips needed: 2
Trip 1: a, b
Trip 2: c, d
```

### Heaviest box last

With these lines at the top of `planner.py`:

```python
boxes = [['socks', 1], ['shoes', 4], ['fridge', 16]]
van_capacity = 40
```

Command:

```bash
python3 planner.py
```

Output:

```text
LABELS
Box 1: SOCKS (1 kg)
Box 2: SHOES (4 kg)
Box 3: FRIDGE (16 kg) [HEAVY]
Total: 21 kg
Heaviest: fridge (16 kg)
Front door: Box 3: FRIDGE (16 kg) [HEAVY]
Trips needed: 1
Trip 1: socks, shoes, fridge
```

## Edge cases

### No boxes at all

With these lines at the top of `planner.py`:

```python
boxes = []
van_capacity = 30
```

Command:

```bash
python3 planner.py
```

Output:

```text
No boxes to move.
```

### A box that exactly fills the van

With these lines at the top of `planner.py`:

```python
boxes = [['sofa', 30], ['cushion', 2]]
van_capacity = 30
```

Command:

```bash
python3 planner.py
```

Output:

```text
LABELS
Box 1: SOFA (30 kg) [HEAVY]
Box 2: CUSHION (2 kg)
Total: 32 kg
Heaviest: sofa (30 kg)
Front door: Box 1: SOFA (30 kg) [HEAVY]
Trips needed: 2
Trip 1: sofa
Trip 2: cushion
```

### Two equally heavy boxes

With these lines at the top of `planner.py`:

```python
boxes = [['left', 20], ['right', 20]]
van_capacity = 25
```

Command:

```bash
python3 planner.py
```

Output:

```text
LABELS
Box 1: LEFT (20 kg) [HEAVY]
Box 2: RIGHT (20 kg) [HEAVY]
Total: 40 kg
Heaviest: left (20 kg)
Front door: Box 1: LEFT (20 kg) [HEAVY]
Trips needed: 2
Trip 1: left
Trip 2: right
```

## Invalid input

### A box heavier than the van

With these lines at the top of `planner.py`:

```python
boxes = [['piano', 250], ['stool', 5]]
van_capacity = 30
```

Command:

```bash
python3 planner.py
```

Output:

```text
LABELS
Box 1: PIANO (250 kg) [HEAVY]
Box 2: STOOL (5 kg)
Total: 255 kg
Heaviest: piano (250 kg)
Front door: Box 1: PIANO (250 kg) [HEAVY]
piano is too heavy for the van!
Trips needed: 1
Trip 1: stool
```

### A van with no space

With these lines at the top of `planner.py`:

```python
boxes = [['mug', 1]]
van_capacity = 0
```

Command:

```bash
python3 planner.py
```

Output:

```text
LABELS
Box 1: MUG (1 kg)
Total: 1 kg
Heaviest: mug (1 kg)
Front door: Box 1: MUG (1 kg)
mug is too heavy for the van!
Trips needed: 0
```
