# Bugs in 068 The Pinia That Didn't Share

There were **3** bugs.

## Bug 1: a getter with no `this`

- **Where:** `src/stores/steps.js`, the `percent` getter.
- **What happened:** it's an arrow function, so `this` isn't the store (in
  a module it's `undefined`). Reading `percent` threw `TypeError: Cannot
  read properties of undefined (reading 'steps')`, and the badge, which
  reads it, never appeared.
- **Fix:** use the `state` argument:
  `percent: (state) => Math.min(100, Math.round((state.steps / state.goal) * 100))`.
- **Cases that show it:** "The page opens" (the error), and every case that
  reads `.badge`.

## Bug 2: a second store

- **Where:** `src/components/GoalMeter.vue` imported `useStepsStore` from
  `../stores/stepCounter.js`, an old copy with the id `"step-counter"`.
- **What happened:** a store is identified by its id, so that was a second,
  separate store. The counter added steps to `steps`, while the meter read
  `step-counter`, which stayed at 0. DevTools' Pinia tab showed two stores.
- **Fix:** import from `../stores/steps.js`, and delete
  `src/stores/stepCounter.js` so nobody uses it again.
- **Cases that show it:** "Adding steps", "Reaching the goal", "A new goal".

## Bug 3: destructuring the store

- **Where:** `src/components/StepBadge.vue`:
  `const { steps, percent } = useStepsStore();`.
- **What happened:** destructuring copies the values at that moment into
  plain variables, so the badge stayed at `0 steps · 0%` forever.
- **Fix:** `const { steps, percent } = storeToRefs(useStepsStore());`
  (`storeToRefs` comes from `pinia`).
- **Cases that show it:** "Adding steps", "Reset", "Changing the store
  directly".
