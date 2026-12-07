# 059 · Midnight Date Mixup

**Unit 6: Browser foundations** · Assignment 59 of 100 · Type: **Debug** (3 bugs) · Time: about 60 minutes

## Mission

The night-owl diary files each entry under the day it was written. Ana in
Los Angeles wrote at 11:30 pm on 7 December and found her entry under the
8th. Her calendar says 7 December is a Sunday (it's a Monday). And the
month heading reads `undefined 2026`. Everything works for Ken in London...
in winter. Find the **3** bugs.

## What you'll learn

- JavaScript's `Date`: a moment in time, shown in **local time** or **UTC**.
- Why `new Date("2026-12-07")` and `toISOString()` cause off-by-one-day
  bugs.
- Building dates from parts: `new Date(year, monthIndex, day)`.
- Testing date code in different **time zones**.

## Why it matters

Read the comment at the top of Kiro's `web/js/util.js`: dates are passed
around as `"YYYY-MM-DD"` text, and "built from parts in local time, never
parsed from text, because `new Date("2026-12-06")` means midnight UTC,
which is the day before in the Americas". That rule exists because of
exactly these bugs.

## The concept

A `Date` is one **moment** (milliseconds since 1970 in UTC). It can be
*shown* in two ways: **UTC** (the time in London in winter, with no
daylight saving) or **local time** (your computer's time zone). 11:30 pm on
7 December in Los Angeles *is* 7:30 am on 8 December in UTC: the same
moment, two different days.

The traps:

```javascript
const late = new Date("2026-12-07T23:30:00-08:00");   // 11:30 pm in Los Angeles

late.toISOString();        // "2026-12-08T07:30:00.000Z": always UTC!
late.getDate();            // 7: local
new Date("2026-12-07");    // a date-only text means midnight UTC:
                           // in Los Angeles that's 4 pm on 6 December
new Date(2026, 11, 7);     // midnight LOCAL time on 7 December
late.getMonth();           // 11: months count from 0 (January is 0)!
late.getDay();             // 1: the weekday, from 0 (Sunday)
```

So: to get the **local** day as text, build it from `getFullYear()`,
`getMonth() + 1` and `getDate()`. To turn `"2026-12-07"` into a date, split
it and use `new Date(year, month - 1, day)`. `String(n).padStart(2, "0")`
turns `7` into `"07"`.

Date bugs hide when you test where you live. These checks run each case in
a chosen time zone: Los Angeles (UTC-8), Tokyo (UTC+9) and UTC itself.

## Your tasks

1. Run the checks. Notice which time zones pass.
2. Fix the **3** bugs in `starter/diary.js`: one in `dayKey`, one in
   `parseDay`, one in `monthLabel`. Don't change the function names or
   what they promise (`dayKey` still throws a `RangeError` for text that
   isn't a moment: check `Number.isNaN(date.getTime())`).

## Done when

All 12 cases in `examples/EXAMPLES.md` pass. Three of them:

| Call (time zone) | Result |
|------------------|--------|
| `dayKey("2026-12-07T23:30:00-08:00")` (Los Angeles) | `"2026-12-07"` |
| `weekdayName("2026-12-07")` (Los Angeles) | `"Monday"` |
| `monthLabel("2026-12-07")` (Tokyo) | `"December 2026"` |

```bash
node --test tests/
```

## Stretch goal

Add `daysUntil(fromText, toText)`, the number of days between two dates.
Test it across the start of summer time (in Los Angeles, 8 March 2026): a
day isn't always 24 hours!

## Reflect

- Why did all the UTC cases pass with the bugs in?
- Two of the bugs cancel out in `addDays`. How? Why is that worse than
  if they didn't?

## Hints

<details><summary>Hint 1</summary>

`dayKey`: `toISOString()` is always UTC. Build the text from `getFullYear()`,
`getMonth() + 1` and `getDate()` instead.

</details>

<details><summary>Hint 2</summary>

`parseDay`: `const [year, month, day] = text.split("-").map(Number);
return new Date(year, month - 1, day);`.

</details>

<details><summary>Hint 3</summary>

`monthLabel`: `MONTHS` is a normal array, starting at index 0. What does
`getMonth()` return for December?

</details>
