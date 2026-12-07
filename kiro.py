#!/usr/bin/env python3
"""
===============================================================================
 kiro.py  -  the `kiro` terminal command: run Kiro in the background, see
             and free ports, and log data (Linux)
===============================================================================

 Run it as `python3 kiro.py ...`, or once `kiro link` has added the `kiro`
 command, just `kiro ...` from any folder:

   kiro                      dashboard: is Kiro running, where, which ports
   kiro install [--port N] [--boot]
                             run Kiro in the background from now on: it
                             starts when you log in (with --boot, when the
                             computer starts) and restarts if it crashes
   kiro uninstall            stop it and remove it from starting
   kiro start | stop | restart
   kiro status               the service's state, process and address
   kiro logs [-f]            its recent messages (-f keeps following them)
   kiro open                 open Kiro in your browser
   kiro ports [--all]        listening ports and the program on each
                             (--all: not only the ones you can manage)
   kiro kill PORT [--force]  stop the program listening on PORT
   kiro link                 add the `kiro` command (~/.local/bin/kiro)
   kiro unlink               remove it again

   kiro log | metrics | show | export ...
                             the data commands of app.py, e.g.
                             `kiro log water` (see `kiro log --help`)

 How "in the background" works: systemd, which starts and watches programs
 on Linux, runs Kiro as a *user service*, a small file at
     ~/.config/systemd/user/kiro.service
 that says how to start it. `kiro install` writes that file and turns it on;
 everything else here is a friendlier front for systemctl and journalctl.
 With --boot it also turns on "lingering" (loginctl enable-linger), so your
 services run from startup even before you log in.

 Ports are read straight from Linux (/proc/net/tcp and /proc), so nothing
 extra like lsof needs installing.
===============================================================================
"""

import argparse
import os
import shutil
import signal
import subprocess
import sys
import time
import urllib.request
import webbrowser
from pathlib import Path

if sys.version_info < (3, 11):
    sys.exit(f"Kiro needs Python 3.11 or newer (this is {sys.version.split()[0]}).")


# -----------------------------------------------------------------------------
# Where things are
# -----------------------------------------------------------------------------

ROOT = Path(__file__).resolve().parent             # the Kiro folder
SERVICE = "kiro"                                   # systemd unit: kiro.service
UNIT_DIR = Path.home() / ".config" / "systemd" / "user"
UNIT_FILE = UNIT_DIR / f"{SERVICE}.service"
LINK = Path.home() / ".local" / "bin" / "kiro"     # the `kiro` command
DEFAULT_PORT = 8000

# The data commands handed over to app.py.
DATA_COMMANDS = {"log", "metrics", "show", "export"}


# -----------------------------------------------------------------------------
# Small helpers for the terminal
# -----------------------------------------------------------------------------

def use_color():
    return sys.stdout.isatty() and os.environ.get("NO_COLOR") is None


def paint(text, code):
    """Color text for a terminal: paint("ok", "32") is green."""
    return f"\033[{code}m{text}\033[0m" if use_color() else text


def green(text): return paint(text, "32")
def red(text): return paint(text, "31")
def yellow(text): return paint(text, "33")
def dim(text): return paint(text, "2")
def bold(text): return paint(text, "1")


def fail(message):
    """Stop with an error message (exit code 1)."""
    sys.exit(red("Error: ") + message)


def run(*command, check=True, capture=False):
    """Run a program, e.g. run("systemctl", "--user", "start", "kiro")."""
    try:
        result = subprocess.run(command, check=False, text=True,
                                capture_output=capture)
    except FileNotFoundError:
        fail(f"'{command[0]}' isn't installed. This command needs systemd (most Linux systems have it).")
    if check and result.returncode != 0:
        detail = (result.stderr or "").strip() if capture else ""
        fail(f"'{' '.join(command)}' failed{': ' + detail if detail else ''}")
    return result


def systemctl(*args, check=True, capture=False):
    """systemctl for this user's own services (no sudo needed)."""
    return run("systemctl", "--user", *args, check=check, capture=capture)


# -----------------------------------------------------------------------------
# Ports: what's listening, read from /proc
# -----------------------------------------------------------------------------

