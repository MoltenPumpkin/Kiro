# Examples: 086 OAuth Key Cutter

Each case calls `probe.play(steps)` from `tests/probe.py`, which uses a fake Lockbox. It starts with the Client ID `kiro-123` and Secret `s3cret`, not yet connected. `authorize_url` shows the URL taken apart the way Lockbox reads it; `access_token N` asks for a token N seconds after connecting; tokens last 6 hours (21600 seconds); `calls` lists what Lockbox was asked: the grant type and the names of the fields sent.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

| Case | Call | Result |
|------|------|--------|
| The approval link | `play([['authorize_url', 'http://localhost:8086/callback', 's7Hq']])` | `[{'address': 'https://lockbox.example/oauth/authorize', 'parameters': {'client_id': 'kiro-123', 'redirect_uri': 'http://localhost:8086/callback', 'response_type': 'code', 'scope': 'activity:read', 'state': 's7Hq'}}]` |
| Connecting | `play([['finish_connect', 'good-code', 's7Hq', 's7Hq'], ['tokens'], ['calls']])` | `['connected', {'access_token': 'A1', 'refresh_token': 'R1', 'expires_in': 21600}, [['authorization_code', ['client_id', 'client_secret', 'code']]]]` |
| A fresh token is used as it is | `play([['finish_connect', 'good-code', 's7Hq', 's7Hq'], ['calls'], ['access_token', 3600], ['calls']])` | `['connected', [['authorization_code', ['client_id', 'client_secret', 'code']]], 'A1', []]` |
| Hours later | `play([['finish_connect', 'good-code', 's7Hq', 's7Hq'], ['access_token', 30000], ['tokens'], ['calls']])` | `['connected', 'A2', {'access_token': 'A2', 'refresh_token': 'R2', 'expires_in': 51600}, [['authorization_code', ['client_id', 'client_secret', 'code']], ['refresh_token', ['client_id', 'client_secret', 'refresh_token']]]]` |
| The settings page | `play([['finish_connect', 'good-code', 's7Hq', 's7Hq'], ['status']])` | `['connected', {'configured': True, 'connected': True, 'client_id': 'kiro-123'}]` |

## Edge cases

| Case | Call | Result |
|------|------|--------|
| A return address with a query | `play([['authorize_url', 'http://localhost:8086/callback?from=import', 'a b&c']])` | `[{'address': 'https://lockbox.example/oauth/authorize', 'parameters': {'client_id': 'kiro-123', 'redirect_uri': 'http://localhost:8086/callback?from=import', 'response_type': 'code', 'scope': 'activity:read', 'state': 'a b&c'}}]` |
| Just before it expires | `play([['finish_connect', 'good-code', 's7Hq', 's7Hq'], ['access_token', 21570], ['tokens']])` | `['connected', 'A2', {'access_token': 'A2', 'refresh_token': 'R2', 'expires_in': 43170}]` |
| Just after it expired | `play([['finish_connect', 'good-code', 's7Hq', 's7Hq'], ['access_token', 21630], ['tokens']])` | `['connected', 'A2', {'access_token': 'A2', 'refresh_token': 'R2', 'expires_in': 43230}]` |
| Connected, then refreshed twice | `play([['finish_connect', 'good-code', 's7Hq', 's7Hq'], ['access_token', 30000], ['access_token', 60000], ['tokens'], ['status']])` | `['connected', 'A2', 'A3', {'access_token': 'A3', 'refresh_token': 'R3', 'expires_in': 81600}, {'configured': True, 'connected': True, 'client_id': 'kiro-123'}]` |

## Invalid input

| Case | Call | Result |
|------|------|--------|
| Someone else's login | `play([['finish_connect', 'attackers-code', 'evil', 's7Hq'], ['status'], ['calls']])` | `[{'error': 'OAuthError', 'message': "This login didn't start here (the state doesn't match)."}, {'configured': True, 'connected': False, 'client_id': 'kiro-123'}, []]` |
| No state at all | `play([['finish_connect', 'good-code', None, 's7Hq'], ['calls']])` | `[{'error': 'OAuthError', 'message': "This login didn't start here (the state doesn't match)."}, []]` |
| A code that doesn't work | `play([['finish_connect', 'bad-code', 's7Hq', 's7Hq'], ['status']])` | `[{'error': 'OAuthError', 'message': "Lockbox said 400: that code isn't valid"}, {'configured': True, 'connected': False, 'client_id': 'kiro-123'}]` |
| Before connecting | `play([['access_token', 0], ['status']])` | `[{'error': 'OAuthError', 'message': 'Not connected to Lockbox.'}, {'configured': True, 'connected': False, 'client_id': 'kiro-123'}]` |
| No Client ID yet | `play([['authorize_url', 'http://localhost:8086/callback', 's7Hq'], ['status']], {})` | `[{'error': 'OAuthError', 'message': 'Add the Client ID and Secret first.'}, {'configured': False, 'connected': False, 'client_id': ''}]` |
