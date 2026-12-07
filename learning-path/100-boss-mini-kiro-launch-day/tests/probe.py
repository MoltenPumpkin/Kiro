"""
probe.py: checks your finished mini-Kiro the way a user would meet it.

  audit(path)   builds the app (once), starts server.py with a fresh
                database holding Water (count, 2 on 7 December), Sleep
                (number, 7.5 on 6 December) and Stretch (yes / no, done on
                7 December), opens `path` in Chromium and runs audit.js.
                Gives {"heading": the page's h2, "issues": [...],
                "fits_a_phone": no sideways scrolling at 360 px wide}.
  suites()      runs your own suites and linter on a copy of your project.

Both work on copies: nothing in your folder changes.
"""

import atexit
import json
import os
import pathlib
import re
import shutil
import socket
import subprocess
import sys
import tempfile
import time
import urllib.request

import harness

TARGET = harness.TARGET
AUDIT = (pathlib.Path(__file__).parent / "audit.js").read_text(encoding="utf-8")
TIMEOUT = 180
_built = {}


def copy_project():
    folder = pathlib.Path(tempfile.mkdtemp(prefix="launch-"))
    atexit.register(shutil.rmtree, folder, True)
    project = folder / "project"
    shutil.copytree(TARGET, project, ignore=shutil.ignore_patterns(
        "node_modules", "dist", "__pycache__", "*.db", ".git", "backups", "test-results"))
    if (TARGET / "node_modules").exists():
        (project / "node_modules").symlink_to((TARGET / "node_modules").resolve(), target_is_directory=True)
    return project


def command(project, *args):
    env = dict(os.environ, CI="1", NO_COLOR="1", FORCE_COLOR="0")
    env.pop("KIRO_LP_TARGET", None)
    try:
        done = subprocess.run(args, cwd=project, capture_output=True, text=True, timeout=TIMEOUT, env=env)
    except subprocess.TimeoutExpired:
        return 1, "timed out"
    return done.returncode, done.stdout + done.stderr


def built():
    """A copy of the project with dist/ built (made once)."""
    if "project" not in _built:
        project = copy_project()
        code, _ = command(project, "npm", "run", "build")
        _built["project"] = project if code == 0 else None
    return _built["project"]


def free_port():
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        return sock.getsockname()[1]


def send(base, method, path, body):
    request = urllib.request.Request(base + path, json.dumps(body).encode(), method=method,
                                     headers={"X-Kiro": "1", "Content-Type": "application/json"})
    urllib.request.urlopen(request, timeout=5).read()


SEED = [
    ("/api/metrics", {"name": "Water", "kind": "count"}),
    ("/api/metrics", {"name": "Sleep", "kind": "number"}),
    ("/api/metrics", {"name": "Stretch", "kind": "boolean"}),
    ("/api/log", {"metric": "Water", "date": "2026-12-07", "mode": "add", "value": 2}),
    ("/api/log", {"metric": "Sleep", "date": "2026-12-06", "mode": "set", "value": 7.5}),
    ("/api/log", {"metric": "Stretch", "date": "2026-12-07", "mode": "set", "value": 1}),
]


def audit(path):
    project = built()
    if project is None:
        return {"error": "npm run build failed"}
    from playwright.sync_api import sync_playwright

    port = free_port()
    database = project.parent / f"audit-{port}.db"
    server = subprocess.Popen([sys.executable, "server.py", "--port", str(port), "--db", str(database)],
                              cwd=project, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    base = f"http://localhost:{port}"
    try:
        for _ in range(50):
            try:
                urllib.request.urlopen(base + "/api/metrics", timeout=1)
                break
            except OSError:
                time.sleep(0.1)
        for address, body in SEED:
            send(base, "POST", address, body)
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch()
            page = browser.new_page(viewport={"width": 1000, "height": 800})
            page.clock.set_fixed_time("2026-12-07T09:00:00")
            page.goto(base + path)
            page.wait_for_load_state("networkidle")
            heading = page.locator("main h2").first
            result = {"heading": heading.inner_text() if heading.count() else None,
                      "issues": page.evaluate(AUDIT)}
            page.set_viewport_size({"width": 360, "height": 800})
            page.wait_for_timeout(100)
            result["fits_a_phone"] = page.evaluate("document.documentElement.scrollWidth <= 360")
            browser.close()
        return result
    finally:
        server.terminate()
        server.wait()


def unittest_folder(project, folder):
    if not (project / folder).is_dir():
        return False
    code, output = command(project, sys.executable, "-m", "unittest", "discover", "-s", folder)
    ran = re.search(r"^Ran (\d+) tests?", output, re.M)
    skipped = re.search(r"skipped=(\d+)", output)
    count = (int(ran.group(1)) if ran else 0) - (int(skipped.group(1)) if skipped else 0)
    return code == 0 and count > 0


def suites():
    """{"python tests", "vitest", "lint", "e2e"}: True where it passes."""
    project = copy_project()
    result = {"python tests": unittest_folder(project, "tests")}
    code, output = command(project, "npm", "run", "test:mine")
    result["vitest"] = code == 0 and "passed" in output
    code, _ = command(project, "npm", "run", "lint")
    result["lint"] = code == 0
    code, _ = command(project, "npm", "run", "build")
    result["e2e"] = code == 0 and unittest_folder(project, "e2e")
    return result