LISTEN = "0A"         # the state code for "listening" in /proc/net/tcp


def decode_address(text, ipv6):
    """
    /proc/net/tcp writes addresses in hex, byte-reversed:
    "0100007F:1F40" -> ("127.0.0.1", 8000).
    """
    host, port = text.split(":")
    raw = bytes.fromhex(host)
    if not ipv6:
        address = ".".join(str(b) for b in reversed(raw))
    else:
        # Four 32-bit words, each byte-reversed.
        words = [raw[i:i + 4][::-1] for i in range(0, 16, 4)]
        flat = b"".join(words)
        groups = [flat[i:i + 2].hex() for i in range(0, 16, 2)]
        address = ":".join(group.lstrip("0") or "0" for group in groups)
        address = {"0:0:0:0:0:0:0:0": "::", "0:0:0:0:0:0:0:1": "::1"}.get(address, address)
        if address.startswith("0:0:0:0:0:ffff:"):              # IPv4 inside IPv6
            tail = flat[12:]
            address = ".".join(str(b) for b in tail)
    return address, int(port, 16)


def listening_sockets():
    """
    Every listening TCP socket: a list of dicts with address, port, uid
    (the owning user's number) and inode (its ID, for finding the program).
    """
    sockets = []
    for name, ipv6 in (("/proc/net/tcp", False), ("/proc/net/tcp6", True)):
        try:
            lines = Path(name).read_text().splitlines()[1:]
        except OSError:
            continue                     # e.g. no IPv6 on this system
        for line in lines:
            fields = line.split()
            if len(fields) < 10 or fields[3] != LISTEN:
                continue
            address, port = decode_address(fields[1], ipv6)
            sockets.append({"address": address, "port": port,
                            "uid": int(fields[7]), "inode": fields[9]})
    return sockets


def socket_owners():
    """
    inode -> process ID, by looking through each process's open files
    (/proc/<pid>/fd). Only your own processes can be looked into, unless
    run with sudo; other users' sockets show no program.
    """
    owners = {}
    for entry in Path("/proc").iterdir():
        if not entry.name.isdigit():
            continue
        try:
            for fd in (entry / "fd").iterdir():
                target = os.readlink(fd)
                if target.startswith("socket:["):
                    owners[target[8:-1]] = int(entry.name)
        except OSError:
            continue                     # not ours, or it just exited
    return owners


def process_info(pid):
    """A process's short name and full command line ("" if unreadable)."""
    try:
        name = Path(f"/proc/{pid}/comm").read_text().strip()
        command = Path(f"/proc/{pid}/cmdline").read_bytes().replace(b"\0", b" ").decode(errors="replace").strip()
        return name, command
    except OSError:
        return "?", ""


def is_kiro(pid, command):
    """Whether a process is a Kiro server (this copy's server.py)."""
    if "server.py" not in command:
        return False
    try:
        cwd = Path(os.readlink(f"/proc/{pid}/cwd"))
    except OSError:
        cwd = None
    return str(ROOT / "server.py") in command or cwd == ROOT


def ports(show_all=False):
    """
    Listening ports with their programs, sorted by port. By default only
    ports whose program you can see (your own), which are the ones you can
    stop without sudo.
    """
    owners = socket_owners()
    me = os.getuid()
    seen = {}
    for sock in listening_sockets():
        pid = owners.get(sock["inode"])
        if pid is None and not show_all and sock["uid"] != me:
            continue
        name, command = process_info(pid) if pid else ("?", "")
        if not show_all and pid is None:
            continue
        # One row per port and program (IPv4 and IPv6 often both listen).
        key = (sock["port"], pid)
        if key in seen:
            seen[key]["address"] += f", {sock['address']}"
            continue
        seen[key] = {**sock, "pid": pid, "name": name, "command": command,
                     "kiro": bool(pid) and is_kiro(pid, command)}
    return sorted(seen.values(), key=lambda row: (row["port"], row["pid"] or 0))


