# Examples: 074 The Tooltip That Wouldn't Leave

Each case mounts the playground (`App.vue`). `hover` moves the mouse onto an element, `unhover` moves it off onto the page, `focus` and `blur` give and take keyboard focus. `.shown-count` counts every time a tooltip was shown.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

### Hovering a tip

Steps, and what each check found:

```text
mount src/App.vue
hover .t1
texts .tooltip .tip-line   ->   ["Water", "3 glasses"]
text .shown-count   ->   "Tooltips shown: 1"
```

### Moving off

Steps, and what each check found:

```text
mount src/App.vue
hover .t1
unhover .t1
count .tooltip   ->   0
```

### Hovering inside a button

Steps, and what each check found:

```text
mount src/App.vue
hover .t2 b
texts .tooltip .tip-line   ->   ["Run", "5 km"]
```

### From one tip to another

Steps, and what each check found:

```text
mount src/App.vue
hover .t1
hover .t2
texts .tooltip .tip-line   ->   ["Run", "5 km"]
text .shown-count   ->   "Tooltips shown: 2"
```

### Keyboard focus

Steps, and what each check found:

```text
mount src/App.vue
focus .t1
texts .tooltip .tip-line   ->   ["Water", "3 glasses"]
blur .t1
count .tooltip   ->   0
```

## Edge cases

### From one tip to nothing

Steps, and what each check found:

```text
mount src/App.vue
hover .t1
unhover .t1
hover .t3
count .tooltip   ->   0
text .shown-count   ->   "Tooltips shown: 1"
```

### Hovering the same tip again

Steps, and what each check found:

```text
mount src/App.vue
hover .t2
hover .t2 b
hover .t2
text .shown-count   ->   "Tooltips shown: 1"
```

### Off and on again

Steps, and what each check found:

```text
mount src/App.vue
check #tips false
check #tips true
hover .t1
count .tooltip   ->   1
text .shown-count   ->   "Tooltips shown: 1"
```

### Switched off

Steps, and what each check found:

```text
mount src/App.vue
check #tips false
hover .t1
count .tooltip   ->   0
text .shown-count   ->   "Tooltips shown: 0"
```

## Invalid input

### No tip

Steps, and what each check found:

```text
mount src/App.vue
hover .t3
count .tooltip   ->   0
text .shown-count   ->   "Tooltips shown: 0"
```

### An empty tip

Steps, and what each check found:

```text
mount src/App.vue
hover .t1
hover .t4
count .tooltip   ->   0
```
