# Examples: 075 Toast with Undo Butter

Each case mounts the cookie jar (`App.vue`) with a fake clock: `tick 4000` jumps 4 seconds ahead. `call FILE useToast.show [...]` calls one of your composable's functions directly, as any component could.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

### Eating a cookie

Mounted with a fake clock (`tick` moves it on, in milliseconds).

Steps, and what each check found:

```text
mount src/App.vue
click .eat
text .jar   ->   "4 cookies in the jar"
texts .toast-text   ->   ["Ate a cookie"]
count .toast .undo   ->   1
attr .toast .close aria-label   ->   "Dismiss"
```

### It fades after 4 seconds

Mounted with a fake clock (`tick` moves it on, in milliseconds).

Steps, and what each check found:

```text
mount src/App.vue
click .eat
tick 3999
count .toast   ->   1
tick 1
count .toast   ->   0
```

### Undo

Mounted with a fake clock (`tick` moves it on, in milliseconds).

Steps, and what each check found:

```text
mount src/App.vue
click .eat
click .undo
text .jar   ->   "5 cookies in the jar"
count .toast   ->   0
tick 5000
text .jar   ->   "5 cookies in the jar"
```

### No undo for washing up

Mounted with a fake clock (`tick` moves it on, in milliseconds).

Steps, and what each check found:

```text
mount src/App.vue
click .wash
texts .toast-text   ->   ["Washed up"]
count .undo   ->   0
```

### Closing one

Mounted with a fake clock (`tick` moves it on, in milliseconds).

Steps, and what each check found:

```text
mount src/App.vue
click .wash
click .eat
click .toast:first-child .close
texts .toast-text   ->   ["Ate a cookie"]
tick 4000
count .toast   ->   0
```

## Edge cases

### Three at most

Mounted with a fake clock (`tick` moves it on, in milliseconds).

Steps, and what each check found:

```text
mount src/App.vue
click .wash
click .eat
click .bake
click .eat
texts .toast-text   ->   ["Ate a cookie", "Baked six cookies", "Ate a cookie"]
text .jar   ->   "9 cookies in the jar"
```

### Undoing an older toast

Mounted with a fake clock (`tick` moves it on, in milliseconds).

Steps, and what each check found:

```text
mount src/App.vue
click .eat
tick 2000
click .bake
text .jar   ->   "10 cookies in the jar"
click .toast:first-child .undo
text .jar   ->   "11 cookies in the jar"
texts .toast-text   ->   ["Baked six cookies"]
tick 2000
texts .toast-text   ->   ["Baked six cookies"]
tick 2000
count .toast   ->   0
```

### An error stays longer

Mounted with a fake clock (`tick` moves it on, in milliseconds).

Steps, and what each check found:

```text
mount src/App.vue with props {"cookies": 0}
click .eat
classes .toast   ->   ["error", "toast"]
count .undo   ->   0
tick 4000
count .toast   ->   1
tick 4000
count .toast   ->   0
```

### Your own timeout

Mounted with a fake clock (`tick` moves it on, in milliseconds).

Steps, and what each check found:

```text
mount src/App.vue
call src/composables/useToast.js useToast.show ["Quick!", {"timeout": 500}]
texts .toast-text   ->   ["Quick!"]
tick 500
count .toast   ->   0
```

## Invalid input

### An empty message

Mounted with a fake clock (`tick` moves it on, in milliseconds).

Steps, and what each check found:

```text
mount src/App.vue
call src/composables/useToast.js useToast.show ["   "]
call src/composables/useToast.js useToast.show [""]
count .toast   ->   0
```

### Dismissing a toast that isn't there

Mounted with a fake clock (`tick` moves it on, in milliseconds).

Steps, and what each check found:

```text
mount src/App.vue
click .wash
call src/composables/useToast.js useToast.dismiss [99]
call src/composables/useToast.js useToast.undo [99]
texts .toast-text   ->   ["Washed up"]
```
