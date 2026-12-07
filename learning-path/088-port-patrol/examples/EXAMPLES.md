# Examples: 088 Port Patrol

Each case calls `probe.play(sockets, processes, call, kill_says)` from `tests/probe.py`. It builds a fake `/proc` with those sockets (`[address, port, state, inode]`, state `0A` = listening) and processes (`{pid: {"name", "sockets": [inodes]}}`, `"hidden": true` for one you can't look into), then makes the call with a fake `kill`. The answer has the call's `result` and what `kill` was asked.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

| Case | Call | Result |
|------|------|--------|
| Who's on 8080 | `play([['127.0.0.1', 8080, '0A', '51234']], {'4242': {'name': 'python3', 'sockets': ['51234']}}, ['report'])` | `{'result': [{'address': '127.0.0.1', 'port': 8080, 'inode': '51234', 'pid': 4242, 'name': 'python3'}], 'kill': []}` |
| Socket owners | `play([['127.0.0.1', 8080, '0A', '51234'], ['0.0.0.0', 5173, '0A', '60001']], {'4242': {'name': 'python3', 'sockets': ['51234']}, '777': {'name': 'node', 'sockets': ['60001', '60002']}}, ['owners'])` | `{'result': {'51234': 4242, '60001': 777, '60002': 777}, 'kill': []}` |
| A program's name | `play([], {'777': {'name': 'node'}}, ['program_name', 777])` | `{'result': 'node', 'kill': []}` |
| Stopping it | `play([['127.0.0.1', 8080, '0A', '51234']], {'4242': {'name': 'python3', 'sockets': ['51234']}}, ['stop', 8080])` | `{'result': 'Asked python3 (pid 4242) to stop.', 'kill': [[4242, 'SIGTERM']]}` |
| A few servers | `play([['0.0.0.0', 5173, '0A', '60001'], ['127.0.0.1', 8080, '0A', '51234'], ['127.0.0.1', 8080, '01', '51300'], ['127.0.0.1', 22, '0A', '1']], {'4242': {'name': 'python3', 'sockets': ['51234', '51300']}, '777': {'name': 'node', 'sockets': ['60001']}}, ['report'])` | `{'result': [{'address': '127.0.0.1', 'port': 22, 'inode': '1', 'pid': None, 'name': '?'}, {'address': '0.0.0.0', 'port': 5173, 'inode': '60001', 'pid': 777, 'name': 'node'}, {'address': '127.0.0.1', 'port': 8080, 'inode': '51234', 'pid': 4242, 'name': 'python3'}], 'kill': []}` |

## Edge cases

| Case | Call | Result |
|------|------|--------|
| Another user's program | `play([['0.0.0.0', 5432, '0A', '999']], {'88': {'name': 'postgres', 'sockets': ['999'], 'hidden': True}}, ['report'])` | `{'result': [{'address': '0.0.0.0', 'port': 5432, 'inode': '999', 'pid': None, 'name': '?'}], 'kill': []}` |
| One program, two addresses | `play([['127.0.0.1', 8088, '0A', '11'], ['192.168.1.5', 8088, '0A', '12']], {'500': {'name': 'python3', 'sockets': ['11', '12']}}, ['stop', 8088])` | `{'result': 'Asked python3 (pid 500) to stop.', 'kill': [[500, 'SIGTERM']]}` |
| It had already stopped | `play([['127.0.0.1', 8080, '0A', '51234']], {'4242': {'name': 'python3', 'sockets': ['51234']}}, ['stop', 8080], {'4242': 'gone'})` | `{'result': 'python3 (pid 4242) had already stopped.', 'kill': [[4242, 'SIGTERM']]}` |

## Invalid input

| Case | Call | Result |
|------|------|--------|
| Nothing there | `play([['127.0.0.1', 8080, '0A', '51234']], {'4242': {'name': 'python3', 'sockets': ['51234']}}, ['stop', 9999])` | `{'result': "Nothing is listening on port 9999. It's free.", 'kill': []}` |
| Can't see the owner | `play([['0.0.0.0', 5432, '0A', '999']], {'88': {'name': 'postgres', 'sockets': ['999'], 'hidden': True}}, ['stop', 5432])` | `{'result': "Port 5432 belongs to a program you can't see. Try with sudo.", 'kill': []}` |
| Not allowed | `play([['127.0.0.1', 8080, '0A', '51234']], {'4242': {'name': 'python3', 'sockets': ['51234']}}, ['stop', 8080], {'4242': 'denied'})` | `{'result': 'Not allowed to stop python3 (pid 4242). Try with sudo.', 'kill': [[4242, 'SIGTERM']]}` |
| A process that's gone | `play([], {}, ['program_name', 31337])` | `{'result': '?', 'kill': []}` |
