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
    # TODO
    return {}


def program_name(proc_root, pid):
    """A process's short name, or "?"."""
    # TODO
    return "?"


def report(proc_root="/proc"):
    """Each listening socket with the pid and name of its program."""
    # TODO: fill in pid and name
    return [dict(row, pid=None, name="?") for row in listening(proc_root)]


def stop(port, proc_root="/proc", kill=os.kill):
    """Ask the program(s) on `port` to stop. Returns a message."""
    # TODO
    return ""


def main():
    if len(sys.argv) == 3 and sys.argv[1] == "stop":
        print(stop(int(sys.argv[2])))
        return
    print(f"{'PORT':>6}  {'ADDRESS':<16} {'PID':>7}  PROGRAM")
    for row in report():
        print(f"{row['port']:>6}  {row['address']:<16} {row['pid'] or '-':>7}  {row['name']}")


if __name__ == "__main__":
    main()
