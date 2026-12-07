# 072 · Heat Paint Levels

**Unit 8: Visualization and user experience** · Assignment 72 of 100 · Type: **Extend** · Time: about 65 minutes

## Mission

The quilt from assignment 71 has its squares, but they're all the same
beige. Time to paint! Each day gets a **heat level** from 0 (nothing) to 4
(a big day), and each level is a stronger shade of the metric's own colour.
Add a **Less → More** legend so anyone can read it.

## What you'll learn

- Turning values into a few **levels** (a colour scale), and why one huge
  day shouldn't wash out the rest.
- Colours as numbers: `#338ced` is red 51, green 140, blue 237.
- CSS custom properties with alpha: `rgb(var(--rgb) / 50%)`.

## Why it matters

A heatmap is only useful if the levels mean something. Kiro compares each
day with your **goal** if you set one, or else with a "high day" (the 90th
percentile), so one marathon doesn't make every other run look empty. And
every metric is painted in its own colour with one CSS rule per level.

> **How Kiro does it.** `heatScale` in `web/js/util.js` picks the scale;
> `hexToRgb` turns `#338ced` into `51 140 237`; the heatmap sets
> `--rgb` on its wrapper, and `web/styles.css` paints `.hcell.l1` to
> `.l4` with `rgb(var(--rgb) / var(--heat-1))` and so on.

## The concept

**Levels.** Pick a "top" value, then split 0 to top into four equal bands:

```javascript
const top = 8;                                     // a high day
const level = Math.min(4, Math.max(1, Math.ceil((4 * value) / top)));
// value 1 -> 1,  3 -> 2,  8 -> 4,  20 -> 4 (capped)
```

with level 0 kept for "nothing logged" (0, or no value at all).

**The top.** A goal, if there is one. Otherwise sort the positive values
and take the one 90% of the way up: `sorted[Math.floor((n - 1) * 0.9)]`.

**Hex to RGB.** `"#338ced"` is three pairs of hex digits: `33` = 51,
`8c` = 140, `ed` = 237. `parseInt("8c", 16)` gives 140. A short colour like
`#3ce` means `#33ccee`.

**Alpha with a variable.** Modern CSS colours take the alpha after a `/`:

```css
.tile { --rgb: 51 140 237; }                      /* set once, per element */
.tile.faint  { background: rgb(var(--rgb) / 25%); }
.tile.strong { background: rgb(var(--rgb)); }
```

Set `--rgb` on the wrapper with `:style="{ '--rgb': rgb }"` and every
square inside picks it up.

## Your tasks

`starter/` is the finished quilt from 71, which now also takes `days` (a
date to value object), `color` (hex) and `goal` (0 for none) as props.
Extend it:

1. In `src/heat.js` write:
   - `hexToRgb(hex)`: `"#338ced"` to `"51 140 237"`; also `#rgb`.
     Anything else: throw a `RangeError`.
   - `scaleTop(values, goal = 0)`: the goal if above 0; else the 90th
     percentile of the values above 0; else 1. Ignore `null`s.
   - `heatLevel(value, top)`: 0 for `null`, 0 or below, else 1 to 4 as
     above.
2. In `YearQuilt.vue`: set `--rgb` on `.quilt`; give each dated `.day` the
   class `l0` to `l4` and the title `DATE: VALUE` (`DATE: nothing` if
   none).
3. Paint `.l1` to `.l4` with 25%, 50%, 75% and 100% of `--rgb`; leave `.l0`
   neutral.
4. Under the quilt add `<p class="legend">Less <span class="swatch l0">
   </span>...<span class="swatch l4"></span> More</p>` (five swatches).

## Done when

All 13 cases in `examples/EXAMPLES.md` pass and `tests/CHECKLIST.md` is
ticked. Three of them:

| Call or mount | Result |
|---------------|--------|
| `hexToRgb("#338ced")` | `"51 140 237"` |
| `scaleTop([2, 4, 6, 8, 100])` | `8` (not 100) |
| a quilt with 6 on 4 March, top 8 | that square has the class `l3` |

```bash
npm test
```

## Stretch goal

Yes/no metrics should be painted as done (full colour) or not: add a
`kind` prop and, for `"boolean"`, use level 4 for any value above 0, and a
legend that says No / Yes.

## Reflect

- What would the quilt look like with `top` = the biggest value, if one day
  was ten times bigger than the rest?
- Why is "nothing logged" grey instead of the faintest colour?

## Hints

<details><summary>Hint 1</summary>

```javascript
const short = /^#([0-9a-f])([0-9a-f])([0-9a-f])$/i;
const long = /^#([0-9a-f]{2})([0-9a-f]{2})([0-9a-f]{2})$/i;
```

For a short match, double each digit before `parseInt(..., 16)`.

</details>

<details><summary>Hint 2</summary>

In the component: `const top = computed(() => scaleTop(Object.values(props.days), props.goal));`
and a function `levelOf(date)` that calls `heatLevel(props.days[date] ?? null, top.value)`.
Then `:class="'l' + levelOf(date)"`.

</details>

<details><summary>Hint 3</summary>

`:style="{ '--weeks': weeks.length, '--rgb': hexToRgb(color) }"` on `.quilt`,
and in the CSS `.day.l2 { background: rgb(var(--rgb) / 50%); }`.

</details>
