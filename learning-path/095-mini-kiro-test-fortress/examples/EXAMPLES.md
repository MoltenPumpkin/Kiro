# Examples: 095 mini-Kiro Test Fortress

These checks don't test mini-Kiro: they test **your tests**. Each one works on a copy of `starter/`. The *edge* cases plant one bug in the copy and run your suites again: `{"caught": true}` means one of your tests failed, which is what you want. The *invalid* cases add a file with one mistake and lint it.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

| Case | Call | Result |
|------|------|--------|
| Your Python tests (`python3 -m unittest discover -s tests`: they pass, and there are at least 10.) | `suite('python')` | `{'passes': True, 'enough_tests': True}` |
| Your Vitest tests (`npm run test:mine`: they pass, and there are at least 12.) | `suite('vitest')` | `{'passes': True, 'enough_tests': True}` |
| Your end-to-end tests (`npm run build`, then `python3 -m unittest discover -s e2e`: they pass, and at least 2 really ran (skipped ones don't count).) | `suite('e2e')` | `{'passes': True, 'enough_tests': True}` |
| Lint is clean | `lint()` | `{'script': True, 'clean': True}` |
| The CI workflow | `workflow()` | `{'on': ['pull_request', 'push'], 'runs': {'python tests': True, 'install': True, 'lint': True, 'vitest': True, 'build': True, 'e2e': True}}` |

## Edge cases

| Case | Call | Result |
|------|------|--------|
| Count sums become maximums (`day_value()` uses `MAX(value)` instead of `SUM(value)`. Your tests from 92 already catch this one.) | `mutant('count sums become maximums')` | `{'caught': True}` |
| The X-Kiro check is gone (The server stops asking changes for `X-Kiro: 1`.) | `mutant('the X-Kiro check is gone')` | `{'caught': True}` |
| Unknown metrics answer 400 (A metric that isn't there answers 400 instead of 404.) | `mutant('unknown metrics answer 400')` | `{'caught': True}` |
| An empty count shows a dash (`shownValue("count", null)` gives `–` instead of `0`.) | `mutant('an empty count shows a dash')` | `{'caught': True}` |
| Streaks need every other day (`yearStats()` only joins days two apart into a streak.) | `mutant('streaks need every other day')` | `{'caught': True}` |
| No rollback (The day store keeps its guess when the server says no.) | `mutant('no rollback')` | `{'caught': True}` |
| +1 adds 2 (MetricCard's +1 button emits `log("add", 2)`.) | `mutant('+1 adds 2')` | `{'caught': True}` |
| The page never loads (The server looks for `dist/index.htm`, so every page address is a 404. Only a test that loads the page in a browser notices.) | `mutant('the page never loads')` | `{'caught': True}` |

## Invalid input

| Case | Call | Result |
|------|------|--------|
| Lint: an unused variable | `lint_catches('an unused variable')` | `{'fails': True, 'rules': ['no-unused-vars']}` |
| Lint: a typo in a name | `lint_catches('a typo in a name')` | `{'fails': True, 'rules': ['no-undef']}` |
| Lint: a v-for without a key | `lint_catches('a v-for without a key')` | `{'fails': True, 'rules': ['vue/require-v-for-key']}` |
