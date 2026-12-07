# Examples: 005 Ask the Oracle Owl

Each case runs `owl.py` and types two answers. The questions appear in the output, but the typed answers don't, which is why the output starts with both questions on one line.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

### A fine day

Command:

```bash
python3 owl.py
```

You type (each line ends with Enter):

```
7.5
2
```

Output:

```text
How many hours did you sleep? How many cups of coffee? Hoo! 7.5 hours of sleep and 2 cups of coffee.
Energy score: 85
Verdict: a fine, wise day ahead.
```

### Legendary

Command:

```bash
python3 owl.py
```

You type (each line ends with Enter):

```
9
1
```

Output:

```text
How many hours did you sleep? How many cups of coffee? Hoo! 9.0 hours of sleep and 1 cups of coffee.
Energy score: 95
Verdict: legendary owl energy.
```

### Sleepy owl

Command:

```bash
python3 owl.py
```

You type (each line ends with Enter):

```
6
0
```

Output:

```text
How many hours did you sleep? How many cups of coffee? Hoo! 6.0 hours of sleep and 0 cups of coffee.
Energy score: 60
Verdict: a sleepy owl. Nap at lunch?
```

### Back to the nest

Command:

```bash
python3 owl.py
```

You type (each line ends with Enter):

```
4
1
```

Output:

```text
How many hours did you sleep? How many cups of coffee? Hoo! 4.0 hours of sleep and 1 cups of coffee.
Energy score: 45
Verdict: go back to the nest.
```

### Legendary but too much coffee

Command:

```bash
python3 owl.py
```

You type (each line ends with Enter):

```
8
6
```

Output:

```text
How many hours did you sleep? How many cups of coffee? Hoo! 8.0 hours of sleep and 6 cups of coffee.
Energy score: 110
Verdict: legendary owl energy.
The owl hoots: too much coffee! Try water.
```

## Edge cases

### Spaces around the numbers

Command:

```bash
python3 owl.py
```

You type (each line ends with Enter):

```
 8 
 3 
```

Output:

```text
How many hours did you sleep? How many cups of coffee? Hoo! 8.0 hours of sleep and 3 cups of coffee.
Energy score: 95
Verdict: legendary owl energy.
```

### No sleep, no coffee

Command:

```bash
python3 owl.py
```

You type (each line ends with Enter):

```
0
0
```

Output:

```text
How many hours did you sleep? How many cups of coffee? Hoo! 0.0 hours of sleep and 0 cups of coffee.
Energy score: 0
Verdict: go back to the nest.
```

### Exactly 24 hours is allowed

Command:

```bash
python3 owl.py
```

You type (each line ends with Enter):

```
24
0
```

Output:

```text
How many hours did you sleep? How many cups of coffee? Hoo! 24.0 hours of sleep and 0 cups of coffee.
Energy score: 240
Verdict: legendary owl energy.
```

## Invalid input

### More hours than a day has

Command:

```bash
python3 owl.py
```

You type (each line ends with Enter):

```
25
0
```

Output:

```text
How many hours did you sleep? How many cups of coffee? Hoo! 25.0 hours of sleep and 0 cups of coffee.
The owl blinks. Nobody sleeps 25.0 hours!
```

### Negative coffee

Command:

```bash
python3 owl.py
```

You type (each line ends with Enter):

```
7
-1
```

Output:

```text
How many hours did you sleep? How many cups of coffee? Hoo! 7.0 hours of sleep and -1 cups of coffee.
The owl blinks. Negative coffee?
```

### A word instead of a number

crashes for now; assignment 13 fixes that

Command:

```bash
python3 owl.py
```

You type (each line ends with Enter):

```
lots
2
```

Output:

```text
How many hours did you sleep? 
```

Exit code `1`. Last error line: `ValueError: could not convert string to float: 'lots'`

### Half a cup

int() refuses decimals

Command:

```bash
python3 owl.py
```

You type (each line ends with Enter):

```
7
2.5
```

Output:

```text
How many hours did you sleep? How many cups of coffee? 
```

Exit code `1`. Last error line: `ValueError: invalid literal for int() with base 10: '2.5'`
