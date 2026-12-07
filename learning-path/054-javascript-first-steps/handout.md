# 054 · JavaScript First Steps

**Unit 6: Browser foundations** · Assignment 54 of 100 · Type: **Build** · Time: about 40 minutes

## Mission

Remember Hammy's water bottle maths from assignment 2? Browsers don't run
Python, so to put it on a web page it has to speak **JavaScript**. Port the
water maths to JavaScript, function by function, and run it with Node.js.

## What you'll learn

- JavaScript basics next to their Python twins: `const` and `let`,
  functions and **arrow functions**, `if`, `Math`, **template literals**.
- Objects (`{ full: 2, extraMl: 250 }`) and `throw`.
- Running JavaScript with **Node.js**, and **ES modules** with `export`.
- The built-in test runner: `node --test`.

## Why it matters

Everything in Kiro's `web/js/` folder is JavaScript: the browser runs it
to draw the page, and `web/js/util.js` is full of small functions like the
ones you'll write today (look at `formatValue` and `todayText`).

## The concept

JavaScript and Python share most ideas, with different spelling:

| Python | JavaScript |
|--------|------------|
| `total = 3` | `const total = 3;` (never reassigned) or `let total = 3;` |
| `def add(a, b):` + indented body | `function add(a, b) { return a + b; }` |
| `lambda x: x * 2` | `(x) => x * 2` (an **arrow function**) |
| `f"{n} ml"` | `` `${n} ml` `` (a **template literal**, in backticks) |
| `max(0, n)`, `n // 2`, `n % 2` | `Math.max(0, n)`, `Math.floor(n / 2)`, `n % 2` |
| `{"full": 2}` | `{ full: 2 }` (an **object**) |
| `raise ValueError("...")` | `throw new RangeError("...");` |
| `print(...)` | `console.log(...)` |
| `None`, `True` | `null`, `true` |

Blocks use `{ }` instead of indentation, and statements end with `;`.
Use `const` by default and `let` only when the value changes. Compare
with `===` (three equals signs: no surprising conversions).

```javascript
export function boxesNeeded(eggs, perBox) {
    if (perBox <= 0) {
        throw new RangeError("a box must hold something");
    }
    const full = Math.floor(eggs / perBox);
    return { full, loose: eggs % perBox };   // { full: full, loose: ... }
}
```

`export` makes a function available to other files (assignment 56 goes
deeper). The folder's `package.json` says `"type": "module"`, which tells
Node these files are modules. Run a script with `node run-water.js`.

## Your tasks

Write these in `starter/water.js` (all amounts in ml):

1. `leftMl(goal, drunk)`: what's still to drink, never below 0.
2. `bottles(left, bottle)`: `{ full, extraMl }`, the full bottles and the
   rest.
3. `percent(drunk, goal)`: progress, rounded to 1 decimal place
   (`Math.round(x * 10) / 10`).
4. `report(goal, drunk, bottle)`: the five lines from assignment 2, joined
   with `"\n"`:

   ```text
   Goal: 2000 ml
   Drunk so far: 750 ml
   Still to drink: 1250 ml
   That's 2 full bottles and 250 ml more.
   Progress: 37.5 %
   ```

5. A goal or bottle size of 0 or less throws a `RangeError`.

`node run-water.js` prints the report for 2000, 750 and 500.

## Done when

All 11 cases in `examples/EXAMPLES.md` pass. Three of them:

| Call | Result |
|------|--------|
| `bottles(1250, 500)` | `{"full": 2, "extraMl": 250}` |
| `leftMl(2000, 2500)` | `0` |
| `report(0, 100, 500)` | throws `RangeError` |

```bash
node --test tests/
```

## Stretch goal

Add `nextSip(left, sipMl = 200)`: how many sips are left (a whole number,
rounding up with `Math.ceil`). What's `sipMl = 200` doing?

## Reflect

- Which Python habit tripped you up most?
- Why `const` by default?

## Hints

<details><summary>Hint 1</summary>

`leftMl` is one line: `return Math.max(0, goal - drunk);`.

</details>

<details><summary>Hint 2</summary>

`bottles`: check `bottle <= 0` first, then `return { full:
Math.floor(left / bottle), extraMl: left % bottle };`.

</details>

<details><summary>Hint 3</summary>

`report`: compute `left`, then `const { full, extraMl } = bottles(left,
bottle);` (that picks both out of the object), then build an array of the
five template literals and `.join("\n")` it.

</details>
