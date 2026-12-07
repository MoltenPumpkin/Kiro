"""
Test helpers shared by this assignment's checks. You don't need to edit this.

It does three things:
  1. Finds the code to check: your `starter/` folder, unless the
     KIRO_LP_TARGET environment variable points somewhere else (the course
     tools use that to check the solutions).
  2. Runs one example case: calls a function, runs a script with
     arguments, typed input and files, or starts your web server and sends
     it requests.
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
    return json.loads(path.read_text(encoding="utf-8"))["cases"]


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
                  json (a body sent as JSON) or body (a text body),
                  show (only keep these keys of the answer),
                  show_headers (also report these answer headers)

    Each answer is {"status", "type" (the Content-Type, without
    "; charset=..."), "body" (JSON bodies are decoded)}.
    """
    with tempfile.TemporaryDirectory() as folder:
        folder = pathlib.Path(folder)
        shutil.copytree(TARGET, folder, dirs_exist_ok=True,
                        ignore=shutil.ignore_patterns("__pycache__", "*.db", "node_modules"))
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


def run_case(spec):
    """Run one case's input, whatever its kind."""
    if "call" in spec:
        return call(spec)
    if "run" in spec:
        return run(spec)
    if "http" in spec:
        return http(spec)
    raise ValueError(f"unknown case kind: {spec}")
