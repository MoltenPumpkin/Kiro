# Examples: 008 The Dictionary of Moods

Each case sets the `week` list at the top of `moods.py`, runs it, and types today's mood. The cases with repeated moods in the week are the ones that trigger the bug.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

### Happy, three times this week

With these lines at the top of `moods.py`:

```python
week = ['happy', 'sad', 'happy', 'sleepy', 'excited', 'happy', 'angry']
```

Command:

```bash
python3 moods.py
```

You type (each line ends with Enter):

```
happy
```

Output:

```text
How do you feel today? happy: (^_^)
Write down what made today good.
This week:
  happy: 3
  sad: 1
  sleepy: 1
  excited: 1
  angry: 1
Most common: happy
```

### Capitals and spaces are tidied

With these lines at the top of `moods.py`:

```python
week = ['sad', 'sad', 'happy']
```

Command:

```bash
python3 moods.py
```

You type (each line ends with Enter):

```
  Sad 
```

Output:

```text
How do you feel today? sad: (;_;)
Be kind to yourself. Maybe call a friend.
This week:
  sad: 2
  happy: 1
Most common: sad
```

### A sleepy week

With these lines at the top of `moods.py`:

```python
week = ['sleepy', 'sleepy', 'sleepy', 'happy', 'sleepy']
```

Command:

```bash
python3 moods.py
```

You type (each line ends with Enter):

```
sleepy
```

Output:

```text
How do you feel today? sleepy: (-_-) zzz
An early night tonight.
This week:
  sleepy: 4
  happy: 1
Most common: sleepy
```

### Excited

With these lines at the top of `moods.py`:

```python
week = ['angry', 'excited', 'excited']
```

Command:

```bash
python3 moods.py
```

You type (each line ends with Enter):

```
excited
```

Output:

```text
How do you feel today? excited: \(^o^)/
Use the energy: start something new!
This week:
  angry: 1
  excited: 2
Most common: excited
```

### Angry

With these lines at the top of `moods.py`:

```python
week = ['angry', 'happy', 'angry', 'angry', 'sad', 'happy']
```

Command:

```bash
python3 moods.py
```

You type (each line ends with Enter):

```
ANGRY
```

Output:

```text
How do you feel today? angry: (>_<)
Ten deep breaths, then a walk.
This week:
  angry: 3
  happy: 2
  sad: 1
Most common: angry
```

## Edge cases

### An empty week

With these lines at the top of `moods.py`:

```python
week = []
```

Command:

```bash
python3 moods.py
```

You type (each line ends with Enter):

```
sleepy
```

Output:

```text
How do you feel today? sleepy: (-_-) zzz
An early night tonight.
This week:
Most common: none
```

### A tie: the first one wins

With these lines at the top of `moods.py`:

```python
week = ['sad', 'happy', 'happy', 'sad']
```

Command:

```bash
python3 moods.py
```

You type (each line ends with Enter):

```
happy
```

Output:

```text
How do you feel today? happy: (^_^)
Write down what made today good.
This week:
  sad: 2
  happy: 2
Most common: sad
```

### A mood the dictionary doesn't know

With these lines at the top of `moods.py`:

```python
week = ['happy', 'hangry', 'hangry']
```

Command:

```bash
python3 moods.py
```

You type (each line ends with Enter):

```
hangry
```

Output:

```text
How do you feel today? hangry: (o_o)
A new feeling! Write it down.
This week:
  happy: 1
  hangry: 2
Most common: hangry
```

## Invalid input

### Saying nothing

With these lines at the top of `moods.py`:

```python
week = ['happy', 'sad']
```

Command:

```bash
python3 moods.py
```

You type (each line ends with Enter):

```

```

Output:

```text
How do you feel today? Say how you feel next time!
This week:
  happy: 1
  sad: 1
Most common: happy
```

### Numbers instead of a mood

With these lines at the top of `moods.py`:

```python
week = ['happy', 'happy']
```

Command:

```bash
python3 moods.py
```

You type (each line ends with Enter):

```
123
```

Output:

```text
How do you feel today? 123: (o_o)
A new feeling! Write it down.
This week:
  happy: 2
Most common: happy
```
