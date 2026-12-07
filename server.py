"""
===============================================================================
 server.py  -  start Kiro
===============================================================================

     python3 server.py              then open http://localhost:8000
     python3 server.py --open       ...and open it in your browser
     python3 server.py --port 9000  use a different port

 Stop it with Ctrl+C in the terminal it's running in. (README.md explains
 how to stop a copy running somewhere you can't see.)

 Nothing to install: only Python 3.11 or newer. The page lives in web/ and
 the backend in backend/ (see backend/__init__.py for a map). Your data is
 in my_data.db; set KIRO_DB=other.db to use a different file.
===============================================================================
"""

import argparse
import errno
import signal
import sys
import webbrowser
from http.server import ThreadingHTTPServer

from backend import db
from backend.api import Handler


def stop_on_terminate(signum, frame):
    """
    The "please stop" signal (SIGTERM), sent by `kiro stop`, `kiro kill`,
    systemd and the `kill` command, ends Kiro the same clean way Ctrl+C does.
    Setting this explicitly matters: a program started from some terminals
    or editors inherits "ignore SIGTERM", and would then refuse to stop.
    """
    raise KeyboardInterrupt


def main():
    parser = argparse.ArgumentParser(description="Run the Kiro tracker.")
    parser.add_argument("--port", type=int, default=8000, help="port to listen on (default 8000)")
    parser.add_argument("--open", action="store_true", help="open Kiro in your browser")
    args = parser.parse_args()

    # Create the database (a new, empty one if the file doesn't exist yet)
    # or upgrade an older one, before anything else.
    is_new = not db.DB_FILE.exists()
    db.initialize()

    # 127.0.0.1 = only this computer can connect, not others on your network.
    try:
        server = ThreadingHTTPServer(("127.0.0.1", args.port), Handler)
    except OSError as error:
        if error.errno != errno.EADDRINUSE:
            raise
        # Usually Kiro is already running (maybe in another terminal).
        sys.exit(
            f"Port {args.port} is already in use, probably by Kiro running somewhere else.\n"
            f"Either open http://localhost:{args.port} and use that one, start this one on another\n"
            f"port (python3 server.py --port {args.port + 1}), or stop the other one\n"
            f"(on Linux: python3 kiro.py kill {args.port}; or see README.md, \"Stopping Kiro\").\n"
            f"If Kiro runs as a background service, `python3 kiro.py` shows it."
        )

    signal.signal(signal.SIGTERM, stop_on_terminate)

    url = f"http://localhost:{args.port}"
    print(f"Kiro is running at {url}")
    print(f"Database: {db.DB_FILE}" + ("  (new and empty)" if is_new else ""))
    print("Press Ctrl+C to stop.")
    if args.open:
        webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")
    finally:
        server.server_close()           # free the port straight away


if __name__ == "__main__":
    main()