def print_ports(rows):
    if not rows:
        print(dim("Nothing of yours is listening on any port."))
        return
    print(bold(f"{'PORT':>6}  {'PID':>7}  {'PROGRAM':<16} {'ADDRESS':<22} COMMAND"))
    for row in rows:
        command = row["command"] or dim("(another user's program; use sudo to see it)")
        if len(command) > 70:
            command = command[:67] + "..."
        # Pad before coloring, so the columns stay lined up.
        label = f"{('kiro' if row['kiro'] else row['name'])[:15]:<16}"
        label = green(label) if row["kiro"] else label
        pid = str(row["pid"]) if row["pid"] else "?"
        print(f"{row['port']:>6}  {pid:>7}  {label} {row['address']:<22} {command}")


# -----------------------------------------------------------------------------
# The service (systemd)
# -----------------------------------------------------------------------------

def unit_escape(text):
    """
    Make text safe inside a systemd unit file, where "%" starts a
    placeholder (%h = home folder ...) and must be written "%%".
    """
    return str(text).replace("%", "%%")


def unit_quote(text):
    """
    One quoted word for ExecStart= or Environment=. systemd splits those
    lines at spaces, so a path like "/home/me/kiro + claude/Kiro/server.py"
    must be in double quotes, with any \\ or " inside escaped. "$" would
    start a variable there, so it's doubled too.
    """
    text = unit_escape(text).replace("\\", "\\\\").replace('"', '\\"').replace("$", "$$")
    return f'"{text}"'


def unit_text(port):
    """The kiro.service file: how systemd starts and watches Kiro."""
    db = os.environ.get("KIRO_DB")
    environment = f"Environment={unit_quote('KIRO_DB=' + str(Path(db).resolve()))}\n" if db else ""
    return f"""# Kiro tracker, written by `kiro install` ({unit_escape(ROOT / 'kiro.py')}).
# Change it with `kiro install` again, remove it with `kiro uninstall`.
[Unit]
Description=Kiro personal tracker (http://localhost:{port})
After=network.target

[Service]
Type=simple
WorkingDirectory={unit_escape(ROOT)}
ExecStart={unit_quote(sys.executable)} {unit_quote(ROOT / 'server.py')} --port {port}
{environment}# Show Python's messages in `kiro logs` straight away.
Environment=PYTHONUNBUFFERED=1
# Start again 3 seconds after a crash (not after a normal stop).
Restart=on-failure
RestartSec=3

[Install]
WantedBy=default.target
"""


def installed():
    return UNIT_FILE.exists()


def installed_port():
    """The port in the installed service file (or None)."""
    if not installed():
        return None
    text = UNIT_FILE.read_text()
    marker = "--port "
    if marker in text:
        return int(text.split(marker, 1)[1].split()[0])
    return DEFAULT_PORT


def service_state():
    """
    The service as systemd sees it: a dict with active ("active",
    "inactive", "failed" ...), sub, pid, enabled. None if systemd's user
    manager isn't reachable (e.g. inside a container).
    """
    if not shutil.which("systemctl"):
        return None
    result = systemctl("show", SERVICE, "--property=ActiveState,SubState,MainPID,UnitFileState",
                       check=False, capture=True)
    if result.returncode != 0:
        return None
    values = dict(line.split("=", 1) for line in result.stdout.splitlines() if "=" in line)
    return {
        "active": values.get("ActiveState", "unknown"),
        "sub": values.get("SubState", ""),
        "pid": int(values.get("MainPID") or 0) or None,
        "enabled": values.get("UnitFileState", "") == "enabled",
    }


def lingering():
    """Whether this user's services start at boot (loginctl enable-linger)."""
    user = os.environ.get("USER") or ""
    return Path(f"/var/lib/systemd/linger/{user}").exists()


def responds(port):
    """Whether a Kiro server answers on this port."""
    try:
        with urllib.request.urlopen(f"http://localhost:{port}/api/trackers", timeout=1.5) as response:
            return response.status == 200
    except OSError:
        return False


def crashing(state):
    """
    Whether the service keeps failing: "failed" (systemd gave up), or
    "activating (auto-restart)", the pause before its next retry.
    """
    return bool(state) and (state["active"] == "failed" or state["sub"] == "auto-restart")


