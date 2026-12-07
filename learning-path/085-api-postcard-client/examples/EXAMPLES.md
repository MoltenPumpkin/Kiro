# Examples: 085 API Postcard Client

Each case calls `probe.play(steps, postcards_count, limited)` from `tests/probe.py`: it starts `fake_api.py` with that many postcards (ids from 1) and the pages in `limited` answering 429 (once for each time a page is listed), then runs the steps. Postcards come back as their ids; `requests` lists what the service was asked since the last time.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

| Case | Call | Result |
|------|------|--------|
| Every page | `play([['fetch_all', 'letmein'], ['requests']])` | `[[1, 2, 3, 4, 5, 6, 7], ['GET /api/postcards?page=1', 'GET /api/postcards?page=2', 'GET /api/postcards?page=3', 'GET /api/postcards?page=4']]` |
| A polite wait | `play([['fetch_all', 'letmein'], ['requests']], 7, [2])` | `[[1, 2, 3, 4, 5, 6, 7], ['GET /api/postcards?page=1', 'GET /api/postcards?page=2', 'GET /api/postcards?page=2', 'GET /api/postcards?page=3', 'GET /api/postcards?page=4']]` |
| A first sync | `play([['sync', 'letmein'], ['state']])` | `[[1, 2, 3, 4, 5, 6, 7], '{"last_id": 7}']` |
| Only the new ones | `play([['sync', 'letmein'], ['add', 2], ['requests'], ['sync', 'letmein'], ['requests'], ['state']])` | `[[1, 2, 3, 4, 5, 6, 7], 9, ['GET /api/postcards?page=1', 'GET /api/postcards?page=2', 'GET /api/postcards?page=3', 'GET /api/postcards?page=4'], [8, 9], ['GET /api/postcards?page=1&after=7', 'GET /api/postcards?page=2&after=7'], '{"last_id": 9}']` |
| Asking after an id | `play([['fetch_page', 'letmein', 1, 5], ['requests']])` | `[[6, 7], ['GET /api/postcards?page=1&after=5']]` |

## Edge cases

| Case | Call | Result |
|------|------|--------|
| Exactly one full page | `play([['fetch_all', 'letmein'], ['requests']], 3)` | `[[1, 2, 3], ['GET /api/postcards?page=1', 'GET /api/postcards?page=2']]` |
| Nothing new | `play([['sync', 'letmein'], ['sync', 'letmein'], ['state']], 2)` | `[[1, 2], [], '{"last_id": 2}']` |
| A broken state file | `play([['write_state', '{oops'], ['sync', 'letmein'], ['state']], 4)` | `['written', [1, 2, 3, 4], '{"last_id": 4}']` |

## Invalid input

| Case | Call | Result |
|------|------|--------|
| The wrong token | `play([['fetch_all', 'guess']])` | `[{'error': 'ApiError', 'message': '401: a valid token is needed'}]` |
| Rate limited every time | `play([['fetch_all', 'letmein'], ['requests']], 7, [1, 1, 1])` | `[{'error': 'ApiError', 'message': '429: too many requests, try again later'}, ['GET /api/postcards?page=1', 'GET /api/postcards?page=1', 'GET /api/postcards?page=1']]` |
| No sync on failure | `play([['write_state', '{"last_id": 2}'], ['sync', 'nope'], ['state']])` | `['written', {'error': 'ApiError', 'message': '401: a valid token is needed'}, '{"last_id": 2}']` |
