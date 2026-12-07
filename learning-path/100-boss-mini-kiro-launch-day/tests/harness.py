"""
Test helpers shared by this assignment's checks. You don't need to edit this.

It does three things:
  1. Finds the code to check: your `starter/` folder, unless the
     KIRO_LP_TARGET environment variable points somewhere else (the course
     tools use that to check the solutions).
  2. Runs one example case: calls a function, runs a script with
     arguments, typed input and files, starts your web server and sends
     it requests, or opens your page in a real browser and clicks around.
  3. Loads the example cases from `examples/cases.json`.
"""

import importlib
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

ASSIGNMENT = pathlib.Path(__file__).resolve().parent.parent
TARGET = pathlib.Path(os.environ.get("KIRO_LP_TARGET") or ASSIGNMENT / "starter").resolve()

# Let the tests `import` modules from the code being checked.
if str(TARGET) not in sys.path:
    sys.path.insert(0, str(TARGET))


def load_cases():
    """All example cases, as a list of dicts."""
    path = ASSIGNMENT / "examples" / "cases.json"
    cases = json.loads(path.read_text(encoding="utf-8"))["cases"]
    # In a full-stack assignment, Vitest checks the Vue cases (mounting a
    # component, or calling "src/file.js:function"); these checks take the rest.
    return [case for case in cases if not is_vue_case(case["input"])]


def is_vue_case(spec):
    return "mount" in spec or ":" in spec.get("call", "")


def plain(value):
    """Turn tuples into lists etc., the way the cases file stores values."""
    return json.loads(json.dumps(value, default=str))


def call(spec):
    """Call module.function(*args, **kwargs) and describe what happened."""
    module_name, function_name = spec["call"].rsplit(".", 1)
    module = importlib.import_module(module_name)
    function = getattr(module, function_name)
    try:
        result = function(*spec.get("args", []), **spec.get("kwargs", {}))
    except Exception as error:  # the case may expect an error
        return {"raises": type(error).__name__}
    return {"returns": plain(result)}


def run(spec):
    """Run a script in an empty temporary folder and describe what happened.

    spec keys:
      run      the script, relative to the code folder ("hamster.py")
      args     command-line arguments (list of strings)
      stdin    text typed into the program
      files    {name: text} written into the folder before running
      read     names of files to read back afterwards
      env      extra environment variables
      set      {variable: value}: before running, replace the line
               `variable = ...` at the start of the script with this value
               (how the checks try your program with different numbers)
    """
    with tempfile.TemporaryDirectory() as folder:
        folder = pathlib.Path(folder)
        for name, text in spec.get("files", {}).items():
            (folder / name).parent.mkdir(parents=True, exist_ok=True)
            (folder / name).write_text(text, encoding="utf-8")
        # Copy any helper modules next to the script, so imports work.
        for path in TARGET.glob("*.py"):
            shutil.copy(path, folder / path.name)
        if spec.get("set"):
            script = folder / spec["run"]
            text = script.read_text(encoding="utf-8")
            for name, value in spec["set"].items():
                pattern = rf"^{re.escape(name)}\s*=.*$"
                if not re.search(pattern, text, flags=re.M):
                    raise AssertionError(
                        f"{spec['run']} needs a line starting with `{name} = ` "
                        "so the checks can try other values. Put it back!")
                text = re.sub(pattern, lambda m: f"{name} = {value!r}", text, count=1, flags=re.M)
            script.write_text(text, encoding="utf-8")
        env = dict(os.environ, PYTHONIOENCODING="utf-8", **spec.get("env", {}))
        proc = subprocess.run(
            [sys.executable, spec["run"], *spec.get("args", [])],
            input=spec.get("stdin", ""),
            capture_output=True,
            text=True,
            encoding="utf-8",
            cwd=folder,
            env=env,
            timeout=20,
        )
        result = {"stdout": proc.stdout, "exit": proc.returncode}
        if proc.returncode != 0:
            # Only the last line: the error message, not the whole traceback.
            lines = proc.stderr.strip().splitlines()
            result["error"] = lines[-1] if lines else ""
        if spec.get("read"):
            result["files"] = {}
            for name in spec["read"]:
                path = folder / name
                result["files"][name] = path.read_text(encoding="utf-8") if path.exists() else None
        return result