def describe(state):
    """The service's state in words, colored."""
    if state["active"] == "active":
        return green(f"running (pid {state['pid']})")
    if state["active"] == "failed":
        return red("crashed, stopped retrying") + dim("  (kiro logs shows why, kiro restart retries)")
    if state["sub"] == "auto-restart":
        return red("keeps crashing, retrying every few seconds") + dim("  (kiro logs shows why)")
    if state["active"] == "activating":
        return yellow("starting")
    return yellow(state["active"])


def show_recent_logs(lines=15):
    """Print the service's last messages, e.g. the error after a failed start."""
    print(dim(f"Last {lines} messages (kiro logs shows more):"))
    run("journalctl", "--user", "-u", SERVICE, "-n", str(lines), "--no-pager", "-o", "cat", check=False)


def need_systemd():
    if service_state() is None:
        fail("can't reach systemd for your user. This needs a normal Linux login "
             "with systemd (it doesn't work inside most containers or WSL 1).")


def wait_until_up(port, seconds=10):
    """
    Wait for a freshly started Kiro to answer, up to `seconds`. Gives up
    early (False) as soon as systemd reports it crashed.
    """
    deadline = time.time() + seconds
    while time.time() < deadline:
        if responds(port):
            return True
        if crashing(service_state()):
            return False
        time.sleep(0.4)
    return False


def report_start(port, done):
    """After starting the service: say it's up, or show why it isn't."""
    if wait_until_up(port):
        print(green(f"{done} It's answering at http://localhost:{port}"))
        return
    state = service_state()
    if crashing(state):
        print(red("Kiro couldn't start; it exits straight away.") + " Here's why:")
        show_recent_logs()
    else:
        print(yellow(f"{done} It isn't answering yet.") + " Check `kiro` in a moment, or `kiro logs`.")


# -----------------------------------------------------------------------------
# Commands
# -----------------------------------------------------------------------------

def command_dashboard(args):
    """`kiro` on its own: everything at a glance."""
    print(bold("Kiro") + dim(f"   {ROOT}"))
    print()
    command_status(args, short=True)
    print()
    rows = [row for row in ports() if row["kiro"]]
    if rows:
        print(bold("Kiro servers running:"))
        print_ports(rows)
        print()
    print(dim("kiro ports   all your listening ports      kiro help   every command"))


def command_status(args, short=False):
    state = service_state()
    port = installed_port()
    if state is None:
        print(f"Background service: {yellow('systemd not reachable here')}")
    elif not installed():
        print(f"Background service: {dim('not installed')}  (kiro install)")
    else:
        shown = describe(state)
        print(f"Background service: {shown}")
        startup = "at login" if state["enabled"] else "off"
        if state["enabled"] and lingering():
            startup = "at boot"
        print(f"Starts by itself:   {startup}")
        print(f"Address:            http://localhost:{port}"
              + ("" if state["active"] != "active" else
                 (green("  answering") if responds(port) else yellow("  not answering yet"))))
    if not short:
        print(f"Service file:       {UNIT_FILE if installed() else dim('none')}")
        print(f"Database:           {os.environ.get('KIRO_DB') or ROOT / 'my_data.db'}")
        print(f"`kiro` command:     {LINK if LINK.exists() else dim('not added (kiro link)')}")


def command_install(args):
    need_systemd()
    port = args.port

    # Something else (often a Kiro started by hand) already on that port?
    taken = [row for row in ports() if row["port"] == port]
    current = service_state()
    service_pid = current["pid"] if current else None
    others = [row for row in taken if row["pid"] != service_pid]
    if others:
        row = others[0]
        what = "a Kiro started by hand" if row["kiro"] else f"'{row['name']}' (pid {row['pid']})"
        fail(f"port {port} is in use by {what}. Stop it first (kiro kill {port}) "
             f"or install on another port (kiro install --port {port + 1}).")

    UNIT_DIR.mkdir(parents=True, exist_ok=True)
    UNIT_FILE.write_text(unit_text(port))
    systemctl("daemon-reload")
    systemctl("enable", SERVICE, capture=True)
    # Clear any "crashed" mark left by an earlier, broken install.
    systemctl("reset-failed", SERVICE, check=False, capture=True)
    systemctl("restart", SERVICE)
    print(green("Installed.") + f" Kiro runs in the background: http://localhost:{port}")

    if args.boot:
        user = os.environ.get("USER") or ""
        run("loginctl", "enable-linger", user)
        print("It starts when the computer starts, even before you log in.")
    else:
        print("It starts whenever you log in. (Add --boot to start it with the computer.)")

    report_start(port, "Running.")
    if not LINK.exists():
        print(dim("Tip: `python3 kiro.py link` adds the `kiro` command."))


