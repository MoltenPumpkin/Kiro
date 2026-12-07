# 075 · Toast with Undo Butter

**Unit 8: Visualization and user experience** · Assignment 75 of 100 · Type: **Build** · Time: about 70 minutes

## Mission

Every action deserves a little message, and every mistake deserves an
**Undo**. Build toasts: small messages that pop up at the bottom of the
screen, fade away after a few seconds, and can take back what you just did.
Package the logic as a **composable**, `useToast()`, so any component can
make toast. The demo is a cookie jar, naturally.

## What you'll learn

- **Composables**: reusable logic in a `useSomething()` function, sharing
  state between components.
- Timers (`setTimeout`, `clearTimeout`) that clean up after themselves.
- Undo as a function stored with the message (a **callback**).
- Testing timers with a fake clock.

## Why it matters

Kiro shows a toast after almost every action, often with Undo: logging,
deleting an entry, clearing a day. It makes the app feel safe: you can
click quickly, because a mistake is one tap from undone.

> **How Kiro does it.** `toast(message, { undo, error })` in
> `web/js/store.js` sets `state.toast` and a timer (5 s, or 8 s for
> errors); `web/js/components/Toast.js` shows it, and its Undo button runs
> the stored function once. Kiro shows one toast at a time; yours will
> stack up to three.

## The concept

A **composable** is a function, by convention named `useX`, that uses
Vue's reactivity and returns what a component needs. Define the state
**outside** the function and every caller shares it; inside, and each
caller gets its own:

```javascript
// useCounter.js
import { ref } from "vue";

const count = ref(0);                 // shared by everyone who calls useCounter()

export function useCounter() {
  function bump() {
    count.value += 1;
  }
  return { count, bump };
}
```

```vue
<script setup>
import { useCounter } from "../composables/useCounter.js";
const { count, bump } = useCounter();
</script>
```

**Timers.** `setTimeout(fn, ms)` returns an id; `clearTimeout(id)` cancels
it. If something can be removed early (closed by hand, undone), cancel its
timer, or it fires later on something that's gone.

**Undo** is just a function kept with the message:

```javascript
const before = total.value;
total.value = 0;
show("Cleared", { undo: () => { total.value = before; } });
```

The checks use a fake clock: `tick 4000` jumps 4 seconds ahead instantly.

## Your tasks

`App.vue` (the cookie jar) is written and already calls `useToast()`. Build:

1. **`src/composables/useToast.js`**: `useToast()` returns `{ toasts, show,
   dismiss, undo }`, sharing one list of toasts:
   - `show(message, { undo, error, timeout })`: adds `{ id, message, undo,
     error }` (ids 1, 2, 3...), removed automatically after `timeout` ms
     (default 4000, or 8000 for errors). Returns the id. A message that's
     empty or only spaces is ignored (returns `null`). At most 3 toasts:
     a fourth pushes out the oldest.
   - `dismiss(id)`: removes that toast (and cancels its timer). Unknown
     ids are ignored.
   - `undo(id)`: removes the toast and runs its `undo` function, once.
2. **`src/components/ToastStack.vue`**: a `<div class="toasts"
   role="status">` with, per toast, `<div class="toast">` (plus `error`
   for errors) holding `<span class="toast-text">`, an `Undo` button
   `.undo` (only if it has an undo), and a `×` button `.close` with
   `aria-label="Dismiss"`.

## Done when

All 11 cases in `examples/EXAMPLES.md` pass. Three of them:

| Steps | Found |
|-------|-------|
| Eat a cookie | `.toast-text` is `Ate a cookie`; `.jar` is `4 cookies in the jar` |
| Eat, wait 4 seconds | no `.toast` |
| Eat, Undo | `.jar` is `5 cookies in the jar`; no `.toast` |

```bash
npm test
```

## Stretch goal

Pause a toast's timer while the mouse is over it, and restart it when the
mouse leaves, so people have time to read and press Undo.

## Reflect

- What would change if `toasts` were defined inside `useToast()`?
- Why must `dismiss` cancel the timer?

## Hints

<details><summary>Hint 1</summary>

```javascript
const toasts = ref([]);
let nextId = 1;

export function useToast() {
  function show(message, options = {}) { ... }
  function dismiss(id) { ... }
  function undo(id) { ... }
  return { toasts, show, dismiss, undo };
}
```

</details>

<details><summary>Hint 2</summary>

Keep each toast's timer id in a `Map` from toast id to timer id (outside
`useToast`), so `dismiss` can `clearTimeout(timers.get(id))`.

</details>

<details><summary>Hint 3</summary>

For "at most 3": after pushing, `while (toasts.value.length > 3)
dismiss(toasts.value[0].id);`. In `undo(id)`, find the toast first, then
dismiss it, then call `toast.undo?.()`.

</details>
