"""
probe.py: runs the client against the fake service, for the example cases.

play(steps, postcards=None, limited=()) starts fake_api on a free port, in a
temporary folder, with `postcards` (default: 7 sample cards, ids 1-7) and
`limited` pages answering 429 (a page listed twice answers 429 twice). Then each step:
  ["fetch_all", token]           postcards.fetch_all(...) -> the ids
  ["fetch_page", token, page]    postcards.fetch_page(...) -> the ids
  ["sync", token]                postcards.sync(..., "state.json") -> the ids
  ["add", n]                     n more postcards arrive on the service
  ["state"]                      the text of state.json (None if missing)
  ["write_state", text]          writes state.json
  ["requests"]                   the requests the service got since the last ["requests"]
A step that raises gives {"error": "ErrorName", "message": "..."}.
"""

import os
import tempfile
import threading
from http.server import ThreadingHTTPServer

import harness  # noqa: F401  (lets the imports below find the code being checked)
import fake_api
import postcards

PLACES = ["Lisbon", "Oslo", "Kyoto", "Porto", "Cairo", "Lima", "Hanoi", "Accra", "Quito", "Riga"]


def card(n):
    return {"id": n, "from": "Friend", "place": PLACES[(n - 1) % len(PLACES)], "text": f"Card {n}"}


def play(steps, postcards_count=7, limited=()):
    fake_api.set_up([card(n) for n in range(1, postcards_count + 1)], limited)
    server = ThreadingHTTPServer(("127.0.0.1", 0), fake_api.Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{server.server_address[1]}"
    results = []
    old = os.getcwd()
    with tempfile.TemporaryDirectory() as folder:
        os.chdir(folder)
        try:
            for name, *args in steps:
                try:
                    results.append(step(base, name, args))
                except Exception as error:
                    results.append({"error": type(error).__name__, "message": str(error)})
        finally:
            os.chdir(old)
            server.shutdown()
            server.server_close()
    return results


def step(base, name, args):
    if name == "fetch_all":
        return [c["id"] for c in postcards.fetch_all(base, *args)]
    if name == "fetch_page":
        return [c["id"] for c in postcards.fetch_page(base, *args)]
    if name == "sync":
        return [c["id"] for c in postcards.sync(base, args[0], "state.json")]
    if name == "add":
        start = len(fake_api.POSTCARDS) + 1
        fake_api.POSTCARDS.extend(card(n) for n in range(start, start + args[0]))
        return len(fake_api.POSTCARDS)
    if name == "state":
        if not os.path.exists("state.json"):
            return None
        with open("state.json", encoding="utf-8") as file:
            return file.read()
    if name == "write_state":
        with open("state.json", "w", encoding="utf-8") as file:
            file.write(args[0])
        return "written"
    if name == "requests":
        seen = list(fake_api.SEEN)
        fake_api.SEEN.clear()
        return seen
    raise ValueError(f"unknown step {name}")