# The program the "http" cases run: it starts the server on a free port in
# a background thread, sends each request in turn and prints the answers.
HTTP_RUNNER = r"""
import http.client, importlib, json, sys, threading
from http.server import ThreadingHTTPServer

spec = json.loads(sys.stdin.read())
sys.path.insert(0, ".")
module = importlib.import_module(spec["http"])
if spec.get("setup"):
    getattr(module, spec["setup"])()
server = ThreadingHTTPServer(("127.0.0.1", 0), getattr(module, spec.get("handler", "Handler")))
threading.Thread(target=server.serve_forever, daemon=True).start()
answers = []
for request in spec["requests"]:
    con = http.client.HTTPConnection("127.0.0.1", server.server_address[1], timeout=10)
    headers = dict(request.get("headers", {}))
    body = None
    if "json" in request:
        body = json.dumps(request["json"]).encode()
        headers.setdefault("Content-Type", "application/json")
    elif "body" in request:
        body = request["body"].encode()
    elif "zip" in request:
        # {"zip": {name: text}}: a ZIP file holding those files.
        import io, zipfile
        buffer = io.BytesIO()
        with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as archive:
            for name, text in request["zip"].items():
                archive.writestr(name, text)
        body = buffer.getvalue()
    try:
        con.request(request.get("method", "GET"), request["path"], body=body, headers=headers)
        response = con.getresponse()
        data = response.read()
    except Exception as error:
        answers.append({"error": type(error).__name__ + " (the server sent no answer)"})
        continue
    kind = (response.getheader("Content-Type") or "").split(";")[0].strip()
    text = data.decode("utf-8", "replace")
    if kind == "application/json":
        try:
            text = json.loads(data)
        except ValueError:
            pass
    answer = {"status": response.status, "type": kind, "body": text}
    for name in request.get("show_headers", []):
        answer[name] = response.getheader(name)
    if "show" in request:
        answer = {key: answer[key] for key in request["show"]}
    answers.append(answer)
    con.close()
server.shutdown()
print(json.dumps(answers))
"""


def http(spec):
    """Start the server in an empty temporary folder, send it requests and
    describe the answers.

    spec keys:
      http      the module whose `Handler` class answers requests
      setup     optional: a function in that module to call first
      files     {name: text} written into the folder first
      requests  a list of requests, each with:
                  method ("GET" if missing), path, headers,
                  json (a body sent as JSON), body (a text body) or
                  zip ({name: text}: a ZIP file holding those files),
                  show (only keep these keys of the answer),
                  show_headers (also report these answer headers)

    Each answer is {"status", "type" (the Content-Type, without
    "; charset=..."), "body" (JSON bodies are decoded)}.
    """
    with tempfile.TemporaryDirectory() as folder:
        folder = pathlib.Path(folder)
        shutil.copytree(TARGET, folder, dirs_exist_ok=True,
                        ignore=shutil.ignore_patterns("__pycache__", "*.db", "node_modules", "dist"))
        for name, text in spec.get("files", {}).items():
            (folder / name).parent.mkdir(parents=True, exist_ok=True)
            (folder / name).write_text(text, encoding="utf-8")
        env = dict(os.environ, PYTHONIOENCODING="utf-8", **spec.get("env", {}))
        proc = subprocess.run(
            [sys.executable, "-c", HTTP_RUNNER],
            input=json.dumps(spec), capture_output=True, text=True,
            encoding="utf-8", cwd=folder, env=env, timeout=30,
        )
        if proc.returncode != 0:
            lines = proc.stderr.strip().splitlines()
            return {"error": lines[-1] if lines else f"exit code {proc.returncode}"}
        return {"answers": json.loads(proc.stdout.strip().splitlines()[-1])}