def command_uninstall(args):
    if not installed():
        print("The background service isn't installed.")
        return
    if service_state() is not None:
        systemctl("disable", "--now", SERVICE, check=False, capture=True)
    UNIT_FILE.unlink()
    if service_state() is not None:
        systemctl("daemon-reload", check=False)
    print("Removed. Kiro no longer runs in the background (your data is untouched).")
    if lingering():
        print(dim("Your other user services still start at boot. To turn that off too:"
                  f" loginctl disable-linger {os.environ.get('USER', '')}"))


def require_installed():
    if not installed():
        fail("the background service isn't installed yet. Run: kiro install")
    need_systemd()


def command_start(args):
    require_installed()
    # After repeated crashes systemd refuses to start it again until its
    # "failed" mark is cleared; clear it first.
    systemctl("reset-failed", SERVICE, check=False, capture=True)
    systemctl("start", SERVICE)
    report_start(installed_port(), "Started.")


def command_stop(args):
    require_installed()
    systemctl("stop", SERVICE)
    print("Stopped. (It still starts by itself next time; `kiro uninstall` turns that off.)")


def command_restart(args):
    require_installed()
    # After repeated crashes systemd refuses to start it again until its
    # "failed" mark is cleared; clear it first.
    systemctl("reset-failed", SERVICE, check=False, capture=True)
    systemctl("restart", SERVICE)
    report_start(installed_port(), "Restarted.")


def command_logs(args):
    require_installed()
    command = ["journalctl", "--user", "-u", SERVICE, "-n", str(args.lines), "--no-pager"]
    if args.follow:
        command = ["journalctl", "--user", "-u", SERVICE, "-n", str(args.lines), "-f"]
    try:
        run(*command, check=False)
    except KeyboardInterrupt:
        pass


def command_open(args):
    port = installed_port()
    running = [row for row in ports() if row["kiro"]]
    if running:
        port = running[0]["port"]
    port = port or DEFAULT_PORT
    url = f"http://localhost:{port}"
    if not responds(port):
        print(yellow(f"Nothing answers at {url}.") + " Start Kiro first (kiro start, or python3 server.py).")
        return
    print(f"Opening {url}")
    webbrowser.open(url)


def command_ports(args):
    print_ports(ports(show_all=args.all))


def gone(pid):
    """Whether a process has ended (an ended one waiting to be tidied, a "zombie", counts)."""
    try:
        status = Path(f"/proc/{pid}/stat").read_text()
    except OSError:
        return True
    return status.rsplit(")", 1)[1].split()[0] == "Z"


def command_kill(args):
    port = args.port
    rows = [row for row in ports(show_all=True) if row["port"] == port]
    if not rows:
        print(f"Nothing is listening on port {port}. It's free.")
        return
    state = service_state()
    for row in rows:
        pid = row["pid"]
        if pid is None:
            fail(f"port {port} belongs to another user's program. Try: sudo {sys.executable} {ROOT / 'kiro.py'} kill {port}")

        # The background service would just start again; stop it properly.
        if state and installed() and state["pid"] == pid:
            systemctl("stop", SERVICE)
            print(f"Stopped the Kiro background service (it was using port {port}).")
            print(dim("It starts again at next login; `kiro uninstall` removes it."))
            continue

        what = f"{'the Kiro server' if row['kiro'] else row['name']} (pid {pid})"
        try:
            os.kill(pid, signal.SIGKILL if args.force else signal.SIGTERM)
        except ProcessLookupError:
            continue
        except PermissionError:
            fail(f"not allowed to stop {what}. Try with sudo.")
        # Give it a moment to exit by itself.
        for _ in range(25):
            time.sleep(0.2)
            if gone(pid):
                break
        if not gone(pid):
            fail(f"{what} is still running. Force it with: kiro kill {port} --force")
        print(f"Stopped {what}. Port {port} is free.")


