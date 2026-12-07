# Examples: 003 Name Tag Nebula

Each case changes the crew data at the top of `badge.py`, runs it, and compares the whole badge.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

### Ada the navigator

With these lines at the top of `badge.py`:

```python
name = '  ada lovelace '
role = 'navigator'
crew_id = 42
oxygen = 0.875
```

Command:

```bash
python3 badge.py
```

Output:

```text
+------------------------------+
| NEBULA STATION CREW BADGE    |
| Name:   ADA LOVELACE         |
| Role:   Navigator            |
| ID:     #0042                |
| Oxygen: 87.5%                |
| Call sign: ADA-42            |
+------------------------------+
```

### Grace the engineer

With these lines at the top of `badge.py`:

```python
name = 'grace hopper'
role = 'chief engineer'
crew_id = 7
oxygen = 0.92
```

Command:

```bash
python3 badge.py
```

Output:

```text
+------------------------------+
| NEBULA STATION CREW BADGE    |
| Name:   GRACE HOPPER         |
| Role:   Chief Engineer       |
| ID:     #0007                |
| Oxygen: 92.0%                |
| Call sign: GRA-7             |
+------------------------------+
```

### Already in capitals

With these lines at the top of `badge.py`:

```python
name = 'KATHERINE JOHNSON'
role = 'PILOT'
crew_id = 1969
oxygen = 0.5
```

Command:

```bash
python3 badge.py
```

Output:

```text
+------------------------------+
| NEBULA STATION CREW BADGE    |
| Name:   KATHERINE JOHNSON    |
| Role:   Pilot                |
| ID:     #1969                |
| Oxygen: 50.0%                |
| Call sign: KAT-1969          |
+------------------------------+
```

### Messy role spacing

With these lines at the top of `badge.py`:

```python
name = 'Alan'
role = '   botanist'
crew_id = 314
oxygen = 0.333
```

Command:

```bash
python3 badge.py
```

Output:

```text
+------------------------------+
| NEBULA STATION CREW BADGE    |
| Name:   ALAN                 |
| Role:   Botanist             |
| ID:     #0314                |
| Oxygen: 33.3%                |
| Call sign: ALA-314           |
+------------------------------+
```

### A short name

With these lines at the top of `badge.py`:

```python
name = 'jo'
role = 'cook'
crew_id = 12
oxygen = 0.75
```

Command:

```bash
python3 badge.py
```

Output:

```text
+------------------------------+
| NEBULA STATION CREW BADGE    |
| Name:   JO                   |
| Role:   Cook                 |
| ID:     #0012                |
| Oxygen: 75.0%                |
| Call sign: JO-12             |
+------------------------------+
```

## Edge cases

### A very long name is cut to 20

With these lines at the top of `badge.py`:

```python
name = 'maximilian alexander von humboldt'
role = 'geographer'
crew_id = 7
oxygen = 0.6
```

Command:

```bash
python3 badge.py
```

Output:

```text
+------------------------------+
| NEBULA STATION CREW BADGE    |
| Name:   MAXIMILIAN ALEXANDER |
| Role:   Geographer           |
| ID:     #0007                |
| Oxygen: 60.0%                |
| Call sign: MAX-7             |
+------------------------------+
```

### Full oxygen and ID 0

With these lines at the top of `badge.py`:

```python
name = 'zero'
role = 'intern'
crew_id = 0
oxygen = 1.0
```

Command:

```bash
python3 badge.py
```

Output:

```text
+------------------------------+
| NEBULA STATION CREW BADGE    |
| Name:   ZERO                 |
| Role:   Intern               |
| ID:     #0000                |
| Oxygen: 100.0%               |
| Call sign: ZER-0             |
+------------------------------+
```

### Empty name

With these lines at the top of `badge.py`:

```python
name = ''
role = 'stowaway'
crew_id = 99
oxygen = 0.0
```

Command:

```bash
python3 badge.py
```

Output:

```text
+------------------------------+
| NEBULA STATION CREW BADGE    |
| Name:                        |
| Role:   Stowaway             |
| ID:     #0099                |
| Oxygen: 0.0%                 |
| Call sign: -99               |
+------------------------------+
```

## Invalid input

### ID given as text

`:04d` needs a number

With these lines at the top of `badge.py`:

```python
name = 'ada'
role = 'navigator'
crew_id = '42'
oxygen = 0.875
```

Command:

```bash
python3 badge.py
```

Output:

```text
(nothing)
```

Exit code `1`. Last error line: `ValueError: Unknown format code 'd' for object of type 'str'`

### Oxygen given as a word

`:.1%` needs a number

With these lines at the top of `badge.py`:

```python
name = 'ada'
role = 'navigator'
crew_id = 42
oxygen = 'full'
```

Command:

```bash
python3 badge.py
```

Output:

```text
(nothing)
```

Exit code `1`. Last error line: `ValueError: Unknown format code '%' for object of type 'str'`
