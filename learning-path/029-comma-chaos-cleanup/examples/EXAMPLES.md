# Examples: 029 Comma Chaos Cleanup

Each case writes `members.csv`, runs `python3 roster.py members.csv cleaned.csv`, and checks the message and the exact contents of `cleaned.csv`.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

### A tidy roster

File `members.csv` before running:

```
name,email,joined
bob ray,BOB@example.com,2024-02-01
ana lee,ana@example.com,2023-09-12
```

Command:

```bash
python3 roster.py members.csv cleaned.csv
```

Output:

```text
Cleaned 2 members (skipped 0).
```

File `cleaned.csv` afterwards:

```
name,email,joined
Ana Lee,ana@example.com,2023-09-12
Bob Ray,bob@example.com,2024-02-01
```

### A comma inside a name

File `members.csv` before running:

```
name,email,joined
"  smith, jr. ",JR@Example.com,2024-05-01
```

Command:

```bash
python3 roster.py members.csv cleaned.csv
```

Output:

```text
Cleaned 1 members (skipped 0).
```

File `cleaned.csv` afterwards:

```
name,email,joined
"Smith, Jr.",jr@example.com,2024-05-01
```

### Quotes inside a name

File `members.csv` before running:

```
name,email,joined
"ada ""countess"" lovelace",ada@example.com,1843-07-01
zed,z@example.com,2025-01-01
```

Command:

```bash
python3 roster.py members.csv cleaned.csv
```

Output:

```text
Cleaned 2 members (skipped 0).
```

File `cleaned.csv` afterwards:

```
name,email,joined
"Ada ""Countess"" Lovelace",ada@example.com,1843-07-01
Zed,z@example.com,2025-01-01
```

### Columns in a different order

File `members.csv` before running:

```
joined,email,name
2022-03-03, kim@example.com ,kim park
```

Command:

```bash
python3 roster.py members.csv cleaned.csv
```

Output:

```text
Cleaned 1 members (skipped 0).
```

File `cleaned.csv` afterwards:

```
name,email,joined
Kim Park,kim@example.com,2022-03-03
```

### Windows line endings

File `members.csv` before running:

```
name,email,joined
lee,lee@example.com,2024-01-01
abe,abe@example.com,2024-01-02
```

Command:

```bash
python3 roster.py members.csv cleaned.csv
```

Output:

```text
Cleaned 2 members (skipped 0).
```

File `cleaned.csv` afterwards:

```
name,email,joined
Abe,abe@example.com,2024-01-02
Lee,lee@example.com,2024-01-01
```

## Edge cases

### Blank lines are ignored

File `members.csv` before running:

```
name,email,joined

mo,mo@example.com,2024-04-04
```

Command:

```bash
python3 roster.py members.csv cleaned.csv
```

Output:

```text
Cleaned 1 members (skipped 0).
```

File `cleaned.csv` afterwards:

```
name,email,joined
Mo,mo@example.com,2024-04-04
```

### A row without a name is skipped

File `members.csv` before running:

```
name,email,joined
 ,ghost@example.com,2024-01-01
viv,viv@example.com,2024-01-01
```

Command:

```bash
python3 roster.py members.csv cleaned.csv
```

Output:

```text
Cleaned 1 members (skipped 1).
```

File `cleaned.csv` afterwards:

```
name,email,joined
Viv,viv@example.com,2024-01-01
```

### A short row

File `members.csv` before running:

```
name,email,joined
sam
```

Command:

```bash
python3 roster.py members.csv cleaned.csv
```

Output:

```text
Cleaned 1 members (skipped 0).
```

File `cleaned.csv` afterwards:

```
name,email,joined
Sam,,
```

## Invalid input

### No name column

File `members.csv` before running:

```
player,email
ana,ana@example.com
```

Command:

```bash
python3 roster.py members.csv cleaned.csv
```

Output:

```text
(nothing)
```

Exit code `1`. Last error line: `members.csv needs a name column`

File `cleaned.csv` afterwards:

```
(the file does not exist)
```

### The file doesn't exist

Command:

```bash
python3 roster.py members.csv cleaned.csv
```

Output:

```text
(nothing)
```

Exit code `1`. Last error line: `Can't find members.csv`

File `cleaned.csv` afterwards:

```
(the file does not exist)
```

### An empty file

File `members.csv` before running:

```

```

Command:

```bash
python3 roster.py members.csv cleaned.csv
```

Output:

```text
(nothing)
```

Exit code `1`. Last error line: `members.csv needs a name column`

File `cleaned.csv` afterwards:

```
(the file does not exist)
```
