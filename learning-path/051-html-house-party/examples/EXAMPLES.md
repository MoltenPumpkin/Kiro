# Examples: 051 HTML House Party

Each case calls a function in `tests/probe.py`, which reads your `index.html` (see the top of that file for what each function does).

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

| Case | Call | Result |
|------|------|--------|
| The head | `head()` | `{'lang': 'en', 'charset': 'utf-8', 'title': "Hammy's Birthday Party", 'viewport': True, 'stylesheets': ['styles.css']}` |
| The outline | `outline()` | `['header', 'h1', 'nav', 'main', 'section#when', 'h2', 'section#where', 'h2', 'section#rsvp', 'h2', 'h3', 'footer']` |
| Section headings | `texts('h2')` | `['When', 'Where', 'RSVP']` |
| Links | `links()` | `[['When', '#when'], ['Where', '#where'], ['RSVP', '#rsvp'], ['Send Hammy an email', 'mailto:hammy@example.com']]` |
| Things to bring | `count('li')` | `3` |
| A date a computer can read | `attrs('time', 'datetime')` | `['2026-12-12T15:00']` |

## Edge cases

| Case | Call | Result |
|------|------|--------|
| Exactly one h1 | `texts('h1')` | `["Hammy's Birthday Party"]` |
| One address | `count('address')` | `1` |
| The picture | `attrs('img', 'src')` | `['hamster.svg']` |

## Invalid input

| Case | Call | Result |
|------|------|--------|
| No picture without alt text | `missing_alt()` | `0` |
| No links to nowhere | `broken_links()` | `[]` |
| No id used twice | `duplicate_ids()` | `[]` |
| Nothing left unclosed | `unclosed()` | `[]` |
