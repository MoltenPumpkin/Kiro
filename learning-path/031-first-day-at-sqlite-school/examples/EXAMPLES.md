# Examples: 031 First Day at SQLite School

Each case calls `play(steps)` from `tests/probe.py`: it makes a fresh, empty in-memory database, runs `create_tables`, then each step in order (the connection is passed first automatically). The result has one entry per step.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

| Case | Call | Result |
|------|------|--------|
| Enroll two and list them | `play([['enroll', 'Ada', 7], ['enroll', 'Alan', 8], ['list_students']])` | `[1, 2, [[1, 'Ada', 7], [2, 'Alan', 8]]]` |
| Counting | `play([['enroll', 'Ada', 7], ['enroll', 'Alan', 8], ['enroll', 'Grace', 7], ['count_students']])` | `[1, 2, 3, 3]` |
| Everyone in grade 7 | `play([['enroll', 'Ada', 7], ['enroll', 'Alan', 8], ['enroll', 'Grace', 7], ['in_grade', 7]])` | `[1, 2, 3, ['Ada', 'Grace']]` |
| Names are stripped | `play([['enroll', '  Katherine  ', 9], ['list_students']])` | `[1, [[1, 'Katherine', 9]]]` |
| Two students with the same name | `play([['enroll', 'Sam', 6], ['enroll', 'Sam', 6], ['count_students'], ['in_grade', 6]])` | `[1, 2, 2, ['Sam', 'Sam']]` |

## Edge cases

| Case | Call | Result |
|------|------|--------|
| Nobody enrolled yet | `play([['count_students'], ['list_students']])` | `[0, []]` |
| A grade with nobody in it | `play([['enroll', 'Ada', 7], ['in_grade', 12]])` | `[1, []]` |
| A name with an apostrophe | `play([['enroll', "Shaquille O'Neal", 10], ['list_students']])` | `[1, [[1, "Shaquille O'Neal", 10]]]` |

## Invalid input

| Case | Call | Result |
|------|------|--------|
| A blank name | `play([['enroll', '   ', 7], ['count_students']])` | `[{'error': 'ValueError'}, 0]` |
| No grade (NOT NULL refuses it) | `play([['enroll', 'Ada', None], ['count_students']])` | `[{'error': 'IntegrityError'}, 0]` |
