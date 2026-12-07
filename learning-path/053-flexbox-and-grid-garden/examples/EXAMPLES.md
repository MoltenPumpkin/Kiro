# Examples: 053 Flexbox and Grid Garden

Each case calls a function in `tests/probe.py`, which reads your `styles.css` (see the top of that file). `value` gives the value a selector sets for a property, exactly as written; `media=` looks inside that `@media` rule only.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

| Case | Call | Result |
|------|------|--------|
| The garden is a grid | `value('.garden', 'display')` | `'grid'` |
| As many columns as fit | `value('.garden', 'grid-template-columns')` | `'repeat(auto-fill, minmax(200px, 1fr))'` |
| The header is a row | `value('header', 'justify-content')` | `'space-between'` |
| Cards are columns | `value('.card', 'flex-direction')` | `'column'` |
| Labels at the bottom | `value('.card .tag', 'margin-top')` | `'auto'` |

## Edge cases

| Case | Call | Result |
|------|------|--------|
| Small screens | `value('header', 'flex-direction', media='(max-width: 500px)')` | `'column'` |
| Nav links wrap | `value('nav', 'flex-wrap')` | `'wrap'` |
| Labels don't stretch | `value('.card .tag', 'align-self')` | `'flex-start'` |
| Every flex container | `rules_using('gap')` | `['header', 'nav', '.garden', '.card']` |

## Invalid input

| Case | Call | Result |
|------|------|--------|
| The wide header isn't a column | `value('header', 'flex-direction')` | `''` |
| No fixed widths on cards | `value('.card', 'width')` | `''` |
| The HTML wasn't changed | `count('article')` | `6` |
