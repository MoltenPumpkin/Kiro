# Examples: 089 The Space in the Path

Most cases call `exec_words(folder)` from `service.py`: it builds the unit with `unit_text()` and splits its `ExecStart=` line the way systemd would (with the given `split_exec()`), so you see the exact words systemd would run. Python is `/usr/bin/python3` and the port 8089 unless a case says otherwise.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

| Case | Call | Result |
|------|------|--------|
| A plain folder | `exec_words('/home/sam/minikiro')` | `['/usr/bin/python3', '/home/sam/minikiro/server.py', '--port', '8089']` |
| A folder with spaces | `exec_words('/home/sam/my projects/minikiro', 8090)` | `['/usr/bin/python3', '/home/sam/my projects/minikiro/server.py', '--port', '8090']` |
| Kiro's own folder | `exec_words('/home/sam/kiro + claude/Kiro')` | `['/usr/bin/python3', '/home/sam/kiro + claude/Kiro/server.py', '--port', '8089']` |
| Quoting a quote | `unit_quote('say "hi"')` | `'"say \\"hi\\""'` |

### The unit file

Command:

```bash
python3 service.py '/home/sam/kiro + claude/Kiro' 8089
```

Output:

```text
[Unit]
Description=mini-Kiro (http://localhost:8089)
After=network.target

[Service]
Type=simple
WorkingDirectory=/home/sam/kiro + claude/Kiro
ExecStart="/usr/bin/python3" "/home/sam/kiro + claude/Kiro/server.py" --port 8089
Environment=PYTHONUNBUFFERED=1
Restart=on-failure
RestartSec=3

[Install]
WantedBy=default.target
```

## Edge cases

| Case | Call | Result |
|------|------|--------|
| Quotes in the folder name | `exec_words('/home/sam/Sam\'s "best" projects')` | `['/usr/bin/python3', '/home/sam/Sam\'s "best" projects/server.py', '--port', '8089']` |
| A percent sign | `exec_words('/home/sam/100% done')` | `['/usr/bin/python3', '/home/sam/100% done/server.py', '--port', '8089']` |
| A dollar sign | `exec_words('/home/sam/$HOME/kiro')` | `['/usr/bin/python3', '/home/sam/$HOME/kiro/server.py', '--port', '8089']` |
| A backslash | `exec_words('/home/sam/back\\slash', 8089, '/opt/python 3/bin/python3')` | `['/opt/python 3/bin/python3', '/home/sam/back\\slash/server.py', '--port', '8089']` |
| The working directory | `working_directory('/home/sam/100% done')` | `'/home/sam/100% done'` |

## Invalid input

| Case | Call | Result |
|------|------|--------|
| Quoting a percent | `split_exec('"/home/sam/50% off"')` | raises `ValueError` |
| A quote never closed | `split_exec('"/home/sam/oops')` | raises `ValueError` |
