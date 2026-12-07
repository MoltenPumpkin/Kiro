# 078 · Contrast Detective

**Unit 8: Visualization and user experience** · Assignment 78 of 100 · Type: **Build** · Time: about 70 minutes

## Mission

Grey text on a slightly-less-grey background: stylish, and unreadable for
millions of people (and for everyone in sunlight). Become the **contrast
detective**: work out how readable any pair of colours is, with the same
maths the web's accessibility guidelines use, and build a checker and a
palette report that flags the unreadable pairs.

## What you'll learn

- **Relative luminance**: how bright a colour looks, from its red, green
  and blue.
- The **contrast ratio** (1:1 to 21:1) and the WCAG levels: AA needs 4.5:1
  for normal text, 3:1 for large text; AAA needs 7:1.
- Turning a formula from a standard into tested code.

## Why it matters

Kiro picks the number colour inside each calendar square "for contrast with
its cell (dark text on strong colors)", and its eight preset metric colours
were checked against the dark cards. Readable text isn't a matter of
taste: there's a number for it, and you can compute it.

> **How Kiro does it.** `web/js/components/MonthGrid.js` chooses dark or
> light numbers depending on the cell's heat level, and the comment on
> `PRESET_COLORS` in `web/js/util.js` describes the colour check they
> passed.

## The concept

**Luminance.** Each channel (0 to 255) is first made "linear", because
screens don't brighten evenly:

```javascript
function linear(channel) {
  const c = channel / 255;
  return c <= 0.04045 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4;
}
const L = 0.2126 * linear(r) + 0.7152 * linear(g) + 0.0722 * linear(b);
```

Green counts the most: our eyes are most sensitive to it. Black is 0,
white is 1.

**Contrast ratio** of two colours, with `L1` the lighter one:

```text
ratio = (L1 + 0.05) / (L2 + 0.05)          black on white: 1.05 / 0.05 = 21
```

**WCAG levels** (Web Content Accessibility Guidelines):

| Ratio | Level |
|-------|-------|
| 7 or more | AAA |
| 4.5 or more | AA |
| 3 or more | AA large (only for big or bold text) |
| below 3 | Fail |

A worked example: `#777777` on white. Each channel is 119, `119 / 255` is
0.467, linear 0.184, so L = 0.184. The ratio is `1.05 / 0.234` = 4.48:
just short of AA. `#767676` makes it (4.54).

## Your tasks

1. In `src/contrast.js` write:
   - `parseColor(text)`: `"#rgb"`, `"#rrggbb"` or `"rgb(r, g, b)"` (spaces
     optional) to `[r, g, b]`. Anything else, or a channel above 255:
     throw a `RangeError`.
   - `luminance(text)`: relative luminance, rounded to 4 decimal places.
   - `contrastRatio(a, b)`: rounded to 2 decimals, in either order. (Use the
     unrounded luminances.)
   - `rating(ratio)`: `"AAA"`, `"AA"`, `"AA large"` or `"Fail"`.
2. `src/components/ContrastChecker.vue`: text boxes `#fg` and `#bg`
   (starting `#1d2433` and `#ffffff`), a `.sample` paragraph in those
   colours (inline style), `.ratio` (`15.53:1`) and `.rating`. If a box
   doesn't hold a colour, show `<p class="error">Not a colour: TEXT</p>`
   instead of the ratio and rating.
3. `src/components/PaletteReport.vue`: a `pairs` prop
   (`[{ name, fg, bg }]`); an `<li>` per pair, with the class `pass` (AA or
   better) or `fail`, saying `NAME: RATIO:1 RATING`; and `.summary`:
   `All N pairs are readable.` or `X of N pairs are hard to read.`

## Done when

All 13 cases in `examples/EXAMPLES.md` pass. Three of them:

| Call | Result |
|------|--------|
| `contrastRatio("#000", "#fff")` | `21` |
| `contrastRatio("#777777", "#ffffff")` | `4.48` |
| `rating(4.48)` | `"AA large"` |

```bash
npm test
```

## Stretch goal

Add `suggest(fg, bg)`: darken (or lighten) the text colour step by step
until it reaches AA, and show the suggestion with a "Use this" button.

## Reflect

- Why does yellow on white look so much worse than blue on white, even
  though both are "bright colours"?
- Where on your own pages would you run the detective?

## Hints

<details><summary>Hint 1</summary>

For `rgb(...)`: `/^rgb\(\s*(\d{1,3})\s*,\s*(\d{1,3})\s*,\s*(\d{1,3})\s*\)$/i`.
Hex: reuse your `hexToRgb` idea from assignment 72.

</details>

<details><summary>Hint 2</summary>

Keep an unrounded `rawLuminance(text)` for the ratio, and have the exported
`luminance` round it: `Math.round(value * 10000) / 10000`.

</details>

<details><summary>Hint 3</summary>

In `ContrastChecker.vue`, a computed that tries the work and catches the
error:

```javascript
const result = computed(() => {
  try {
    const ratio = contrastRatio(fg.value, bg.value);
    return { ratio, rating: rating(ratio) };
  } catch {
    return { problem: ... };
  }
});
```

</details>
