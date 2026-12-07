# Examples: 056 Module Moving Vans

Each case runs `node app.js` with some arguments and compares what it prints. These cases pass before AND after the refactor.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

### Totals

Command:

```bash
node app.js totals
```

Output:

```text
Henrietta    5 eggs
Clucky       4 eggs
Dot          2 eggs
```

### One hen

Command:

```bash
node app.js hen Henrietta
```

Output:

```text
Henrietta laid on: 2026-12-01, 2026-12-03
```

### Another hen

Command:

```bash
node app.js hen Clucky
```

Output:

```text
Clucky laid on: 2026-12-01, 2026-12-02, 2026-12-03
```

### Best of two days

Command:

```bash
node app.js best 2026-12-01 2026-12-02
```

Output:

```text
Best hen from 2026-12-01 to 2026-12-02: Clucky
```

### Best of the last day

Command:

```bash
node app.js best 2026-12-03 2026-12-03
```

Output:

```text
Best hen from 2026-12-03 to 2026-12-03: Henrietta
```

## Edge cases

### A hen that never laid

Command:

```bash
node app.js hen Zelda
```

Output:

```text
Zelda hasn't laid yet.
```

### Days nobody laid

Command:

```bash
node app.js best 2026-11-01 2026-11-30
```

Output:

```text
Nobody laid then.
```

### Dates the wrong way round

Command:

```bash
node app.js best 2026-12-03 2026-12-01
```

Output:

```text
Nobody laid then.
```

## Invalid input

### An unknown command

Command:

```bash
node app.js dance
```

Output:

```text
(nothing)
```

Exit code `2`. Last error line: `Usage: node app.js totals | hen NAME | best FROM TO`

### A date that isn't one

Command:

```bash
node app.js best '1 Dec' 2026-12-02
```

Output:

```text
(nothing)
```

Exit code `2`. Last error line: `Sorry: dates look like 2026-12-01`
