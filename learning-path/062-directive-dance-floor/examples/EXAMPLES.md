# Examples: 062 Directive Dance Floor

Each case mounts your `DanceFloor.vue` with a list of dancers as its `dancers` prop. `classes` lists an element's classes; `props` gives the component a new list, as a parent would.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

### A clear winner

Steps, and what each check found:

```text
mount src/components/DanceFloor.vue with props {"dancers": [{"name": "Ana", "color": "#e84393", "score": 7, "energy": 3}, {"name": "Bo", "color": "#0984e3", "score": 9, "energy": 2}, {"name": "Cy", "color": "#00b894", "score": 4, "energy": 5}]}
texts .tile .name   ->   ["Ana", "Bo", "Cy"]
texts .spotlight .name   ->   ["Bo"]
count .star   ->   1
text .leader   ->   "Top dancer: Bo (9)"
```

### Tile colours

Steps, and what each check found:

```text
mount src/components/DanceFloor.vue with props {"dancers": [{"name": "Ana", "color": "#e84393", "score": 7, "energy": 3}, {"name": "Bo", "color": "#0984e3", "score": 9, "energy": 2}]}
style .tile background   ->   "rgb(232, 67, 147)"
texts .tile .score   ->   ["7", "9"]
```

### Resting dancers

Steps, and what each check found:

```text
mount src/components/DanceFloor.vue with props {"dancers": [{"name": "Ana", "color": "#e84393", "score": 7, "energy": 0}, {"name": "Bo", "color": "#0984e3", "score": 2, "energy": 2}, {"name": "Cy", "color": "#00b894", "score": 4, "energy": 0}]}
texts .resting .name   ->   ["Ana", "Cy"]
classes .tile   ->   ["resting", "spotlight", "tile"]
```

### The star sits in the spotlight

Steps, and what each check found:

```text
mount src/components/DanceFloor.vue with props {"dancers": [{"name": "Ana", "color": "#e84393", "score": 7, "energy": 3}, {"name": "Bo", "color": "#0984e3", "score": 2, "energy": 2}]}
text .spotlight .star   ->   "★"
text .spotlight   ->   "★Ana7"
```

### The spotlight moves

Steps, and what each check found:

```text
mount src/components/DanceFloor.vue with props {"dancers": [{"name": "Ana", "color": "#e84393", "score": 7, "energy": 3}, {"name": "Bo", "color": "#0984e3", "score": 2, "energy": 2}]}
texts .spotlight .name   ->   ["Ana"]
props {"dancers": [{"name": "Ana", "color": "#e84393", "score": 7, "energy": 3}, {"name": "Bo", "color": "#0984e3", "score": 12, "energy": 2}]}
texts .spotlight .name   ->   ["Bo"]
text .leader   ->   "Top dancer: Bo (12)"
```

## Edge cases

### A tie

Steps, and what each check found:

```text
mount src/components/DanceFloor.vue with props {"dancers": [{"name": "Ana", "color": "#e84393", "score": 9, "energy": 3}, {"name": "Bo", "color": "#0984e3", "score": 9, "energy": 2}]}
texts .spotlight .name   ->   ["Ana"]
count .star   ->   1
```

### Everyone on zero

Steps, and what each check found:

```text
mount src/components/DanceFloor.vue with props {"dancers": [{"name": "Ana", "color": "#e84393", "score": 0, "energy": 3}, {"name": "Bo", "color": "#0984e3", "score": 0, "energy": 2}]}
count .spotlight   ->   0
count .star   ->   0
text .leader   ->   "Nobody's dancing yet."
```

### An empty floor

Steps, and what each check found:

```text
mount src/components/DanceFloor.vue with props {"dancers": []}
count .tile   ->   0
text .empty   ->   "The floor is empty."
count .leader   ->   0
```

### A tired winner

Steps, and what each check found:

```text
mount src/components/DanceFloor.vue with props {"dancers": [{"name": "Ana", "color": "#e84393", "score": 8, "energy": 0}]}
classes .tile   ->   ["resting", "spotlight", "tile"]
text .leader   ->   "Top dancer: Ana (8)"
```

## Invalid input

### Negative scores

Steps, and what each check found:

```text
mount src/components/DanceFloor.vue with props {"dancers": [{"name": "Ana", "color": "#e84393", "score": -3, "energy": 1}, {"name": "Bo", "color": "#0984e3", "score": -1, "energy": 1}]}
count .spotlight   ->   0
text .leader   ->   "Nobody's dancing yet."
```

### No list at all

Steps, and what each check found:

```text
mount src/components/DanceFloor.vue
text .empty   ->   "The floor is empty."
count .leader   ->   0
warnings   ->   []
```
