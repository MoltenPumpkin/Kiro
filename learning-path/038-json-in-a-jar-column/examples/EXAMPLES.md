# Examples: 038 JSON in a Jar Column

Each case calls `play(steps)` from `tests/probe.py` on a fresh database (see assignment 31). These cases pass before AND after the refactor.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

| Case | Call | Result |
|------|------|--------|
| A new player gets the defaults | `play([['add_player', 'Ada']])` | `[{'volume': 7, 'music': True, 'theme': 'light', 'language': 'en', 'difficulty': 'normal', 'hints': True}]` |
| Change two settings | `play([['add_player', 'Ada'], ['change_settings', 'Ada', {'volume': 3, 'theme': 'dark'}]])` | `[{'volume': 7, 'music': True, 'theme': 'light', 'language': 'en', 'difficulty': 'normal', 'hints': True}, {'volume': 3, 'music': True, 'theme': 'dark', 'language': 'en', 'difficulty': 'normal', 'hints': True}]` |
| Yes/no settings | `play([['add_player', 'Ada'], ['change_settings', 'Ada', {'music': False, 'hints': 0}]])` | `[{'volume': 7, 'music': True, 'theme': 'light', 'language': 'en', 'difficulty': 'normal', 'hints': True}, {'volume': 7, 'music': False, 'theme': 'light', 'language': 'en', 'difficulty': 'normal', 'hints': False}]` |
| Reset | `play([['add_player', 'Ada'], ['change_settings', 'Ada', {'difficulty': 'hard', 'language': 'fr'}], ['reset', 'Ada']])` | `[{'volume': 7, 'music': True, 'theme': 'light', 'language': 'en', 'difficulty': 'normal', 'hints': True}, {'volume': 7, 'music': True, 'theme': 'light', 'language': 'fr', 'difficulty': 'hard', 'hints': True}, {'volume': 7, 'music': True, 'theme': 'light', 'language': 'en', 'difficulty': 'normal', 'hints': True}]` |
| Players are separate | `play([['add_player', 'Ada'], ['add_player', 'Bo'], ['change_settings', 'Ada', {'volume': 1}], ['get_settings', 'Bo']])` | `[{'volume': 7, 'music': True, 'theme': 'light', 'language': 'en', 'difficulty': 'normal', 'hints': True}, {'volume': 7, 'music': True, 'theme': 'light', 'language': 'en', 'difficulty': 'normal', 'hints': True}, {'volume': 1, 'music': True, 'theme': 'light', 'language': 'en', 'difficulty': 'normal', 'hints': True}, {'volume': 7, 'music': True, 'theme': 'light', 'language': 'en', 'difficulty': 'normal', 'hints': True}]` |

## Edge cases

| Case | Call | Result |
|------|------|--------|
| No changes | `play([['add_player', 'Ada'], ['change_settings', 'Ada', {}]])` | `[{'volume': 7, 'music': True, 'theme': 'light', 'language': 'en', 'difficulty': 'normal', 'hints': True}, {'volume': 7, 'music': True, 'theme': 'light', 'language': 'en', 'difficulty': 'normal', 'hints': True}]` |
| The lowest and highest volume | `play([['add_player', 'Ada'], ['change_settings', 'Ada', {'volume': 0}], ['change_settings', 'Ada', {'volume': 10}]])` | `[{'volume': 7, 'music': True, 'theme': 'light', 'language': 'en', 'difficulty': 'normal', 'hints': True}, {'volume': 0, 'music': True, 'theme': 'light', 'language': 'en', 'difficulty': 'normal', 'hints': True}, {'volume': 10, 'music': True, 'theme': 'light', 'language': 'en', 'difficulty': 'normal', 'hints': True}]` |

## Invalid input

| Case | Call | Result |
|------|------|--------|
| An unknown setting | `play([['add_player', 'Ada'], ['change_settings', 'Ada', {'colour': 'red'}]])` | `[{'volume': 7, 'music': True, 'theme': 'light', 'language': 'en', 'difficulty': 'normal', 'hints': True}, {'error': 'KeyError'}]` |
| One bad value changes nothing | `play([['add_player', 'Ada'], ['change_settings', 'Ada', {'volume': 3, 'theme': 'pink'}], ['get_settings', 'Ada']])` | `[{'volume': 7, 'music': True, 'theme': 'light', 'language': 'en', 'difficulty': 'normal', 'hints': True}, {'error': 'ValueError'}, {'volume': 7, 'music': True, 'theme': 'light', 'language': 'en', 'difficulty': 'normal', 'hints': True}]` |
| Volume 11 | `play([['add_player', 'Ada'], ['change_settings', 'Ada', {'volume': 11}]])` | `[{'volume': 7, 'music': True, 'theme': 'light', 'language': 'en', 'difficulty': 'normal', 'hints': True}, {'error': 'ValueError'}]` |
| Unknown and duplicate players | `play([['add_player', 'Ada'], ['add_player', 'Ada'], ['get_settings', 'Zed'], ['reset', 'Zed']])` | `[{'volume': 7, 'music': True, 'theme': 'light', 'language': 'en', 'difficulty': 'normal', 'hints': True}, {'error': 'ValueError'}, {'error': 'LookupError'}, {'error': 'LookupError'}]` |
