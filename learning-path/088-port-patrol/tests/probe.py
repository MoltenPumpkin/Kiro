"""
probe.py: builds a fake /proc in a temporary folder for the example cases.

play(sockets, processes, call, kill_says=None)
  sockets    [[address, port, state, inode]], e.g. ["127.0.0.1", 8080, "0A", "51234"]
             (state "0A" is listening; "01" is a connection)
  processes  {pid: {"name": "python3", "sockets": [inodes]}}; add "hidden": true
             for a process whose fd/ folder can't be read (another user's)
  call       ["report"], ["owners"], ["stop", port] or ["program_name", pid]
  kill_says  {pid: "gone" | "denied"}: how the fake kill answers for that pid
Returns {"result": ..., "kill": [[pid, signal name], ...]}.
"""

import os
import pathlib
import tempfile

import harness  # noqa: F401  (lets `import patrol` find the code being checked)
import patrol

HEADER = ("  sl  local_address rem_address   st tx_queue rx_queue tr tm->when "
          "retrnsmt   uid  timeout inode\n")


def hex_address(address, port):
    host = "".join(f"{int(part):02X}" for part in reversed(address.split(".")))
    return f"{host}:{port:04X}"


def build(root, sockets, processes):
    (root / "net").mkdir()
    lines = [HEADER]
    for number, (address, port, state, inode) in enumerate(sockets):
        lines.append(f"{number:4}: {hex_address(address, port)} 00000000:0000 {state} "
                     f"00000000:00000000 00:00000000 00000000  1000        0 {inode} 1 0000000000000000 100 0 0 10 0\n")
    (root / "net" / "tcp").write_text("".join(lines))
    (root / "self").mkdir()                      # not a number: must be skipped
    for pid, info in processes.items():
        folder = root / str(pid)
        folder.mkdir()
        (folder / "comm").write_text(info["name"] + "\n")
        if info.get("hidden"):
            continue                             # no fd/ to look into
        (folder / "fd").mkdir()
        os.symlink("/dev/null", folder / "fd" / "0")
        for number, inode in enumerate(info.get("sockets", []), 3):
            os.symlink(f"socket:[{inode}]", folder / "fd" / str(number))


def play(sockets, processes, call, kill_says=None):
    kill_says = kill_says or {}
    killed = []

    def fake_kill(pid, sig):
        killed.append([pid, sig.name])
        answer = kill_says.get(str(pid))
        if answer == "gone":
            raise ProcessLookupError(pid)
        if answer == "denied":
            raise PermissionError(pid)

    with tempfile.TemporaryDirectory() as folder:
        root = pathlib.Path(folder)
        build(root, sockets, processes)
        name, *args = call
        if name == "stop":
            result = patrol.stop(*args, proc_root=str(root), kill=fake_kill)
        elif name == "program_name":
            result = patrol.program_name(str(root), *args)
        else:
            result = getattr(patrol, name)(proc_root=str(root))
    if isinstance(result, dict):
        result = {str(key): value for key, value in sorted(result.items())}
    return {"result": result, "kill": killed}
