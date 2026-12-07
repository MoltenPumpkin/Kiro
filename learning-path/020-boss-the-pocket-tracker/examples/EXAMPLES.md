# Examples: 020 Boss: The Pocket Tracker

Most cases start with a `tracker.json`, run one command, and check the output and the file afterwards. Every case gives `--date` or `--today`, so the results never depend on the real date.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

| Case | Call | Result |
|------|------|--------|
| Day totals for one metric | `day_totals([{'metric': 'water', 'date': '2026-12-07', 'value': 1.5}, {'metric': 'steps', 'date': '2026-12-07', 'value': 100}, {'metric': 'water', 'date': '2026-12-05', 'value': 2}, {'metric': 'water', 'date': '2026-12-07', 'value': 0.5}], 'water')` | `{'2026-12-05': 2, '2026-12-07': 2.0}` |

### The first log creates the file

Command:

```bash
python3 tracker.py log water 1.5 --date 2026-12-06
```

Output:

```text
Logged 1.5 water on 2026-12-06 (day total: 1.5).
```

File `tracker.json` afterwards:

```
{
  "entries": [
    {
      "metric": "water",
      "date": "2026-12-06",
      "value": 1.5
    }
  ]
}
```

### Adding to a day

File `tracker.json` before running:

```
{"entries": [{"metric": "water", "date": "2026-12-07", "value": 1.5}]}
```

Command:

```bash
python3 tracker.py log water 2 --date 2026-12-07
```

Output:

```text
Logged 2 water on 2026-12-07 (day total: 3.5).
```

File `tracker.json` afterwards:

```
{
  "entries": [
    {
      "metric": "water",
      "date": "2026-12-07",
      "value": 1.5
    },
    {
      "metric": "water",
      "date": "2026-12-07",
      "value": 2.0
    }
  ]
}
```

### Setting a day replaces it

File `tracker.json` before running:

```
{"entries": [{"metric": "water", "date": "2026-12-07", "value": 1.5}, {"metric": "water", "date": "2026-12-07", "value": 2}, {"metric": "water", "date": "2026-12-06", "value": 3}]}
```

Command:

```bash
python3 tracker.py log Water 1 --date 2026-12-07 --set
```

Output:

```text
Set water to 1 on 2026-12-07.
```

File `tracker.json` afterwards:

```
{
  "entries": [
    {
      "metric": "water",
      "date": "2026-12-06",
      "value": 3
    },
    {
      "metric": "water",
      "date": "2026-12-07",
      "value": 1.0
    }
  ]
}
```

### Show three days

File `tracker.json` before running:

```
{"entries": [{"metric": "water", "date": "2026-12-06", "value": 1.5}, {"metric": "steps", "date": "2026-12-05", "value": 8000}, {"metric": "steps", "date": "2026-12-07", "value": 11000}, {"metric": "steps", "date": "2026-12-07", "value": 500}]}
```

Command:

```bash
python3 tracker.py show --days 3 --today 2026-12-07
```

Output:

```text
steps
  2026-12-05  8000
  2026-12-06  -
  2026-12-07  11500
  total 19500, best 11500 on 2026-12-07
water
  2026-12-05  -
  2026-12-06  1.5
  2026-12-07  -
  total 1.5, best 1.5 on 2026-12-06
```

### Show one metric

File `tracker.json` before running:

```
{"entries": [{"metric": "water", "date": "2026-12-06", "value": 1.5}, {"metric": "steps", "date": "2026-12-07", "value": 9000}]}
```

Command:

```bash
python3 tracker.py show steps --days 2 --today 2026-12-07
```

Output:

```text
steps
  2026-12-06  -
  2026-12-07  9000
  total 9000, best 9000 on 2026-12-07
```

### Export a report

File `tracker.json` before running:

```
{"entries": [{"metric": "water", "date": "2026-12-07", "value": 2}, {"metric": "read", "date": "2026-12-06", "value": 30}]}
```

Command:

```bash
python3 tracker.py export report.txt --days 2 --today 2026-12-07
```

Output:

```text
Exported 2 metrics to report.txt.
```

File `report.txt` afterwards:

```
read
  2026-12-06  30
  2026-12-07  -
  total 30, best 30 on 2026-12-06
water
  2026-12-06  -
  2026-12-07  2
  total 2, best 2 on 2026-12-07
```

## Edge cases

### Nothing logged yet

Command:

```bash
python3 tracker.py show --today 2026-12-07
```

Output:

```text
Nothing logged yet.
```

### Nothing in the window

File `tracker.json` before running:

```
{"entries": [{"metric": "water", "date": "2026-11-01", "value": 2}]}
```

Command:

```bash
python3 tracker.py show --days 2 --today 2026-12-07
```

Output:

```text
water
  2026-12-06  -
  2026-12-07  -
  nothing in these 2 days
```

### A tie for best goes to the earlier day

File `tracker.json` before running:

```
{"entries": [{"metric": "read", "date": "2026-12-05", "value": 20}, {"metric": "read", "date": "2026-12-07", "value": 20}]}
```

Command:

```bash
python3 tracker.py show --days 3 --today 2026-12-07
```

Output:

```text
read
  2026-12-05  20
  2026-12-06  -
  2026-12-07  20
  total 40, best 20 on 2026-12-05
```

## Invalid input

### A date in the wrong format

Command:

```bash
python3 tracker.py log water 2 --date 07/12/2026
```

Output:

```text
(nothing)
```

Exit code `1`. Last error line: `error: dates look like 2026-12-07`

File `tracker.json` afterwards:

```
(the file does not exist)
```

### A value that isn't a number

Command:

```bash
python3 tracker.py log water lots --date 2026-12-07
```

Output:

```text
(nothing)
```

Exit code `2`. Last error line: `tracker.py log: error: argument value: invalid float value: 'lots'`

File `tracker.json` afterwards:

```
(the file does not exist)
```

### A metric with no name

Command:

```bash
python3 tracker.py log '  ' 2 --date 2026-12-07
```

Output:

```text
(nothing)
```

Exit code `1`. Last error line: `error: a metric needs a name`

File `tracker.json` afterwards:

```
(the file does not exist)
```

### An unknown metric

File `tracker.json` before running:

```
{"entries": [{"metric": "water", "date": "2026-12-07", "value": 2}]}
```

Command:

```bash
python3 tracker.py show yoga --today 2026-12-07
```

Output:

```text
No entries for 'yoga'.
```
