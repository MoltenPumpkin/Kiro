"""
patrol.py: who's listening on which port (Linux).

    python3 patrol.py              list the listening ports
    python3 patrol.py stop PORT    ask the program on PORT to stop
"""

import os
import signal
import sys
from pathlib import Path

LISTEN = "0A"


def decode_address(text):
    """/proc/net/tcp's hex, byte-reversed form: "0100007F:1F90" -> ("127.0.0.1", 8080)."""
    host, port = text.split(":")
    address = ".".join(str(byte) for byte in reversed(bytes.fromhex(host)))
    return address, int(port, 16)


def listening(proc_root="/proc"):
    """Every listening TCP socket: [{"address", "port", "inode"}], by port."""
    try:
        lines = (Path(proc_root) / "net" / "tcp").read_text().splitlines()[1:]
    except OSError:
        return []
    sockets = []
    for line in lines:
        fields = line.split()
        if len(fields) < 10 or fields[3] != LISTEN:
            continue
        address, port = decode_address(fields[1])
        sockets.append({"address": address, "port": port, "inode": fields[9]})
    return sorted(sockets, key=lambda row: (row["port"], row["address"]))


def owners(proc_root="/proc"):
    """{socket inode: pid}, for the processes we're allowed to look into."""
    found = {}
    for entry in Path(proc_root).iterdir():
        if not entry.name.isdigit():
            continue
        try:
            for fd in (entry / "fd").iterdir():
                target = os.readlink(fd)
                if target.startswith("socket:["):
                    found[target[8:-1]] = int(entry.name)
        except OSError:
            continue                     # not ours, or it just exited
    return found


def program_name(proc_root, pid):
    """A process's short name, or "?"."""
    try:
        return (Path(proc_root) / str(pid) / "comm").read_text().strip() or "?"
    except OSError:
        return "?"


def report(proc_root="/proc"):
    """Each listening socket with the pid and name of its program."""
    found = owners(proc_root)
    rows = []
    for row in listening(proc_root):
        pid = found.get(row["inode"])
        name = program_name(proc_root, pid) if pid is not None else "?"
        rows.append(dict(row, pid=pid, name=name))
    return rows


def stop(port, proc_root="/proc", kill=os.kill):
    """Ask the program(s) on `port` to stop. Returns a message."""
    rows = [row for row in report(proc_root) if row["port"] == port]
    if not rows:
        return f"Nothing is listening on port {port}. It's free."
    messages = []
    seen = set()
    for row in rows:
        pid = row["pid"]
        if pid is None:
            messages.append(f"Port {port} belongs to a program you can't see. Try with sudo.")
            continue
        if pid in seen:
            continue
        seen.add(pid)
        what = f"{row['name']} (pid {pid})"
        try:
            kill(pid, signal.SIGTERM)
        except ProcessLookupError:
            messages.append(f"{what} had already stopped.")
        except PermissionError:
            messages.append(f"Not allowed to stop {what}. Try with sudo.")
        else:
            messages.append(f"Asked {what} to stop.")
    return "\n".join(dict.fromkeys(messages))


def main():
    if len(sys.argv) == 3 and sys.argv[1] == "stop":
        print(stop(int(sys.argv[2])))
        return
    print(f"{'PORT':>6}  {'ADDRESS':<16} {'PID':>7}  PROGRAM")
    for row in report():
        print(f"{row['port']:>6}  {row['address']:<16} {row['pid'] or '-':>7}  {row['name']}")


if __name__ == "__main__":
    main()
