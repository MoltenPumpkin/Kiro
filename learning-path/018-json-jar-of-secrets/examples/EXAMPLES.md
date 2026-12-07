# Examples: 018 The JSON Jar of Secrets

Each case may start with a `scores.json`, runs `jar.py`, types commands, and checks the output and the file afterwards. Cases that add a score show the bug.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

### The first score creates the file

Command:

```bash
python3 jar.py
```

You type (each line ends with Enter):

```
add ana 50
quit
```

Output:

```text
The jar holds 0 scores. Commands: add NAME SCORE, show, best, reload, quit
> New best for ana: 50
> 
```

File `scores.json` afterwards:

```
{
  "ana": 50
}
```

### Add, then reload

File `scores.json` before running:

```
{"ana": 40}
```

Command:

```bash
python3 jar.py
```

You type (each line ends with Enter):

```
add ana 50
reload
show
quit
```

Output:

```text
The jar holds 1 scores. Commands: add NAME SCORE, show, best, reload, quit
> New best for ana: 50
> Reloaded 1 scores.
> 1. ana 50
> 
```

File `scores.json` afterwards:

```
{
  "ana": 50
}
```

### Several players, sorted by name in the file

Command:

```bash
python3 jar.py
```

You type (each line ends with Enter):

```
add zoe 30
add ana 45
add max 45
show
best
quit
```

Output:

```text
The jar holds 0 scores. Commands: add NAME SCORE, show, best, reload, quit
> New best for zoe: 30
> New best for ana: 45
> New best for max: 45
> 1. ana 45
2. max 45
3. zoe 30
> Best: ana with 45
> 
```

File `scores.json` afterwards:

```
{
  "ana": 45,
  "max": 45,
  "zoe": 30
}
```

### A lower score doesn't replace the best

File `scores.json` before running:

```
{"bo": 80}
```

Command:

```bash
python3 jar.py
```

You type (each line ends with Enter):

```
add bo 60
show
quit
```

Output:

```text
The jar holds 1 scores. Commands: add NAME SCORE, show, best, reload, quit
> bo's best is still 80
> 1. bo 80
> 
```

File `scores.json` afterwards:

```
{
  "bo": 80
}
```

### Reading a saved jar

File `scores.json` before running:

```
{
  "ana": 12,
  "bo": 99
}
```

Command:

```bash
python3 jar.py
```

You type (each line ends with Enter):

```
show
best
quit
```

Output:

```text
The jar holds 2 scores. Commands: add NAME SCORE, show, best, reload, quit
> 1. bo 99
2. ana 12
> Best: bo with 99
> 
```

File `scores.json` afterwards:

```
{
  "ana": 12,
  "bo": 99
}
```

## Edge cases

### An empty jar

Command:

```bash
python3 jar.py
```

You type (each line ends with Enter):

```
show
best
quit
```

Output:

```text
The jar holds 0 scores. Commands: add NAME SCORE, show, best, reload, quit
> The jar is empty.
> No scores yet.
> 
```

File `scores.json` afterwards:

```
(the file does not exist)
```

### Names are stored in lowercase

Command:

```bash
python3 jar.py
```

You type (each line ends with Enter):

```
add ANA 10
add ana 5
quit
```

Output:

```text
The jar holds 0 scores. Commands: add NAME SCORE, show, best, reload, quit
> New best for ana: 10
> ana's best is still 10
> 
```

File `scores.json` afterwards:

```
{
  "ana": 10
}
```

### A score of zero

Command:

```bash
python3 jar.py
```

You type (each line ends with Enter):

```
add cat 0
reload
show
quit
```

Output:

```text
The jar holds 0 scores. Commands: add NAME SCORE, show, best, reload, quit
> New best for cat: 0
> Reloaded 1 scores.
> 1. cat 0
> 
```

File `scores.json` afterwards:

```
{
  "cat": 0
}
```

## Invalid input

### A damaged file

File `scores.json` before running:

```
{'ana': 40}
```

Command:

```bash
python3 jar.py
```

You type (each line ends with Enter):

```
show
quit
```

Output:

```text
scores.json is damaged; starting fresh.
The jar holds 0 scores. Commands: add NAME SCORE, show, best, reload, quit
> The jar is empty.
> 
```

File `scores.json` afterwards:

```
{'ana': 40}
```

### Bad add commands

Command:

```bash
python3 jar.py
```

You type (each line ends with Enter):

```
add ana
add ana lots
add ana -5
fly
quit
```

Output:

```text
The jar holds 0 scores. Commands: add NAME SCORE, show, best, reload, quit
> Use: add NAME SCORE (a whole number)
> Use: add NAME SCORE (a whole number)
> Use: add NAME SCORE (a whole number)
> Unknown command: fly
> 
```

File `scores.json` afterwards:

```
(the file does not exist)
```
