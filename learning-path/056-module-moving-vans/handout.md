# 056 · Module Moving Vans

**Unit 6: Browser foundations** · Assignment 56 of 100 · Type: **Refactor** · Time: about 45 minutes

## Mission

The farm report has grown into one long file: the egg log, the sums, the
date maths and the printing, all in a heap. The moving vans are here. Pack
each kind of thing into its own **module** (data, egg maths, dates,
formatting) and leave `app.js` with nothing but the commands. The report
must print exactly the same.

## What you'll learn

- **ES modules**: `export` and `import`, the JavaScript version of
  assignment 12.
- Named exports, and `import { a, b } from "./file.js"`.
- Deciding what belongs together, and which way imports should point.

## Why it matters

Kiro's page is split exactly like this. `web/js/util.js` holds small
helpers (dates, numbers, colours), `api.js` talks to the server, `store.js`
keeps shared data, and `main.js` imports them and starts the app. Each file
has one job, and none of them is too long to read.

## The concept

A **module** is a file whose top-level names stay private unless you
`export` them:

```javascript
// shapes.js
export const SIDES = { triangle: 3, square: 4 };
export function perimeter(shape, length) {
    return SIDES[shape] * length;
}
function secretHelper() {}            // not exported: only shapes.js can use it
```

```javascript
// main.js
import { perimeter, SIDES } from "./shapes.js";
console.log(perimeter("square", 2));  // 8
```

The path starts with `./` (same folder) and includes `.js`. Each module runs
only once, however many files import it.

A good split groups things that change together, and imports point one
way: the **low-level** modules (data, maths) never import the
**high-level** ones (the app). If two modules import each other, that's a
sign they're really one module, or that something belongs in a third.

## Your tasks

This is a **Refactor**: the checks already pass. Keep them passing.

Split `starter/app.js` into:

| File | Holds |
|------|-------|
| `data.js` | `LOG` |
| `dates.js` | `daysBetween` |
| `eggs.js` | `eggsPerHen`, `daysLaid`, `bestHen` |
| `report.js` | `formatTotals`, `formatHen`, `formatBest` |
| `app.js` | `main` and the line that calls it, and nothing else |

Each module exports what others need and imports only what it uses.
`eggs.js` and `dates.js` import nothing from `report.js` or `app.js`.
Then tick off `tests/CHECKLIST.md`.

## Done when

The 10 cases in `examples/EXAMPLES.md` still pass and the checklist is
ticked. Three of them:

| Command | Output |
|---------|--------|
| `node app.js totals` | three lines, one per hen |
| `node app.js best 2026-12-01 2026-12-02` | `Best hen from 2026-12-01 to 2026-12-02: Clucky` |
| `node app.js dance` | the usage message, exit code 2 |

```bash
node --test tests/
```

## Stretch goal

Add `index.js` that re-exports everything (`export * from "./eggs.js";`),
so other programs can import the whole farm library from one file.

## Reflect

- Which module would you change to add a new command? To store the log in
  a file?
- What would go wrong if `eggs.js` imported from `report.js`?

## Hints

<details><summary>Hint 1</summary>

Move one thing at a time, then run the checks. Start with `data.js`: cut
`LOG`, write `export const LOG = [...]` there, and `import { LOG } from
"./data.js";` in `app.js`.

</details>

<details><summary>Hint 2</summary>

`eggs.js` uses `daysBetween`? No: `bestHen` takes a list of days. So
`eggs.js` needs no imports at all.

</details>

<details><summary>Hint 3</summary>

`report.js` uses the egg functions, so it imports from `eggs.js`. `app.js`
imports `LOG`, `daysBetween` and the three `format` functions.

</details>
