# Examples: 033 Page Turner

Each case calls `play(steps)` from `tests/probe.py`, which loads 12 sample books (Le Guin, Butler, Herbert, Asimov, Gibson, Simmons, Jemisin, Leckie) into a fresh database first. Each step is a function name and its keyword arguments.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

| Case | Call | Result |
|------|------|--------|
| First page, A-Z | `play([['search', {}]])` | `[['A Wizard of Earthsea', 'Ancillary Justice', 'Dune', 'Foundation', 'Hyperion']]` |
| One author, newest first | `play([['search', {'author': 'Ursula K. Le Guin', 'sort': 'year'}]])` | `[['The Dispossessed', 'The Left Hand of Darkness', 'A Wizard of Earthsea']]` |
| Books from the 1960s and 70s | `play([['search', {'year_from': 1960, 'year_to': 1979, 'sort': 'year', 'per_page': 10}]])` | `[['Kindred', 'The Dispossessed', 'The Left Hand of Darkness', 'A Wizard of Earthsea', 'Dune']]` |
| Sorted by author | `play([['search', {'sort': 'author', 'per_page': 4}]])` | `[['Ancillary Justice', 'Hyperion', 'Dune', 'Foundation']]` |
| Counting pages | `play([['page_count', {}], ['page_count', {'per_page': 4}], ['page_count', {'author': 'Isaac Asimov'}]])` | `[3, 3, 1]` |

## Edge cases

| Case | Call | Result |
|------|------|--------|
| The last, half-full page | `play([['search', {'page': 3}]])` | `[['The Fifth Season', 'The Left Hand of Darkness']]` |
| A page past the end | `play([['search', {'page': 9}]])` | `[[]]` |
| Years are inclusive | `play([['search', {'year_from': 1969, 'year_to': 1969}]])` | `[['The Left Hand of Darkness']]` |

## Invalid input

| Case | Call | Result |
|------|------|--------|
| An unknown sort | `play([['search', {'sort': 'pages'}]])` | `[{'error': 'ValueError'}]` |
| Page 0 | `play([['search', {'page': 0}]])` | `[{'error': 'ValueError'}]` |
| Sorting by an injected column | `play([['search', {'sort': 'title; DROP TABLE books'}], ['all_titles', {}]])` | `[{'error': 'ValueError'}, ['A Wizard of Earthsea', 'Ancillary Justice', 'Dune', 'Foundation', 'Hyperion', 'I, Robot', 'Kindred', 'Neuromancer', 'Parable of the Sower', 'The Dispossessed', 'The Fifth Season', 'The Left Hand of Darkness']]` |
