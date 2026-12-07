# Examples: 078 Contrast Detective

Most cases call a function from `src/contrast.js`; the rest mount one of your components.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

| Case | Call | Result |
|------|------|--------|
| Black on white | `contrastRatio("#000", "#fff")` | `21` |
| Just short of AA | `contrastRatio("#777777", "#ffffff")` | `4.48` |
| Just good enough | `contrastRatio("#767676", "#ffffff")` | `4.54` |
| The luminance of Kiro blue | `luminance("#338ced")` | `0.2557` |
| Rating a ratio | `rating(4.48)` | `"AA large"` |

### The checker

Steps, and what each check found:

```text
mount src/components/ContrastChecker.vue
value #fg   ->   "#1d2433"
text .ratio   ->   "15.53:1"
text .rating   ->   "AAA"
fill #fg #9aa0ad
text .ratio   ->   "2.62:1"
text .rating   ->   "Fail"
style .sample color   ->   "rgb(154, 160, 173)"
style .sample background   ->   "rgb(255, 255, 255)"
```

### A palette report

Steps, and what each check found:

```text
mount src/components/PaletteReport.vue with props {"pairs": [{"name": "Body text", "fg": "#1d2433", "bg": "#ffffff"}, {"name": "Muted text", "fg": "#9aa0ad", "bg": "#ffffff"}, {"name": "Button", "fg": "#ffffff", "bg": "#338ced"}, {"name": "Dark card", "fg": "#e8e9ee", "bg": "#20232b"}]}
texts li   ->   ["Body text: 15.53:1 AAA", "Muted text: 2.62:1 Fail", "Button: 3.43:1 AA large", "Dark card: 12.96:1 AAA"]
texts li.fail   ->   ["Muted text: 2.62:1 Fail", "Button: 3.43:1 AA large"]
text .summary   ->   "2 of 4 pairs are hard to read."
```

## Edge cases

| Case | Call | Result |
|------|------|--------|
| Either order | `contrastRatio("#ffffff", "#777777")` | `4.48` |
| rgb() and the same colour twice | `contrastRatio("rgb(51, 140, 237)", "#338CED")` | `1` |

### Everything readable

Steps, and what each check found:

```text
mount src/components/PaletteReport.vue with props {"pairs": [{"name": "Ink", "fg": "#000", "bg": "#fff"}, {"name": "Paper", "fg": "#1d2433", "bg": "#f6f1e7"}]}
text .summary   ->   "All 2 pairs are readable."
texts li   ->   ["Ink: 21:1 AAA", "Paper: 13.79:1 AAA"]
count li.pass   ->   2
```

## Invalid input

| Case | Call | Result |
|------|------|--------|
| Not a colour | `parseColor("blue")` | raises `RangeError` |
| A channel above 255 | `parseColor("rgb(300, 0, 0)")` | raises `RangeError` |

### Typing something odd

Steps, and what each check found:

```text
mount src/components/ContrastChecker.vue
fill #bg #12
text .error   ->   "Not a colour: #12"
count .ratio   ->   0
fill #bg #123
count .error   ->   0
text .ratio   ->   "1.04:1"
```
