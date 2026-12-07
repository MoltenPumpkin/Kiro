# Examples: 076 Keyboard-Only Quest

Each case mounts `LightsGame.vue`, sometimes with its own `start` board (1 on, 0 off), and presses lights by clicking them. These cases pass before AND after the refactor.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

### The starting board

Steps, and what each check found:

```text
mount src/components/LightsGame.vue
count .light   ->   25
count .light.on   ->   9
text .moves   ->   "Moves: 0"
count .won   ->   0
```

### The middle of a dark board

Steps, and what each check found:

```text
mount src/components/LightsGame.vue with props {"start": [[0, 0, 0], [0, 0, 0], [0, 0, 1]]}
click .row:nth-child(2) .light:nth-child(2)
count .light.on   ->   6
classes .row:nth-child(1) .light:nth-child(2)   ->   ["light", "on"]
classes .row:nth-child(1) .light:nth-child(1)   ->   ["light"]
text .moves   ->   "Moves: 1"
```

### Winning

Steps, and what each check found:

```text
mount src/components/LightsGame.vue with props {"start": [[1, 1, 0], [1, 0, 0], [0, 0, 0]]}
click .row:nth-child(1) .light:nth-child(1)
count .light.on   ->   0
text .won   ->   "All dark. You win!"
text .moves   ->   "Moves: 1"
```

### Solving the starting board

Steps, and what each check found:

```text
mount src/components/LightsGame.vue
click .row:nth-child(2) .light:nth-child(2)
click .row:nth-child(4) .light:nth-child(5)
count .light.on   ->   0
text .won   ->   "All dark. You win!"
text .moves   ->   "Moves: 2"
```

### New game

Steps, and what each check found:

```text
mount src/components/LightsGame.vue
click .row:nth-child(1) .light:nth-child(1)
click .again
count .light.on   ->   9
text .moves   ->   "Moves: 0"
```

## Edge cases

### A corner

Steps, and what each check found:

```text
mount src/components/LightsGame.vue with props {"start": [[0, 0, 0], [0, 0, 0], [0, 0, 1]]}
click .row:nth-child(3) .light:nth-child(3)
count .light.on   ->   2
```

### Pressing twice undoes it

Steps, and what each check found:

```text
mount src/components/LightsGame.vue with props {"start": [[0, 1], [1, 0]]}
click .row:nth-child(1) .light:nth-child(2)
click .row:nth-child(1) .light:nth-child(2)
count .light.on   ->   2
text .moves   ->   "Moves: 2"
```

### A long thin board

Steps, and what each check found:

```text
mount src/components/LightsGame.vue with props {"start": [[1, 1, 0, 0, 0, 0]]}
count .light   ->   6
click .light:nth-child(1)
count .light.on   ->   0
text .won   ->   "All dark. You win!"
```

## Invalid input

### Pressing after winning

Steps, and what each check found:

```text
mount src/components/LightsGame.vue with props {"start": [[1, 1, 0], [1, 0, 0], [0, 0, 0]]}
click .row:nth-child(1) .light:nth-child(1)
click .row:nth-child(2) .light:nth-child(2)
count .light.on   ->   0
text .moves   ->   "Moves: 1"
```

### A board that starts dark

Steps, and what each check found:

```text
mount src/components/LightsGame.vue with props {"start": [[0, 0], [0, 0]]}
text .won   ->   "All dark. You win!"
click .light
text .moves   ->   "Moves: 0"
```

### An empty board

Steps, and what each check found:

```text
mount src/components/LightsGame.vue with props {"start": []}
count .light   ->   0
text .won   ->   "All dark. You win!"
```
