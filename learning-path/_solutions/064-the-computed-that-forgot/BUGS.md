# Bugs in 064 The Computed That Forgot

There were **3** bugs, all in `src/components/ShoppingCart.vue`.

## Bug 1: a count worked out once

- **Where:** `const count = items.value.reduce(...)`.
- **What happened:** that line runs once, when the component is created, and
  stores a plain number. Nothing tells it to run again, so `.count` showed
  the starting number forever (DevTools shows `count` as a plain number, not
  a computed).
- **Fix:** `const count = computed(() => items.value.reduce(...));`. In the
  template it still reads `{{ count }}`.
- **Cases that show it:** "Adding one more", "Removing an item".

## Bug 2: a watcher that triggers itself

- **Where:** the gift watcher.
- **What happened:** whenever the total was $20 or more it pushed another
  sticker. Pushing changes `items`, which the watcher watches (deeply), so
  it ran again, and pushed again... until Vue stopped it with "Maximum
  recursive updates exceeded", leaving a pile of stickers.
- **Fix:** only change `items` when it's needed: push a gift only if there
  isn't one, and filter only if there is. Then the second run changes
  nothing and the loop ends.
- **Cases that show it:** "Over $20 at the start", "Going over $20",
  "Dropping back under $20".

## Bug 3: quantities as text

- **Where:** `<input v-model="item.qty" ...>`.
- **What happened:** an input's value is always text, so after typing `3`
  the quantity was `"3"`, and `+` made it `"3" + 1` = `"31"`. (The total
  looked right, because `*` turns text into numbers. DevTools shows `"3"` in
  quotes.)
- **Fix:** `v-model.number="item.qty"`.
- **Cases that show it:** "Typing a quantity".
