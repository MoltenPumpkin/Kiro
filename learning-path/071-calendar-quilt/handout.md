# 071 · Calendar Quilt

**Unit 8: Visualization and user experience** · Assignment 71 of 100 · Type: **Build** · Time: about 70 minutes

## Mission

Grandma is stitching a quilt with one square for every day of the year,
sewn in columns of one week each, so every row is the same weekday. Help
her plan it: lay out a whole year as week columns, with the month names on
top and the weekday names down the side. This is the skeleton of every
heatmap you've ever seen, including Kiro's.

## What you'll learn

- Calendar maths: which weekday a date falls on, and the start of its week.
- Laying out a year as **week columns** (with blank squares before 1
  January and after 31 December).
- Placing labels on a CSS grid from data with `:style="{ gridColumn: ... }"`.
- Keeping the maths in plain functions (easy to test) and the drawing in a
  component.

## Why it matters

Kiro's Insights page draws every metric's year exactly like this. Getting
the first column right (which squares are blank) and the month labels in
the right columns is fiddly, which is why it's worth doing once, properly,
with tests.

> **How Kiro does it.** `web/js/components/Heatmap.js` works out its `cells`
> from the week before 1 January, using `WEEK_START` from `util.js` (0 for
> Sunday, 1 for Monday), and puts `monthLabels` above the first week that
> contains the 1st, as `{ text, column }`.

## The concept

`date.getDay()` gives the weekday: 0 is Sunday, 1 Monday ... 6 Saturday.
To find the start of a date's week, step back the right number of days:

```javascript
const date = new Date(2026, 6, 15);          // Wednesday 15 July 2026 (months from 0!)
const weekStart = 1;                         // weeks start on Monday
const back = (date.getDay() - weekStart + 7) % 7;    // (3 - 1 + 7) % 7 = 2
date.setDate(date.getDate() - back);         // Monday 13 July
```

The `+ 7` keeps it positive: with Monday starts, a Sunday (0) is
`(0 - 1 + 7) % 7 = 6` days after Monday. `setDate` copes with going past
the start or end of a month.

A year as **week columns** then means: start at the start of 1 January's
week, take seven days at a time, and stop once a week starts in the next
year. Days that aren't in the year become `null`:

```text
week 1:  [null, null, null, null, "2026-01-01", "2026-01-02", "2026-01-03"]
week 2:  ["2026-01-04", ... ]
```

A **month label** goes over the first column that contains that month's 1st.

To place things on a CSS grid from data, bind the grid position:

```vue
<span v-for="label in labels" :key="label.text" :style="{ gridColumn: label.column }">{{ label.text }}</span>
```

Remember assignment 59: build dates from parts (`new Date(year, month - 1,
day)`), and turn them back into text with `getFullYear()`, `getMonth() + 1`
and `getDate()`, never with `toISOString()`.

## Your tasks

In `starter/` (`npm install` first):

1. In `src/quilt.js` write:
   - `startOfWeek(text, weekStart = 0)`: the first day of the week that the
     date `text` (`"YYYY-MM-DD"`) is in, as text. Text that isn't a real
     date: throw a `RangeError`.
   - `weekColumns(year, weekStart = 0)`: the year as an array of weeks, each
     an array of 7 dates (text) or `null`. A year that isn't a whole number
     from 1000 to 9999: throw a `RangeError`.
   - `monthLabels(year, weekStart = 0)`: `[{ text: "Jan", column: 1 }, ...]`,
     12 of them, with columns counted from 1.
2. In `src/components/YearQuilt.vue` (it already draws the weeks), add:
   - `.months`: one `<span>` per month label, with its `gridColumn`;
   - `.weekdays`: three `<span>`s naming the 2nd, 4th and 6th rows
     (`Mon`, `Wed`, `Fri` when weeks start on Sunday), each with its
     `gridRow` (2, 4 and 6).

## Done when

All 12 cases in `examples/EXAMPLES.md` pass. Three of them:

| Call or mount | Result |
|---------------|--------|
| `startOfWeek("2026-01-01")` | `"2025-12-28"` |
| `YearQuilt` for 2026 | 53 `.week`s and 365 dated `.day`s |
| `YearQuilt` for 2028 | 366 dated `.day`s (a leap year) |

```bash
npm test
```

## Stretch goal

Add a `today` prop and give today's square the class `today` and an
outline. Squares after today get the class `future`.

## Reflect

- Why do some years have 53 week columns and others 54?
- Why put the maths in `quilt.js` instead of inside the component?

## Hints

<details><summary>Hint 1</summary>

Write two small helpers first: `parse(text)` (check the pattern, build the
Date, check its parts came out the same, or throw) and `isoDate(date)`.

</details>

<details><summary>Hint 2</summary>

```javascript
const day = parse(startOfWeek(`${year}-01-01`, weekStart));
while (day.getFullYear() <= year) {
  const week = [];
  for (let i = 0; i < 7; i += 1) {
    week.push(day.getFullYear() === year ? isoDate(day) : null);
    day.setDate(day.getDate() + 1);
  }
  weeks.push(week);
}
```

</details>

<details><summary>Hint 3</summary>

For the labels: for each week (with its index), find a date in it ending
`-01`. If there is one, its month (characters 5 and 6) picks the name from
`MONTHS`, and the column is `index + 1`.

</details>
