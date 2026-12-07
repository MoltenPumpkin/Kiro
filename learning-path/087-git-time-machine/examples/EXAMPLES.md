# Examples: 087 Git Time Machine

Each case calls `probe.play(steps)` from `tests/probe.py`. It builds a fresh repository with your `.gitignore` and four commits: Start the tracker (1 December), Add a water metric (2nd), Try a dark theme (3rd, on the `dark-mode` branch) and Fix the streak count (4th, on `main`), and ends on `main`. A step `[name, arg, ...]` calls `timemachine.name(repo, arg, ...)`.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

| Case | Call | Result |
|------|------|--------|
| The whole history | `play([['commits']])` | `[[{'subject': 'Fix the streak count', 'author': 'Sam', 'date': '2026-12-04'}, {'subject': 'Add a water metric', 'author': 'Sam', 'date': '2026-12-02'}, {'subject': 'Start the tracker', 'author': 'Sam', 'date': '2026-12-01'}]]` |
| The two newest | `play([['commits', 2]])` | `[[{'subject': 'Fix the streak count', 'author': 'Sam', 'date': '2026-12-04'}, {'subject': 'Add a water metric', 'author': 'Sam', 'date': '2026-12-02'}]]` |
| What the last commit changed | `play([['changed_files'], ['changed_files', 'HEAD~1']])` | `[[['D', 'README.md'], ['M', 'tracker.py']], [['A', 'metrics.json'], ['M', 'tracker.py']]]` |
| Back in time | `play([['file_at', 'HEAD~2', 'tracker.py'], ['file_at', 'HEAD', 'tracker.py']])` | `['def streak(days):\n    return 0\n', 'def streak(days):\n    return longest_run(days)\n']` |
| Branches | `play([['branches'], ['commits', 1], ['file_at', 'dark-mode', 'style.css']])` | `[[{'name': 'dark-mode', 'current': False}, {'name': 'main', 'current': True}], [{'subject': 'Fix the streak count', 'author': 'Sam', 'date': '2026-12-04'}], 'body { background: black; }\n']` |
| Your .gitignore | `play([['ignored', ['kiro.db', 'data/my_data.db', '__pycache__/store.cpython-312.pyc', '.env', 'node_modules/vue/index.js', 'dist/index.html', 'server.py', 'notes.md']]])` | `[['kiro.db', 'data/my_data.db', '__pycache__/store.cpython-312.pyc', '.env', 'node_modules/vue/index.js', 'dist/index.html']]` |

## Edge cases

| Case | Call | Result |
|------|------|--------|
| The very first commit | `play([['changed_files', 'HEAD~2'], ['commits', 0]])` | `[[['A', '.gitignore'], ['A', 'README.md'], ['A', 'tracker.py']], []]` |
| Nothing ignored | `play([['ignored', ['server.py', 'web/app.js']]])` | `[[]]` |
| A file that was deleted | `play([['file_at', 'HEAD~1', 'README.md'], ['file_at', 'HEAD', 'README.md']])` | `['# Tracker\n', {'error': 'GitError'}]` |

## Invalid input

| Case | Call | Result |
|------|------|--------|
| Before the beginning | `play([['file_at', 'HEAD~9', 'tracker.py'], ['changed_files', 'no-such-branch']])` | `[{'error': 'GitError'}, {'error': 'GitError'}]` |
| Not a repository | `commits('/')` | raises `GitError` |