# The program the "browser" cases run, in a temporary copy of the code
# folder: a web server in a background thread, then Chromium (through
# Playwright) opening the page and following the steps.
BROWSER_RUNNER = r"""
import functools, http.client, importlib, json, sys, threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

spec = json.loads(sys.stdin.read())
sys.path.insert(0, ".")

class Files(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass

if spec.get("server"):
    module = importlib.import_module(spec["server"])
    if spec.get("setup"):
        getattr(module, spec["setup"])()
    handler = module.Handler
else:
    handler = functools.partial(Files, directory=".")
server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
threading.Thread(target=server.serve_forever, daemon=True).start()
port = server.server_address[1]
base = f"http://localhost:{port}"

for request in spec.get("before", []):
    con = http.client.HTTPConnection("127.0.0.1", port, timeout=10)
    headers = {"X-Kiro": "1", "Host": f"localhost:{port}"}
    body = None
    if "json" in request:
        body = json.dumps(request["json"]).encode()
        headers["Content-Type"] = "application/json"
    con.request(request.get("method", "GET"), request["path"], body=body, headers=headers)
    con.getresponse().read()
    con.close()

from playwright.sync_api import sync_playwright

found, requests, errors = [], [], []

def fake_api(route):
    request = route.request
    path = request.url[len(base):]
    requests.append((request.method + " " + path + (" " + request.post_data if request.post_data else "")).strip())
    answer = spec["api"].get(request.method + " " + path)
    if answer is None:
        return route.fulfill(status=404, content_type="application/json", body=json.dumps({"error": "nothing here"}))
    route.fulfill(status=answer.get("status", 200), content_type="application/json",
                  body=json.dumps(answer.get("json")) if "json" in answer else answer.get("body", ""))

def seen(request):
    if "/api/" in request.url and "api" not in spec:
        path = request.url[len(base):]
        requests.append((request.method + " " + path + (" " + request.post_data if request.post_data else "")).strip())

with sync_playwright() as p:
    browser = p.chromium.launch()
    width, height = spec.get("viewport", [1000, 700])
    page = browser.new_page(viewport={"width": width, "height": height}, timezone_id=spec.get("tz", "UTC"))
    page.set_default_timeout(3000)
    page.on("pageerror", lambda error: errors.append(str(error).splitlines()[0]))
    page.on("request", seen)
    if "api" in spec:
        page.route("**/api/**", fake_api)

    def settle():
        try:
            page.wait_for_load_state("networkidle", timeout=3000)
        except Exception:
            pass
        page.wait_for_timeout(100)

    page.goto(base + "/" + spec["browser"].lstrip("/"))
    settle()
    for step in spec.get("steps", []):
        action, *args = step
        try:
            if action == "click":
                page.click(args[0])
                settle()
            elif action == "fill":
                page.fill(args[0], args[1])
                settle()
            elif action == "press":
                page.press(args[0], args[1])
                settle()
            elif action == "select":
                page.select_option(args[0], args[1])
                settle()
            elif action == "reload":
                page.reload()
                settle()
            elif action == "text":
                element = page.query_selector(args[0])
                found.append(None if element is None else " ".join(element.inner_text().split()))
            elif action == "texts":
                found.append([" ".join(e.inner_text().split()) for e in page.query_selector_all(args[0])])
            elif action == "count":
                found.append(len(page.query_selector_all(args[0])))
            elif action == "attr":
                element = page.query_selector(args[0])
                found.append(None if element is None else element.get_attribute(args[1]))
            elif action == "value":
                found.append(page.input_value(args[0]))
            elif action == "style":
                found.append(page.eval_on_selector(args[0], "(e, p) => getComputedStyle(e).getPropertyValue(p)", args[1]))
            elif action == "eval":
                found.append(page.evaluate(args[0]))
            elif action == "requests":
                found.append(list(requests))
                requests.clear()
            elif action == "errors":
                found.append(list(errors))
            else:
                found.append("unknown step " + action)
        except Exception as error:
            found.append({"error": str(error).splitlines()[0][:120]})
    browser.close()
server.shutdown()
print(json.dumps(found))
"""


def browser(spec):
    """Open a page in a real browser (Chromium, through Playwright) and
    follow some steps.

    spec keys:
      browser   the page to open, e.g. "index.html" (a query string is fine)
      server    optional: a module whose `Handler` serves the folder and the
                API (default: a plain file server)
      setup     optional: a function in that module to call first
      before    optional: requests sent to the server before the page opens
      api       optional: fake answers for the page's /api/ requests:
                {"GET /api/weather?city=Oslo": {"status": 200, "json": ...}}
                (anything else gets a 404)
      tz        the browser's time zone (default "UTC")
      viewport  [width, height] (default [1000, 700])
      steps     each step is a list:
                  ["click", selector]   ["fill", selector, text]
                  ["press", selector, key]   ["select", selector, value]
                  ["reload"]
                and these record what they find:
                  ["text", selector]   ["texts", selector]   ["count", selector]
                  ["attr", selector, name]   ["value", selector]
                  ["style", selector, css property]   ["eval", javascript]
                  ["requests"] (the /api/ requests since the last time)
                  ["errors"] (uncaught JavaScript errors so far)
    """
    with tempfile.TemporaryDirectory() as folder:
        folder = pathlib.Path(folder)
        shutil.copytree(TARGET, folder, dirs_exist_ok=True,
                        ignore=shutil.ignore_patterns("__pycache__", "*.db", "node_modules", "dist"))
        for name, text in spec.get("files", {}).items():
            (folder / name).parent.mkdir(parents=True, exist_ok=True)
            (folder / name).write_text(text, encoding="utf-8")
        proc = subprocess.run(
            [sys.executable, "-c", BROWSER_RUNNER],
            input=json.dumps(spec), capture_output=True, text=True,
            encoding="utf-8", cwd=folder, timeout=120,
        )
        if proc.returncode != 0:
            lines = proc.stderr.strip().splitlines()
            return {"error": lines[-1] if lines else f"exit code {proc.returncode}"}
        return {"found": json.loads(proc.stdout.strip().splitlines()[-1])}


def run_case(spec):
    """Run one case's input, whatever its kind."""
    if "call" in spec:
        return call(spec)
    if "run" in spec:
        return run(spec)
    if "http" in spec:
        return http(spec)
    if "browser" in spec:
        return browser(spec)
    raise ValueError(f"unknown case kind: {spec}")
