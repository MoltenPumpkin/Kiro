# Examples: 052 CSS Paint Shop

Each case calls a function in `tests/probe.py`, which reads your `styles.css` (see the top of that file). `value` gives the value a selector sets for a property, exactly as written.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

| Case | Call | Result |
|------|------|--------|
| The tokens | `variables(':root')` | `{'--bg': '#fff8ef', '--text': '#2b2118', '--accent': '#d2691e', '--card': '#ffffff', '--space': '1rem', '--radius': '12px'}` |
| The page uses them | `value('body', 'background')` | `'var(--bg)'` |
| Sections are cards | `value('section', 'background')` | `'var(--card)'` |
| Card corners | `value('section', 'border-radius')` | `'var(--radius)'` |
| Nav link borders | `value('nav a', 'border')` | `'2px solid var(--accent)'` |
| The dark theme | `variables('[data-theme="dark"]')` | `{'--bg': '#1d1a17', '--text': '#f4ece1', '--card': '#2b2622'}` |

## Edge cases

| Case | Call | Result |
|------|------|--------|
| Dark mode from the computer | `variables(':root', media='(prefers-color-scheme: dark)')` | `{'--bg': '#1d1a17', '--text': '#f4ece1', '--card': '#2b2622'}` |
| Box sizing for everything | `value('*', 'box-sizing')` | `'border-box'` |
| Headings in the accent colour | `value('h2', 'color')` | `'var(--accent)'` |

## Invalid input

| Case | Call | Result |
|------|------|--------|
| No colours outside the tokens | `raw_colors()` | `[]` |
| Nothing else sets a background | `rules_using('background')` | `['body', 'section']` |
| The footer text | `value('footer', 'color')` | `'var(--text)'` |
