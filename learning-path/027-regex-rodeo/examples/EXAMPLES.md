# Examples: 027 Regex Rodeo

Each case calls one function from `rodeo.py`.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

| Case | Call | Result |
|------|------|--------|
| A simple metric name | `is_metric_name('push-ups')` | `True` |
| A date shape | `looks_like_date('2026-12-07')` | `True` |
| A color in capitals | `parse_color('A1B2C3')` | `'#a1b2c3'` |
| A color with # and spaces | `parse_color('  #7a6ff0 ')` | `'#7a6ff0'` |
| Afternoon time | `parse_time('8:05pm')` | `'20:05'` |
| Time with a dot | `parse_time('7.30')` | `'07:30'` |
| Numbers in a sentence | `find_numbers('Ran 5.2 km, then -3 degrees')` | `[5.2, -3.0]` |

## Edge cases

| Case | Call | Result |
|------|------|--------|
| Midnight | `parse_time('12:30 am')` | `'00:30'` |
| Noon | `parse_time('12:00pm')` | `'12:00'` |
| Longest allowed name (30 characters) | `is_metric_name('abcdefghijklmnopqrstuvwxyz0123')` | `True` |
| A date shape that isn't a real date | `looks_like_date('2026-99-99')` | `True` |
| No numbers | `find_numbers('no numbers here')` | `[]` |

## Invalid input

| Case | Call | Result |
|------|------|--------|
| Name with a capital | `is_metric_name('Water')` | `False` |
| Name starting with a digit | `is_metric_name('2fast')` | `False` |
| Too short for a color | `parse_color('#abc')` | `None` |
| Not hex | `parse_color('#ggg000')` | `None` |
| Hour 13 with pm | `parse_time('13:00pm')` | `None` |
| Minutes over 59 | `parse_time('9:75')` | `None` |
