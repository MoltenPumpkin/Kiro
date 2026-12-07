# Examples: 068 The Pinia That Didn't Share

Each case mounts `App.vue` (all three widgets) with a fresh Pinia. `store FILE useX.name` reads a value from a store; `call FILE useX.action ARGS` runs one of its actions, as any other part of the app could. `errors` lists errors Vue reported.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

### The page opens

Mounted with a fresh Pinia.

Steps, and what each check found:

```text
mount src/App.vue
text .badge   ->   "0 steps · 0%"
text .counter   ->   "0 steps today"
text .meter-text   ->   "0% of 10000"
text .remaining   ->   "10000 to go"
errors   ->   []
```

### Adding steps

Mounted with a fresh Pinia.

Steps, and what each check found:

```text
mount src/App.vue
click .add-1000
text .badge   ->   "1000 steps · 10%"
text .counter   ->   "1000 steps today"
text .meter-text   ->   "10% of 10000"
style .meter-bar width   ->   "10%"
store src/stores/steps.js useStepsStore.steps   ->   1000
```

### Reaching the goal

Mounted with a fresh Pinia.

Steps, and what each check found:

```text
mount src/App.vue
click .add-5000
click .add-5000
text .meter-text   ->   "100% of 10000"
text .remaining   ->   "Goal reached!"
text .badge   ->   "10000 steps · 100%"
```

### Reset

Mounted with a fresh Pinia.

Steps, and what each check found:

```text
mount src/App.vue
click .add-5000
click .reset
text .badge   ->   "0 steps · 0%"
text .counter   ->   "0 steps today"
text .meter-text   ->   "0% of 10000"
```

### A new goal

Mounted with a fresh Pinia.

Steps, and what each check found:

```text
mount src/App.vue
fill #goal 5000
click .set-goal
click .add-1000
text .meter-text   ->   "20% of 5000"
text .badge   ->   "1000 steps · 20%"
text .remaining   ->   "4000 to go"
store src/stores/steps.js useStepsStore.goal   ->   5000
```

## Edge cases

### Changing the store directly

Mounted with a fresh Pinia.

Steps, and what each check found:

```text
mount src/App.vue
call src/stores/steps.js useStepsStore.add [2500]
text .badge   ->   "2500 steps · 25%"
text .counter   ->   "2500 steps today"
text .meter-text   ->   "25% of 10000"
```

### Going past the goal

Mounted with a fresh Pinia.

Steps, and what each check found:

```text
mount src/App.vue
click .add-5000
click .add-5000
click .add-5000
text .badge   ->   "15000 steps · 100%"
text .meter-text   ->   "100% of 10000"
text .counter   ->   "15000 steps today"
```

### The lowest goal

Mounted with a fresh Pinia.

Steps, and what each check found:

```text
mount src/App.vue
fill #goal 1000
click .set-goal
click .add-1000
text .badge   ->   "1000 steps · 100%"
count .goal-error   ->   0
```

## Invalid input

### A goal that's too small

Mounted with a fresh Pinia.

Steps, and what each check found:

```text
mount src/App.vue
fill #goal 500
click .set-goal
text .goal-error   ->   "A goal is a whole number of at least 1000 steps."
text .meter-text   ->   "0% of 10000"
```

### A goal with a fraction

Mounted with a fresh Pinia.

Steps, and what each check found:

```text
mount src/App.vue
fill #goal 2500.5
click .set-goal
text .goal-error   ->   "A goal is a whole number of at least 1000 steps."
store src/stores/steps.js useStepsStore.goal   ->   10000
```

### Taking steps away

Mounted with a fresh Pinia.

Steps, and what each check found:

```text
mount src/App.vue
call src/stores/steps.js useStepsStore.add [1000]
call src/stores/steps.js useStepsStore.add [-500]
call src/stores/steps.js useStepsStore.add ["300"]
text .badge   ->   "1000 steps · 10%"
```
