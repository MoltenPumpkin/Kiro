# 088 · Port Patrol

**Unit 9: Imports, integrations and running for real** · Assignment 88 of 100 · Type: **Extend** · Time: about 80 minutes

## Mission

"Address already in use." You start your server and something is already
sitting on its port: an old copy you forgot about, in some terminal,
somewhere. Port Patrol lists every port something is listening on, by
reading Linux's own files. Extend it to say **which program** owns each
port, and to **stop** the one on a port you name, politely.

## What you'll learn

- How Linux shows its network sockets in `/proc/net/tcp`, in hex.
- Processes, PIDs, and finding a socket's owner through `/proc/PID/fd`.
- Signals: `SIGTERM` (please stop) versus `SIGKILL` (stop now), and
  `os.kill`.
- Writing code that can be tested against a **fake** `/proc`.

## Why it matters

`kiro ports` and `kiro kill PORT` do exactly this. `listening_sockets()`
in `kiro.py` reads `/proc/net/tcp`, `socket_owners()` walks every
`/proc/<pid>/fd` looking for `socket:[inode]` links, and `command_kill()`
sends `SIGTERM`, and explains when a port belongs to another user. It's
how Kiro answers "who's on port 8000?" without any extra tools.

## The concept

**Everything is a file.** Linux describes its running state as files in
`/proc`. `/proc/net/tcp` has a line per TCP socket:

```text
  sl  local_address rem_address   st ... uid  timeout inode
   0: 0100007F:1F90 00000000:0000 0A ... 1000        0 51234 ...
```

- `0100007F:1F90` is the address and port in hex, with the address bytes
  reversed: `7F.00.00.01` is `127.0.0.1`, and `1F90` is 8080.
- `st` `0A` means **listening**.
- `inode` (51234) is the socket's ID number.

**Who owns it?** Each process has a folder `/proc/<pid>/`. Its `fd/`
folder holds a link for every file it has open; a socket's link points to
the text `socket:[51234]`. So: look through every process's `fd/` for that
inode. `/proc/<pid>/comm` holds the program's short name. You can only
look inside your own processes (unless you're root): for the others,
reading `fd/` fails, and you don't know the owner.

```python
import os
os.readlink("/proc/4242/fd/3")       # 'socket:[51234]'
```

**Signals.** `os.kill(pid, signal.SIGTERM)` doesn't kill: it *asks* the
program to stop, so it can save and tidy up. `SIGKILL` stops it at once,
with no chance to clean up: only for programs that ignore SIGTERM. If the
process is already gone you get `ProcessLookupError`; if it isn't yours,
`PermissionError`.

**Testable by design.** Every function takes `proc_root` (default
`"/proc"`), and `stop()` takes the `kill` function to use. The checks
build a fake `/proc` in a temporary folder and pass a fake `kill` that
only writes down what it was asked, so no real program is harmed.

## Your tasks

`starter/patrol.py` has `decode_address()`, `listening()` (the sockets in
`net/tcp` in state `0A`, by port) and a `report()` that doesn't know the
owners yet. Extend it:

1. `owners(proc_root)`: `{inode: pid}` from every numbered folder's `fd/`
   links that start with `socket:[`. Skip folders you can't read.
2. `program_name(proc_root, pid)`: the text of `<pid>/comm`, stripped; `"?"`
   if it can't be read.
3. `report(proc_root)`: each listening socket with its `pid` and `name`
   (`None` and `"?"` if the owner is unknown).
4. `stop(port, proc_root, kill)` returns a message, sending `SIGTERM` once
   to each program on that port:
   - nobody there: `Nothing is listening on port 8080. It's free.`
   - owner unknown: `Port 8080 belongs to a program you can't see. Try with sudo.`
   - sent: `Asked python3 (pid 4242) to stop.`
   - gone already: `python3 (pid 4242) had already stopped.`
   - not allowed: `Not allowed to stop python3 (pid 4242). Try with sudo.`

Then try it for real: start `python3 -m http.server 8088` in another
terminal, run `python3 patrol.py`, then `python3 patrol.py stop 8088`.

## Done when

All 12 cases in `examples/EXAMPLES.md` pass. Three of them:

| Fake /proc | Call | Result |
|------------|------|--------|
| python3 (pid 4242) on 127.0.0.1:8080 | `report` | `{"port": 8080, ..., "pid": 4242, "name": "python3"}` |
| the same | `stop(8080)` | `Asked python3 (pid 4242) to stop.`, kill got `[4242, "SIGTERM"]` |
| nothing on 9999 | `stop(9999)` | `Nothing is listening on port 9999. It's free.` |

```bash
python3 -m unittest discover -s tests -v
```

## Stretch goal

Read `/proc/net/tcp6` too, for IPv6 sockets (each 4-byte group of the
address is reversed separately), and show `::1` and `::`.

## Reflect

- Why send SIGTERM first instead of SIGKILL?
- What's the risk in "stop whatever is on port N" if you don't show the
  user *what* it is first?

## Hints

<details><summary>Hint 1</summary>

```python
for entry in Path(proc_root).iterdir():
    if not entry.name.isdigit():
        continue
    try:
        for fd in (entry / "fd").iterdir():
            target = os.readlink(fd)
            ...
    except OSError:
        continue
```

</details>

<details><summary>Hint 2</summary>

`"socket:[51234]"[8:-1]` is `"51234"`.

</details>

<details><summary>Hint 3</summary>

Collect the distinct pids for the port first (one program can listen on
the same port twice, on two addresses), then build one message per pid
and join them with `"\n"`.

</details>
