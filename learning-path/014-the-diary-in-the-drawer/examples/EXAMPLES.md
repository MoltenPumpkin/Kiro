# Examples: 014 The Diary in the Drawer

Each case may start with a `diary.txt` already in the folder, runs `diary.py`, types some commands, and checks both the output and the file afterwards.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

### The first entry creates the file

Command:

```bash
python3 diary.py
```

You type (each line ends with Enter):

```
write Found a fossil
quit
```

Output:

```text
Your diary. Commands: write TEXT, read, search WORD, count, wipe, quit
> Saved.
> Diary closed.
```

File `diary.txt` afterwards:

```
Found a fossil
```

### Reading two entries

File `diary.txt` before running:

```
Climbed the old oak.
Saw a heron by the lake.
```

Command:

```bash
python3 diary.py
```

You type (each line ends with Enter):

```
read
quit
```

Output:

```text
Your diary. Commands: write TEXT, read, search WORD, count, wipe, quit
> 1. Climbed the old oak.
2. Saw a heron by the lake.
> Diary closed.
```

File `diary.txt` afterwards:

```
Climbed the old oak.
Saw a heron by the lake.
```

### Adding to an existing diary

File `diary.txt` before running:

```
Day one.
```

Command:

```bash
python3 diary.py
```

You type (each line ends with Enter):

```
write Day two.
write Day three.
read
count
quit
```

Output:

```text
Your diary. Commands: write TEXT, read, search WORD, count, wipe, quit
> Saved.
> Saved.
> 1. Day one.
2. Day two.
3. Day three.
> 3 entries
> Diary closed.
```

File `diary.txt` afterwards:

```
Day one.
Day two.
Day three.
```

### Searching ignores capitals

File `diary.txt` before running:

```
Made pancakes.
PANCAKES again!
Went swimming.
```

Command:

```bash
python3 diary.py
```

You type (each line ends with Enter):

```
search pancakes
quit
```

Output:

```text
Your diary. Commands: write TEXT, read, search WORD, count, wipe, quit
> Found 2:
  - Made pancakes.
  - PANCAKES again!
> Diary closed.
```

File `diary.txt` afterwards:

```
Made pancakes.
PANCAKES again!
Went swimming.
```

### Wiping the diary

File `diary.txt` before running:

```
Secret 1
Secret 2
```

Command:

```bash
python3 diary.py
```

You type (each line ends with Enter):

```
wipe
YES
read
quit
```

Output:

```text
Your diary. Commands: write TEXT, read, search WORD, count, wipe, quit
> Type YES to wipe the diary: Wiped.
> The diary is empty.
> Diary closed.
```

File `diary.txt` afterwards:

```

```

## Edge cases

### Reading when there's no file yet

Command:

```bash
python3 diary.py
```

You type (each line ends with Enter):

```
read
count
quit
```

Output:

```text
Your diary. Commands: write TEXT, read, search WORD, count, wipe, quit
> The diary is empty.
> 0 entries
> Diary closed.
```

File `diary.txt` afterwards:

```
(the file does not exist)
```

### Blank lines in the file are skipped

File `diary.txt` before running:

```
First

Second
```

Command:

```bash
python3 diary.py
```

You type (each line ends with Enter):

```
read
count
quit
```

Output:

```text
Your diary. Commands: write TEXT, read, search WORD, count, wipe, quit
> 1. First
2. Second
> 2 entries
> Diary closed.
```

File `diary.txt` afterwards:

```
First

Second
```

### Search finds nothing

File `diary.txt` before running:

```
Rainy day.
```

Command:

```bash
python3 diary.py
```

You type (each line ends with Enter):

```
search sunshine
quit
```

Output:

```text
Your diary. Commands: write TEXT, read, search WORD, count, wipe, quit
> No entries mention 'sunshine'.
> Diary closed.
```

File `diary.txt` afterwards:

```
Rainy day.
```

### Wipe, then change your mind

File `diary.txt` before running:

```
Keep me.
Me too.
```

Command:

```bash
python3 diary.py
```

You type (each line ends with Enter):

```
wipe
no
quit
```

Output:

```text
Your diary. Commands: write TEXT, read, search WORD, count, wipe, quit
> Type YES to wipe the diary: Kept.
> Diary closed.
```

File `diary.txt` afterwards:

```
Keep me.
Me too.
```

## Invalid input

### Writing nothing

Command:

```bash
python3 diary.py
```

You type (each line ends with Enter):

```
write
write    
quit
```

Output:

```text
Your diary. Commands: write TEXT, read, search WORD, count, wipe, quit
> Write what?
> Write what?
> Diary closed.
```

File `diary.txt` afterwards:

```
(the file does not exist)
```

### Unknown command

File `diary.txt` before running:

```
Hello.
```

Command:

```bash
python3 diary.py
```

You type (each line ends with Enter):

```
burn
quit
```

Output:

```text
Your diary. Commands: write TEXT, read, search WORD, count, wipe, quit
> Unknown command: burn
> Diary closed.
```

File `diary.txt` afterwards:

```
Hello.
```
