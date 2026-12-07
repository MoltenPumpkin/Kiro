# Examples: 061 Vite Launch Pad

Each case mounts your `src/App.vue` in a pretend browser with a fake clock: `tick 1000` moves time on by one second.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

### Ready on the pad

Mounted with a fake clock (`tick` moves it on, in milliseconds).

Steps, and what each check found:

```text
mount src/App.vue
text h1   ->   "Mission control"
text .count   ->   "T-10"
text .status   ->   "Ready"
attr .launch disabled   ->   null
```

### One second after launch

Mounted with a fake clock (`tick` moves it on, in milliseconds).

Steps, and what each check found:

```text
mount src/App.vue
click .launch
text .status   ->   "Counting down..."
attr .launch disabled   ->   ""
tick 1000
text .count   ->   "T-9"
```

### Three seconds after launch

Mounted with a fake clock (`tick` moves it on, in milliseconds).

Steps, and what each check found:

```text
mount src/App.vue
click .launch
tick 3000
text .count   ->   "T-7"
```

### Liftoff

Mounted with a fake clock (`tick` moves it on, in milliseconds).

Steps, and what each check found:

```text
mount src/App.vue
click .launch
tick 10000
text .count   ->   "Liftoff!"
text .status   ->   "We have liftoff!"
attr .launch disabled   ->   null
```

### Abort

Mounted with a fake clock (`tick` moves it on, in milliseconds).

Steps, and what each check found:

```text
mount src/App.vue
click .launch
tick 4000
click .abort
text .count   ->   "T-10"
text .status   ->   "Aborted"
tick 5000
text .count   ->   "T-10"
```

## Edge cases

### One countdown on the page

Mounted with a fake clock (`tick` moves it on, in milliseconds).

Steps, and what each check found:

```text
mount src/App.vue
count .count   ->   1
count .launch   ->   1
count .abort   ->   1
```

### Launching again after liftoff

Mounted with a fake clock (`tick` moves it on, in milliseconds).

Steps, and what each check found:

```text
mount src/App.vue
click .launch
tick 10000
click .launch
text .count   ->   "T-10"
tick 1000
text .count   ->   "T-9"
```

### Time stands still before launch

Mounted with a fake clock (`tick` moves it on, in milliseconds).

Steps, and what each check found:

```text
mount src/App.vue
tick 5000
text .count   ->   "T-10"
```

## Invalid input

### Abort before launch

Mounted with a fake clock (`tick` moves it on, in milliseconds).

Steps, and what each check found:

```text
mount src/App.vue
click .abort
text .count   ->   "T-10"
text .status   ->   "Ready"
```

### Clicking Launch twice

a disabled button ignores clicks, so the count doesn't speed up

Mounted with a fake clock (`tick` moves it on, in milliseconds).

Steps, and what each check found:

```text
mount src/App.vue
click .launch
click .launch
tick 2000
text .count   ->   "T-8"
warnings   ->   []
```
