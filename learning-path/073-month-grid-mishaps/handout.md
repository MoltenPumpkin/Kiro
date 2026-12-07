# 073 · Month Grid Mishaps

**Unit 8: Visualization and user experience** · Assignment 73 of 100 · Type: **Debug** (3 bugs) · Time: about 70 minutes

## Mission

The month calendar shows each day as a box with its number and the value
logged. Or it should. December 2026 starts on a Friday (it's a Tuesday),
switching to Monday-first weeks moves the headings but not the days, and
any day where you logged exactly 0 looks empty. Find the **3** bugs.

## What you'll learn

- A month calendar: the blank boxes before the 1st, and the days in a
  month.
- Off-by-one months: JavaScript's months count from 0.
- Why `value || ""` hides a perfectly good 0, and `??` doesn't.
- Testing a component with fixed props for several months and settings.

## Why it matters

Kiro shows a metric as twelve of these month grids when you switch on
"Show numbers on the calendar", and you're meant to be able to trust
them: a 0 you logged on purpose (no sweets today!) is not the same as
nothing logged.

> **How Kiro does it.** `web/js/components/MonthGrid.js` builds 12 months,
> each "with its blank lead-in squares and its days", with the weekday
> letters rotated by `WEEK_START`. It writes values with `compactNumber`,
> and keeps `null` (nothing logged) apart from 0.

## The concept

A month grid has 7 columns. Before the 1st come some **blank** boxes, so
the 1st lands under the right weekday:

```javascript
const first = new Date(year, month - 1, 1);          // month is 1-12 here
const blanks = (first.getDay() - weekStart + 7) % 7; // assignment 71's maths
const length = new Date(year, month, 0).getDate();   // day 0 of the NEXT month = the last day
```

`new Date(2026, 12, 1)` isn't an error: month index 12 rolls over into
January 2027. JavaScript never complains about a month that's one off, so
the bug hides.

**`||` versus `??`.** `a || b` gives `b` whenever `a` is *falsy*: `0`, `""`,
`false`, `null` or `undefined`. `a ?? b` gives `b` only for `null` or
`undefined`:

```javascript
0 || "-"       // "-"   (oops, 0 was a real value)
0 ?? "-"       // 0
null ?? "-"    // "-"
```

The same goes for `v-if="value"` and `:class="{ x: value }"`: a 0 counts as
false.

## Your tasks

1. `npm install`, then `npm run dev`: `App.vue` shows December 2026 with a
   few values, and a Sunday/Monday switch. Compare it with a real calendar.
2. Run `npm test`.
3. Fix the **3** bugs in `src/components/MonthGrid.vue`.

## Done when

All 11 cases in `examples/EXAMPLES.md` pass. Three of them:

| Mounted | Found |
|---------|-------|
| December 2026 | 2 `.blank`s (the 1st is a Tuesday) |
| December 2026, weeks from Monday | 1 `.blank`; headings start `Mon` |
| 0 logged on 5 December | that `.value` shows `0` and has `.has-value` |

```bash
npm test
```

## Stretch goal

Add empty boxes at the end too, so the grid is always whole weeks, and
mark today's box.

## Reflect

- Why did none of these bugs throw an error?
- Where else in your earlier assignments did you use `||` for a default?
  Would `??` have been safer?

## Hints

<details><summary>Hint 1</summary>

Look at how `first` is made, and remember `month` is 1 to 12 in this
component's props.

</details>

<details><summary>Hint 2</summary>

The headings already use `weekStart`. Do the blank boxes?

</details>

<details><summary>Hint 3</summary>

There are two places that treat 0 as "nothing": the class and the text.

</details>
