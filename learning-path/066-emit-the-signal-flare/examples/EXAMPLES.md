# Examples: 066 Emit the Signal Flare

Each case mounts one of your components. `emitted NAME` lists every `NAME` event the mounted component sent, each as a list of what came with it (`[]` means it sent nothing).

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

### A scout fires

Steps, and what each check found:

```text
mount src/components/ScoutCard.vue with props {"scout": {"name": "Ana", "sector": 3}}
click .fire
emitted flare   ->   [[{"name": "Ana", "sector": 3}]]
count .cancel   ->   0
```

### A scout cancels

Steps, and what each check found:

```text
mount src/components/ScoutCard.vue with props {"scout": {"name": "Ana", "sector": 3}, "active": true}
attr .fire disabled   ->   ""
text .cancel   ->   "Cancel flare"
click .cancel
emitted cancel   ->   [["Ana"]]
```

### The base sees a flare

Steps, and what each check found:

```text
mount src/components/RescueBase.vue
click .scout:nth-child(1) .fire
text .alert   ->   "1 flare up"
texts .log li   ->   ["Ana fired a flare in sector 3"]
texts .scout.active .name   ->   ["Ana"]
count .cancel   ->   1
```

### Two flares, one cancelled

Steps, and what each check found:

```text
mount src/components/RescueBase.vue
click .scout:nth-child(1) .fire
click .scout:nth-child(3) .fire
text .alert   ->   "2 flares up"
click .scout:nth-child(1) .cancel
text .alert   ->   "1 flare up"
texts .log li   ->   ["Ana fired a flare in sector 3", "Cy fired a flare in sector 8", "Ana cancelled the flare"]
emitted all-clear   ->   []
```

### All clear

Steps, and what each check found:

```text
mount src/components/RescueBase.vue
click .scout:nth-child(2) .fire
click .scout:nth-child(2) .cancel
text .alert   ->   "No flares up"
texts .log li   ->   ["Bo fired a flare in sector 5", "Bo cancelled the flare"]
emitted all-clear   ->   [[]]
```

### Steering the search

Steps, and what each check found:

```text
mount src/components/RescueBase.vue
text .sector-now   ->   "Searching sector 1"
click .next
click .next
text .sector-now   ->   "Searching sector 3"
text .sector   ->   "3"
```

## Edge cases

### The picker on its own

Steps, and what each check found:

```text
mount src/components/SectorPicker.vue with props {"modelValue": 3}
text .sector   ->   "3"
click .next
emitted update:modelValue   ->   [[4]]
```

### A flare goes up again

Steps, and what each check found:

```text
mount src/components/RescueBase.vue
click .scout:nth-child(1) .fire
click .scout:nth-child(1) .cancel
click .scout:nth-child(1) .fire
text .alert   ->   "1 flare up"
emitted all-clear   ->   [[]]
```

## Invalid input

### Past the last sector

Steps, and what each check found:

```text
mount src/components/SectorPicker.vue with props {"modelValue": 9}
click .next
emitted update:modelValue   ->   []
```

### Before the first sector

Steps, and what each check found:

```text
mount src/components/RescueBase.vue
click .prev
text .sector-now   ->   "Searching sector 1"
```

### Firing twice

the Fire button is disabled while the flare is up

Steps, and what each check found:

```text
mount src/components/RescueBase.vue
click .scout:nth-child(1) .fire
click .scout:nth-child(1) .fire
text .alert   ->   "1 flare up"
count .log li   ->   1
```
