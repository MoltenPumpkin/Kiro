# Examples: 013 Exception Expedition

Function cases call `parse_steps` from `expedition.py`. Program cases run the step log and type one answer per line.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

| Case | Call | Result |
|------|------|--------|
| A plain number | `parse_steps('12000')` | `12000` |
| Commas | `parse_steps('12,000')` | `12000` |
| Spaces around | `parse_steps(' 7 ')` | `7` |

### Three days of walking

Command:

```bash
python3 expedition.py
```

You type (each line ends with Enter):

```
8000
12,500
6000
done
```

Output:

```text
Steps today (or done):   Logged 8000. Total: 8000
Steps today (or done):   Logged 12500. Total: 20500
Steps today (or done):   Logged 6000. Total: 26500
Steps today (or done): Expedition over: 3 days, 26500 steps, 8833 a day on average.
```

### A typo, then the real number

Command:

```bash
python3 expedition.py
```

You type (each line ends with Enter):

```
twelve
12000
done
```

Output:

```text
Steps today (or done):   Oops: 'twelve' is not a whole number. Try again.
Steps today (or done):   Logged 12000. Total: 12000
Steps today (or done): Expedition over: 1 days, 12000 steps, 12000 a day on average.
```

## Edge cases

| Case | Call | Result |
|------|------|--------|
| Zero steps is fine | `parse_steps('0')` | `0` |

### Done straight away

Command:

```bash
python3 expedition.py
```

You type (each line ends with Enter):

```
DONE
```

Output:

```text
Steps today (or done): No days logged.
```

### The input runs out without done

Command:

```bash
python3 expedition.py
```

You type (each line ends with Enter):

```
5000
7000
```

Output:

```text
Steps today (or done):   Logged 5000. Total: 5000
Steps today (or done):   Logged 7000. Total: 12000
Steps today (or done): Expedition over: 2 days, 12000 steps, 6000 a day on average.
```

## Invalid input

| Case | Call | Result |
|------|------|--------|
| A word | `parse_steps('twelve')` | raises `ValueError` |
| A negative number | `parse_steps('-5')` | raises `ValueError` |
| A decimal | `parse_steps('3.5')` | raises `ValueError` |
| Nothing typed | `parse_steps('')` | raises `ValueError` |

### Every kind of mistake

Command:

```bash
python3 expedition.py
```

You type (each line ends with Enter):

```
lots
-40

9000
done
```

Output:

```text
Steps today (or done):   Oops: 'lots' is not a whole number. Try again.
Steps today (or done):   Oops: steps can't be negative. Try again.
Steps today (or done):   Oops: '' is not a whole number. Try again.
Steps today (or done):   Logged 9000. Total: 9000
Steps today (or done): Expedition over: 1 days, 9000 steps, 9000 a day on average.
```
