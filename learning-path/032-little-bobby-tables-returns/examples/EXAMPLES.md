# Examples: 032 Little Bobby Tables Returns

Each case calls `play(steps)` from `tests/probe.py` on a fresh database (see assignment 31). The cases with quotes in them trigger the bugs.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

| Case | Call | Result |
|------|------|--------|
| Sign and list | `play([['sign', 'Mia', 'Lovely cake!'], ['sign', 'Leo', 'Great coffee'], ['list_entries']])` | `[1, 2, [[1, 'Mia', 'Lovely cake!'], [2, 'Leo', 'Great coffee']]]` |
| Search a word | `play([['sign', 'Mia', 'Lovely cake!'], ['sign', 'Leo', 'Great coffee and CAKE'], ['search', 'cake']])` | `[1, 2, [[1, 'Mia', 'Lovely cake!'], [2, 'Leo', 'Great coffee and CAKE']]]` |
| An apostrophe | `play([['sign', "Shaquille O'Neal", 'Tall chairs, please'], ['list_entries']])` | `[1, [[1, "Shaquille O'Neal", 'Tall chairs, please']]]` |
| Delete an entry | `play([['sign', 'Mia', 'Hi'], ['delete_entry', 1], ['delete_entry', 1], ['entry_count']])` | `[1, True, False, 0]` |
| A message with quotes | `play([['sign', 'Ana', 'The "best" café, isn\'t it?'], ['search', "isn't"]])` | `[1, [[1, 'Ana', 'The "best" café, isn\'t it?']]]` |

## Edge cases

| Case | Call | Result |
|------|------|--------|
| Empty guestbook search | `play([['search', 'anything']])` | `[[]]` |
| Searching for an apostrophe | `play([['sign', 'Jo', "Don't stop"], ['sign', 'Al', 'Do stop'], ['search', "'"]])` | `[1, 2, [[1, 'Jo', "Don't stop"]]]` |
| An empty search matches everything | `play([['sign', 'Jo', 'a'], ['sign', 'Al', 'b'], ['search', '']])` | `[1, 2, [[1, 'Jo', 'a'], [2, 'Al', 'b']]]` |

## Invalid input

| Case | Call | Result |
|------|------|--------|
| Injection in the search | `play([['sign', 'Mia', 'My secret'], ['sign', 'Leo', 'Another secret'], ['search', "x' OR 'a'='a"]])` | `[1, 2, []]` |
| Bobby Tables signs the book | `play([['sign', "Robert'); DROP TABLE entries;--", 'hello'], ['entry_count'], ['list_entries']])` | `[1, 1, [[1, "Robert'); DROP TABLE entries;--", 'hello']]]` |
