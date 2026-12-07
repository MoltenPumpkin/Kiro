# Bugs in 074 The Tooltip That Wouldn't Leave

There were **3** bugs, all in `src/components/HoverTip.vue`.

## Bug 1: looking only at the innermost element

- **Where:** `show()`: `const target = event.target;`.
- **What happened:** `event.target` is the innermost element under the
  mouse. Over the bold `<b>Run</b>`, that's the `<b>`, which has no
  `data-tip`, so the tooltip hid itself instead of showing the button's.
- **Fix:** `const target = event.target.closest?.("[data-tip]");`, and
  check `target?.dataset.tip` (an empty tip still shows nothing).
- **Cases that show it:** "Hovering inside a button", "Keyboard focus
  inside a tip".

## Bug 2: listening for an event that doesn't bubble

- **Where:** `document.addEventListener("mouseleave", hide);`.
- **What happened:** `mouseleave` doesn't bubble, so `document` only hears
  it when the mouse leaves the whole page. Moving off a button never hid
  the tooltip: it got stuck.
- **Fix:** listen for `mouseout`, which bubbles (in both `onMounted` and
  `onUnmounted`).
- **Cases that show it:** "Moving off", "From one tip to nothing".

## Bug 3: removing listeners that were never added

- **Where:** `onUnmounted`: `removeEventListener("mouseover", (event) => show(event))`.
- **What happened:** each arrow function is a new function, not the `show`
  that was added, so nothing was removed. After the tooltip was switched
  off, its old `show` kept running on every hover (still counting), and
  switching it on again added a second set: each hover counted twice.
- **Fix:** remove the same functions: `removeEventListener("mouseover", show)`
  and `removeEventListener("focusin", show)`.
- **Cases that show it:** "Off and on again", "Switched off".