def command_link(args):
    LINK.parent.mkdir(parents=True, exist_ok=True)
    target = ROOT / "kiro.py"
    target.chmod(target.stat().st_mode | 0o111)        # make it runnable
    if LINK.is_symlink() or LINK.exists():
        LINK.unlink()
    LINK.symlink_to(target)
    print(f"Added the `kiro` command ({LINK} -> {target}).")
    on_path = str(LINK.parent) in os.environ.get("PATH", "").split(os.pathsep)
    if not on_path:
        print(yellow(f"{LINK.parent} isn't on your PATH yet.") + " Add this line to ~/.bashrc, then open a new terminal:")
        print('    export PATH="$HOME/.local/bin:$PATH"')
    else:
        print("Try it: kiro")


def command_unlink(args):
    if LINK.is_symlink() or LINK.exists():
        LINK.unlink()
        print(f"Removed {LINK}.")
    else:
        print("The `kiro` command wasn't added.")


# -----------------------------------------------------------------------------
# Reading the command line
# -----------------------------------------------------------------------------

def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv

    # Data commands go to app.py unchanged: `kiro log water` = `app.py log water`.
    if argv and argv[0] in DATA_COMMANDS:
        sys.path.insert(0, str(ROOT))
        os.chdir(ROOT)
        import app
        sys.argv = ["kiro"] + argv
        app.main()
        return

    parser = argparse.ArgumentParser(
        prog="kiro", description="Run Kiro in the background, manage ports, and log data.",
        epilog="Data commands (from app.py): kiro log | metrics | show | export  (e.g. kiro log water)")
    commands = parser.add_subparsers(dest="command")

    install = commands.add_parser("install", help="run Kiro in the background from now on")
    install.add_argument("--port", type=int, default=DEFAULT_PORT, help=f"port (default {DEFAULT_PORT})")
    install.add_argument("--boot", action="store_true", help="start with the computer, not just at login")
    install.set_defaults(run=command_install)

    commands.add_parser("uninstall", help="stop it and remove it from starting").set_defaults(run=command_uninstall)
    commands.add_parser("start", help="start the background service").set_defaults(run=command_start)
    commands.add_parser("stop", help="stop the background service").set_defaults(run=command_stop)
    commands.add_parser("restart", help="restart it (after updating Kiro)").set_defaults(run=command_restart)
    commands.add_parser("status", help="is it running, and where").set_defaults(run=command_status)

    logs = commands.add_parser("logs", help="its recent messages")
    logs.add_argument("-f", "--follow", action="store_true", help="keep showing new messages (Ctrl+C ends)")
    logs.add_argument("-n", "--lines", type=int, default=50, help="how many lines (default 50)")
    logs.set_defaults(run=command_logs)

    commands.add_parser("open", help="open Kiro in your browser").set_defaults(run=command_open)

    port_list = commands.add_parser("ports", help="listening ports and their programs")
    port_list.add_argument("--all", action="store_true", help="include other users' ports")
    port_list.set_defaults(run=command_ports)

    kill = commands.add_parser("kill", help="stop the program on a port")
    kill.add_argument("port", type=int)
    kill.add_argument("--force", action="store_true", help="force it (SIGKILL) if it won't stop")
    kill.set_defaults(run=command_kill)

    commands.add_parser("link", help="add the `kiro` command to ~/.local/bin").set_defaults(run=command_link)
    commands.add_parser("unlink", help="remove the `kiro` command").set_defaults(run=command_unlink)
    commands.add_parser("help", help="show this help").set_defaults(run=lambda a: parser.print_help())

    args = parser.parse_args(argv)
    if not args.command:
        command_dashboard(args)
        return
    args.run(args)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print()
