# 068 · The Pinia That Didn't Share

**Unit 7: Vue 3 with the full toolchain** · Assignment 68 of 100 · Type: **Debug** (3 bugs) · Time: about 70 minutes

## Mission

The step tracker has three widgets: a badge in the corner, a counter with
buttons, and a meter that fills towards your goal. They're meant to share
one **Pinia store**, so a click in one shows in all three. Instead, the
badge is missing, and the meter and the counter don't agree. Find the **3**
bugs.

## What you'll learn

- **Pinia**: a store shared by the whole app, with `defineStore`.
- A store's **state**, **getters** (worked-out values) and **actions**
  (functions that change it).
- `storeToRefs`: taking values out of a store without losing reactivity.
- Seeing stores in Vue DevTools.

## Why it matters

Some data belongs to the whole page: Kiro's list of metrics is used by the
Today page, the Insights page and the metric editor. Passing it down
through props and back up through events would be a mess. A store holds it
once, and everyone reads the same copy.

> **How Kiro does it.** `web/js/store.js` is a hand-made store: one
> `reactive({...})` object, `state`, plus functions such as `loadTrackers()`
> and `toast()` that change it. Pinia is the official, bigger version of
> that idea, with DevTools support and per-app instances.

## The concept

```javascript
// src/stores/library.js
import { defineStore } from "pinia";

export const useLibraryStore = defineStore("library", {   // "library": the store's id
  state: () => ({ books: [], limit: 3 }),                 // a function returning the start
  getters: {
    full: (state) => state.books.length >= state.limit,  // like computed
  },
  actions: {
    borrow(title) {                                       // `this` is the store
      if (!this.full) this.books.push(title);
    },
  },
});
```

In a component:

```javascript
import { storeToRefs } from "pinia";
import { useLibraryStore } from "../stores/library.js";

const library = useLibraryStore();       // the SAME store everywhere in the app
library.borrow("Matilda");
const { books, full } = storeToRefs(library);   // refs that stay live
```

In a template, `library.books` and `library.full` work directly.

Traps:

- **Destructuring** a store (`const { books } = library`) copies the values
  *at that moment*: they never update. Use `storeToRefs`, or write
  `library.books`.
- A store is identified by its **id**. Two `defineStore` calls with
  different ids are two different stores, even if the code is the same.
- Getters written as arrow functions get **no `this`**. Use the `state`
  argument (`(state) => ...`), or a normal `function` if it needs other
  getters.

`main.js` installs Pinia with `app.use(createPinia())`. In the DevTools
panel (assignment 64), the **Pinia** tab shows every store and its state.

## Your tasks

1. `npm install`, `npm run dev`. Open the Console and DevTools' Pinia tab,
   and click around.
2. Run `npm test`.
3. Find and fix the **3** bugs. They're in `src/stores/` and
   `src/components/`. `src/stores/steps.js` is the store everyone should
   share.

## Done when

All 11 cases in `examples/EXAMPLES.md` pass. Three of them:

| Steps | Found |
|-------|-------|
| the page opens | `.badge` is `0 steps · 0%`; no errors |
| click `+1000` | `.badge` `1000 steps · 10%`, `.meter-text` `10% of 10000` |
| set the goal to 5000, then `+1000` | `.meter-text` is `20% of 5000` |

```bash
npm test
```

## Stretch goal

Remember the steps and goal across page reloads: in `main.js`, use
`pinia.use(...)` with a small plugin, or `store.$subscribe(...)` to save to
`localStorage`.

## Reflect

- Which bug would DevTools' Pinia tab have shown straight away?
- When should data live in a store, and when in a component?

## Hints

<details><summary>Hint 1</summary>

Start with the error in the Console: which file, and what is `undefined`?

</details>

<details><summary>Hint 2</summary>

In the Pinia tab, how many stores are there? How many should there be?
Check every `import` of a store.

</details>

<details><summary>Hint 3</summary>

The badge reads `steps` and `percent` once. `const { steps, percent } =
storeToRefs(useStepsStore());` keeps them live.

</details>
