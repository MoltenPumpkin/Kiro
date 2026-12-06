"""
===============================================================================
 server.py  -  start Kiro
===============================================================================

     python3 server.py              then open http://localhost:8000
     python3 server.py --open       ...and open it in your browser
     python3 server.py --port 9000  use a different port

 Nothing to install: only Python 3.11 or newer. The page lives in web/ and
 the backend in backend/ (see backend/__init__.py for a map). Your data is
 in my_data.db; set KIRO_DB=other.db to use a different file.
===============================================================================
"""

import argparse
import webbrowser
from http.server import ThreadingHTTPServer

from backend import db
from backend.api import Handler


def main():
    parser = argparse.ArgumentParser(description="Run the Kiro tracker.")
    parser.add_argument("--port", type=int, default=8000, help="port to listen on (default 8000)")
    parser.add_argument("--open", action="store_true", help="open Kiro in your browser")
    args = parser.parse_args()

    db.initialize()                     # create or upgrade the database first

    # 127.0.0.1 = only this computer can connect, not others on your network.
    server = ThreadingHTTPServer(("127.0.0.1", args.port), Handler)
    url = f"http://localhost:{args.port}"
    print(f"Kiro is running at {url}  (database: {db.DB_FILE.name})  Ctrl+C stops it.")
    if args.open:
        webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")


if __name__ == "__main__":
    main()
