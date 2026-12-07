# 055 · Map, Filter, Reduce Farm

**Unit 6: Browser foundations** · Assignment 55 of 100 · Type: **Extend** · Time: about 45 minutes

## Mission

The farm keeps an egg log: one record per hen per day. Farmer Jo can
already total the eggs and list the hens. Now Jo wants the eggs per hen,
the days a hen laid, the first record for a hen, and a "best hen of the
week" trophy. Write them with JavaScript's array methods, no `for` loops.

## What you'll learn

- Arrays of objects, JavaScript's everyday data shape.
- `map` (change each), `filter` (keep some), `find` (first match) and
  `reduce` (combine all into one).
- `Object.entries`, spread (`...`) and `new Set`.
- Sorting with a compare function.

## Why it matters

Kiro's page gets JSON arrays from the API and reshapes them with exactly
these methods. Search `web/js/` for `.map(`, `.filter(` and `.reduce(`:
the overview, the charts and the Entries table all use them. They're the
JavaScript cousins of the comprehensions you wrote in assignment 15.

## The concept

```javascript
const cakes = [
    { name: "lemon", slices: 8, vegan: false },
    { name: "carrot", slices: 10, vegan: true },
    { name: "chocolate", slices: 12, vegan: true },
];

cakes.map((cake) => cake.name);              // ["lemon", "carrot", "chocolate"]
cakes.filter((cake) => cake.vegan);          // the carrot and chocolate cakes
cakes.find((cake) => cake.slices > 9);       // the carrot cake (the first match)
cakes.find((cake) => cake.slices > 99);      // undefined (no match)
cakes.reduce((total, cake) => total + cake.slices, 0);   // 30
```

`reduce(step, start)` walks the array carrying a value: it starts at
`start`, and `step(carried, item)` returns the next carried value. Carrying
an **object** builds a tally:

```javascript
const perFlavour = cakes.reduce((tally, cake) => {
    tally[cake.name] = (tally[cake.name] ?? 0) + cake.slices;
    return tally;
}, {});
```

`??` means "if the left side is `null` or `undefined`, use the right".
`Object.entries({ a: 1, b: 2 })` gives `[["a", 1], ["b", 2]]`.
`[...new Set(list)]` removes repeats. `list.sort((a, b) => a - b)` sorts
numbers, and `a.localeCompare(b)` compares text; `.sort()` changes the
array in place, so sort a copy (`[...list]`) of anything you were given.

## Your tasks

`starter/eggs.js` has `totalEggs` and `hens`. Add, each without a `for`
loop:

1. `eggsPerHen(log)`: `{ hen: total eggs, ... }` (`reduce`).
2. `daysLaid(log, hen)`: the days that hen laid at least one egg, sorted,
   each once (`filter`, `map`, `Set`).
3. `firstRecord(log, hen)`: the hen's first record in the log, or `null`
   (`find`).
4. `bestHen(log, days)`: the hen with the most eggs on those days, or
   `null` if nobody laid any. On a tie, the name first in A–Z.

## Done when

All 11 cases in `examples/EXAMPLES.md` pass. Three of them (with the
sample log in the examples):

| Call | Result |
|------|--------|
| `eggsPerHen(sample)` | `{"Henrietta": 5, "Clucky": 4, "Dot": 2}` |
| `firstRecord(sample, "Zelda")` | `null` |
| `bestHen([], ["2026-12-01"])` | `null` |

```bash
node --test tests/
```

## Stretch goal

Write `streak(log, hen)`, the most days in a row the hen laid (reuse the
idea from assignment 23).

## Reflect

- Rewrite `totalEggs` with `reduce`. Which version reads better?
- Why sort a copy instead of the array you were given?

## Hints

<details><summary>Hint 1</summary>

`daysLaid`: `log.filter((r) => r.hen === hen && r.eggs > 0).map((r) =>
r.day)`, then `[...new Set(days)].sort()`.

</details>

<details><summary>Hint 2</summary>

`firstRecord`: `find` returns `undefined` for no match. `?? null` turns
that into `null`.

</details>

<details><summary>Hint 3</summary>

`bestHen`: `eggsPerHen(log.filter((r) => days.includes(r.day)))`, then
`Object.entries(...)`, keep those with more than 0, sort by eggs (most
first) then name, and return the first name (or `null`).

</details>
