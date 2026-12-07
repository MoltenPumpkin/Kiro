# Examples: 065 Component Lego Set

Each case mounts one of your components with some props. `warnings` lists the warnings Vue printed (an empty list means none).

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

### A four-stud badge

Steps, and what each check found:

```text
mount src/components/BrickBadge.vue with props {"color": "#d62828", "studs": 4}
count .badge .stud   ->   4
style .badge background   ->   "rgb(214, 40, 40)"
warnings   ->   []
```

### Studs by default

Steps, and what each check found:

```text
mount src/components/BrickBadge.vue with props {"color": "#277da1"}
count .stud   ->   2
```

### A card

Steps, and what each check found:

```text
mount src/components/BrickCard.vue with props {"brick": {"name": "Red 2x4", "color": "#d62828", "studs": 8, "count": 12}}
text .card .name   ->   "Red 2x4"
text .card .count   ->   "x12"
count .card .badge .stud   ->   8
style .card .badge background   ->   "rgb(214, 40, 40)"
classes .card   ->   ["card"]
warnings   ->   []
```

### Out of stock

Steps, and what each check found:

```text
mount src/components/BrickCard.vue with props {"brick": {"name": "Yellow 1x1", "color": "#f9c74f", "studs": 1, "count": 0}}
text .count   ->   "Out of stock"
classes .card   ->   ["card", "out"]
```

### A compact card

Steps, and what each check found:

```text
mount src/components/BrickCard.vue with props {"brick": {"name": "Blue 1x2", "color": "#277da1", "studs": 2, "count": 3}, "compact": true}
count .name   ->   0
text .count   ->   "x3"
```

## Edge cases

### New props

Steps, and what each check found:

```text
mount src/components/BrickCard.vue with props {"brick": {"name": "Blue 1x2", "color": "#277da1", "studs": 2, "count": 3}}
props {"brick": {"name": "Blue 1x2", "color": "#277da1", "studs": 2, "count": 0}}
text .count   ->   "Out of stock"
props {"compact": true}
count .name   ->   0
```

### A brick without studs given

Steps, and what each check found:

```text
mount src/components/BrickCard.vue with props {"brick": {"name": "Mystery", "color": "#555555", "count": 1}}
count .stud   ->   2
warnings   ->   []
```

### One and eight studs

Steps, and what each check found:

```text
mount src/components/BrickBadge.vue with props {"color": "#000000", "studs": 1}
count .stud   ->   1
props {"studs": 8}
count .stud   ->   8
warnings   ->   []
```

## Invalid input

### Too many studs

Steps, and what each check found:

```text
mount src/components/BrickBadge.vue with props {"color": "#d62828", "studs": 9}
warnings   ->   ["Invalid prop: custom validator check failed for prop \"studs\"."]
```

### No colour

Steps, and what each check found:

```text
mount src/components/BrickBadge.vue with props {"studs": 2}
warnings   ->   ["Missing required prop: \"color\""]
```

### Studs as text

Steps, and what each check found:

```text
mount src/components/BrickBadge.vue with props {"color": "#d62828", "studs": "4"}
warnings   ->   ["Invalid prop: type check failed for prop \"studs\". Expected Number with value 4, got String with value \"4\"."]
```
