# Examples: 019 The Command-Line Kitchen

Each case runs `kitchen.py` with some arguments. For errors, the check compares the exit code and the last line printed to the error stream.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

### Bake a layer cake

Command:

```bash
python3 kitchen.py bake cake --layers 3
```

Output:

```text
Baking a 3-layer cake.
```

### Bake with the default layers

Command:

```bash
python3 kitchen.py bake pie
```

Output:

```text
Baking a 1-layer pie.
```

### Boil water

Command:

```bash
python3 kitchen.py boil 8
```

Output:

```text
Boiling water for 8 minutes.
```

### Boil salted water

Command:

```bash
python3 kitchen.py boil 10 --salt
```

Output:

```text
Boiling salted water for 10 minutes.
```

### A table's order

Command:

```bash
python3 kitchen.py order soup salad --table 4
```

Output:

```text
Table 4 ordered: soup, salad.
```

## Edge cases

### The option can come first

Command:

```bash
python3 kitchen.py order --table 12 pancakes
```

Output:

```text
Table 12 ordered: pancakes.
```

### A dish name with spaces (quoted)

Command:

```bash
python3 kitchen.py order 'fish and chips' --table 1
```

Output:

```text
Table 1 ordered: fish and chips.
```

### Zero layers

Command:

```bash
python3 kitchen.py bake cake --layers 0
```

Output:

```text
(nothing)
```

Exit code `1`. Last error line: `A cake needs at least 1 layer.`

## Invalid input

### Layers aren't a number

Command:

```bash
python3 kitchen.py bake cake --layers abc
```

Output:

```text
(nothing)
```

Exit code `2`. Last error line: `kitchen.py bake: error: argument --layers: invalid int value: 'abc'`

### Order without a table

Command:

```bash
python3 kitchen.py order soup
```

Output:

```text
(nothing)
```

Exit code `2`. Last error line: `kitchen.py order: error: the following arguments are required: --table`

### No command at all

Command:

```bash
python3 kitchen.py
```

Output:

```text
(nothing)
```

Exit code `2`. Last error line: `kitchen.py: error: the following arguments are required: command`
