# Examples: 081 CSV Column Detective

Most cases call one function from `detective.py`. The `run` cases run `python3 detective.py FILE` on a file written just for the case.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

| Case | Call | Result |
|------|------|--------|
| Semicolons | `pick_delimiter('Day;Glasses;Comment')` | `';'` |
| Reading a table | `read_table('Day;Glasses\n2026-12-01;3\n\n2026-12-02;5\n')` | `[['Day', 'Glasses'], [['2026-12-01', '3'], ['2026-12-02', '5']]]` |
| A US-style date | `looks_like_date('12/7/2026')` | `True` |
| A date and time | `looks_like_date('2026-12-07 08:30')` | `True` |
| Thousands and decimals | `looks_like_number('1,234.5')` | `True` |
| A Strava export | `guess_source(['Activity ID', 'Activity Date', 'Activity Name', 'Activity Type', 'Distance'])` | `'strava'` |
| Guessing from the cells | `guess_columns(['A', 'B', 'C'], [['2026-12-01', 'walk', '3'], ['2026-12-02', 'run', '5.5'], ['2026-12-03', 'walk', '4']])` | `{'date': 0, 'value': 2, 'notes': None}` |

### The water file

File `water.csv` before running:

```
Day;Glasses;Comment
2026-12-01;3;
2026-12-02;5;hot day
2026-12-03;4;
```

Command:

```bash
python3 detective.py water.csv
```

Output:

```text
Source: table
Delimiter: semicolon
Columns: Day, Glasses, Comment
Date: column 1 (Day)
Value: column 2 (Glasses)
Notes: column 3 (Comment)
Rows: 3
```

## Edge cases

| Case | Call | Result |
|------|------|--------|
| A tie goes to commas | `pick_delimiter('a;b,c')` | `','` |
| One blank cell in five | `guess_columns(['Day', 'Mood', 'Steps'], [['2026-12-01', 'ok', '5,200'], ['2026-12-02', 'good', ''], ['2026-12-03', 'meh', '3,100'], ['2026-12-04', 'good', '8,000'], ['2026-12-05', 'ok', '4,500']])` | `{'date': 0, 'value': 2, 'notes': None}` |
| A Garmin header with the value word taken | `guess_columns(['Activity Type', 'Date', 'Title', 'Total Time', 'Calories'], [['Running', '2026-12-01 07:00:00', 'Morning run', '00:31:10', '320']])` | `{'date': 1, 'value': 3, 'notes': None}` |

### Tabs and a byte-order mark

File `sleep.csv` before running:

```
﻿When	Hours	Memo
2026-12-05	7.5	late film
2026-12-06	8	
```

Command:

```bash
python3 detective.py sleep.csv
```

Output:

```text
Source: table
Delimiter: tab
Columns: When, Hours, Memo
Date: column 1 (When)
Value: column 2 (Hours)
Notes: column 3 (Memo)
Rows: 2
```

## Invalid input

| Case | Call | Result |
|------|------|--------|
| Not a real date | `looks_like_date('2026-02-30')` | `False` |
| A number with a unit | `looks_like_number('12 km')` | `False` |

### Only a header

File `empty.csv` before running:

```
Date,Value

,
```

Command:

```bash
python3 detective.py empty.csv
```

Output:

```text
(nothing)
```

Exit code `1`. Last error line: `detective: This CSV has no rows of data.`

### No file

Command:

```bash
python3 detective.py missing.csv
```

Output:

```text
(nothing)
```

Exit code `1`. Last error line: `detective: can't read missing.csv`
