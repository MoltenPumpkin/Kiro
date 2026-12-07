"""
probe.py: runs YOUR tests and linter on a copy of your project.

Every function copies the project (without node_modules, dist and
databases) into a temporary folder, links your node_modules in, and runs
commands there, so nothing in your own folder changes.

  suite(name)          runs one of your test suites: "python", "vitest" or "e2e"
  lint()               runs npm run lint
  lint_catches(kind)   adds a file with one planted mistake and lints it
  workflow()           reads .github/workflows/ci.yml
  mutant(name)         plants one bug in a copy and runs your suites:
                       a good test suite fails ("catches" it)
"""

import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

import harness

TARGET = harness.TARGET

# How many tests each suite needs, at least.
ENOUGH = {"python": 10, "vitest": 12, "e2e": 2}

# The planted bugs: (file, text in your project, what it becomes).
MUTANTS = {
    "count sums become maximums": (
        "store.py", "SELECT SUM(value) FROM entries WHERE metric = ? AND date = ?",
        "SELECT MAX(value) FROM entries WHERE metric = ? AND date = ?"),
    "the X-Kiro check is gone": (
        "server.py", 'if method != "GET" and self.headers.get("X-Kiro") != "1":', "if False:"),
    "unknown metrics answer 400": (
        "server.py", "(LookupError, 404)", "(LookupError, 400)"),
    "an empty count shows a dash": (
        "src/format.js", 'return kind === "count" ? "0" : "–";', 'return "–";'),
    "streaks need every other day": (
        "src/stats.js", "addDays(previous, 1) === date", "addDays(previous, 2) === date"),
    "no rollback": (
        "src/stores/day.js", "metric.value = old;", "void old;"),
    "+1 adds 2": (
        "src/components/MetricCard.vue", "emit('log', 'add', 1)", "emit('log', 'add', 2)"),
    "the page never loads": (
        "server.py", 'target = DIST / "index.html"', 'target = DIST / "index.htm"'),
}

# Planted lint mistakes: a file name and its text.
LINT_BAIT = {
    "an unused variable": ("src/lintbait.js", "const leftover = 1;\nexport const kept = 2;\n"),
    "a typo in a name": ("src/lintbait.js", "export function total(value) {\n    return valeu + value;\n}\n"),
    "a v-for without a key": ("src/components/LintBait.vue",
                              '<script setup>\nconst names = ["Water", "Sleep"];\n</script>\n\n'
                              '<template>\n  <ul>\n    <li v-for="name in names">{{ name }}</li>\n  </ul>\n'
                              '</template>\n'),
}

# What ci.yml must run: a label and a piece of text to find in a `run:`.
CI_STEPS = {
    "python tests": "unittest discover -s tests",
    "install": "npm ci",
    "lint": "npm run lint",
    "vitest": "npm run test:mine",
    "build": "npm run build",
    "e2e": "npm run e2e",
}

TIMEOUT = 180


def copy_project():
    """A temporary copy of the project, with node_modules linked in."""
    folder = pathlib.Path(tempfile.mkdtemp(prefix="fortress-"))
    project = folder / "project"
    shutil.copytree(TARGET, project, ignore=shutil.ignore_patterns(
        "node_modules", "dist", "__pycache__", "*.db", ".git", "test-results"))
    modules = TARGET / "node_modules"
    if modules.exists():
        (project / "node_modules").symlink_to(modules.resolve(), target_is_directory=True)
    return project


def command(project, *args):
    """Run a command in the copy: (exit code, everything it printed)."""
    env = dict(os.environ, CI="1", FORCE_COLOR="0", NO_COLOR="1")
    env.pop("KIRO_LP_TARGET", None)
    try:
        done = subprocess.run(args, cwd=project, capture_output=True, text=True, timeout=TIMEOUT, env=env)
    except subprocess.TimeoutExpired:
        return 1, "timed out"
    return done.returncode, done.stdout + done.stderr


def unittest_folder(project, folder):
    """(passed, number of tests that really ran) for python3 -m unittest discover -s folder."""
    if not (project / folder).is_dir():
        return False, 0
    code, output = command(project, sys.executable, "-m", "unittest", "discover", "-s", folder)
    ran = re.search(r"^Ran (\d+) tests?", output, re.M)
    skipped = re.search(r"skipped=(\d+)", output)
    count = (int(ran.group(1)) if ran else 0) - (int(skipped.group(1)) if skipped else 0)
    return code == 0 and count > 0, count


def vitest(project):
    """(passed, number of tests) for your Vitest tests in src/."""
    report = project.parent / "vitest.json"
    code, _ = command(project, "npx", "vitest", "run", "src", "--reporter=json", f"--outputFile={report}")
    try:
        data = json.loads(report.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return False, 0
    return code == 0 and data.get("success", False), data.get("numTotalTests", 0)


def e2e(project):
    """(passed, number of tests) for the end-to-end tests in e2e/, after a build."""
    if not (project / "e2e").is_dir():
        return False, 0
    code, _ = command(project, "npm", "run", "build")
    if code != 0:
        return False, 0
    return unittest_folder(project, "e2e")


def run_suite(project, name):
    if name == "python":
        return unittest_folder(project, "tests")
    if name == "vitest":
        return vitest(project)
    return e2e(project)


def suite(name):
    """{"passes": ..., "enough_tests": ...} for one of your suites."""
    project = copy_project()
    try:
        passed, count = run_suite(project, name)
        return {"passes": passed, "enough_tests": count >= ENOUGH[name]}
    finally:
        shutil.rmtree(project.parent, ignore_errors=True)


def lint():
    """{"script": is there an npm run lint?, "clean": does it pass?}"""
    project = copy_project()
    try:
        scripts = json.loads((project / "package.json").read_text(encoding="utf-8")).get("scripts", {})
        if "lint" not in scripts:
            return {"script": False, "clean": False}
        code, _ = command(project, "npm", "run", "lint")
        return {"script": True, "clean": code == 0}
    finally:
        shutil.rmtree(project.parent, ignore_errors=True)


def lint_catches(kind):
    """Plant one mistake and lint just that file: {"fails": ..., "rules": [...]}."""
    name, text = LINT_BAIT[kind]
    project = copy_project()
    try:
        (project / name).write_text(text, encoding="utf-8")
        code, output = command(project, "npx", "eslint", "--format", "json", name)
        try:
            messages = json.loads(output[output.index("["):])[0]["messages"]
        except (ValueError, IndexError, KeyError):
            messages = []
        rules = sorted({message["ruleId"] for message in messages if message.get("ruleId")})
        return {"fails": code != 0, "rules": rules}
    finally:
        shutil.rmtree(project.parent, ignore_errors=True)


def workflow():
    """What .github/workflows/ci.yml runs, and when."""
    import yaml        # PyYAML: pip install pyyaml

    path = TARGET / ".github" / "workflows" / "ci.yml"
    if not path.is_file():
        return {"error": "no .github/workflows/ci.yml"}
    try:
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
    except yaml.YAMLError as error:
        return {"error": f"not valid YAML: {str(error).splitlines()[0]}"}
    # YAML 1.1 reads the key `on` as true: look for both.
    triggers = data.get("on", data.get(True, {})) or {}
    triggers = [triggers] if isinstance(triggers, str) else list(triggers)
    runs = "\n".join(str(step.get("run", ""))
                     for job in (data.get("jobs") or {}).values()
                     for step in job.get("steps", []))
    return {"on": sorted(triggers), "runs": {label: text in runs for label, text in CI_STEPS.items()}}


def mutant(name):
    """{"caught": True} if one of your suites fails once the bug is planted."""
    file, old, new = MUTANTS[name]
    project = copy_project()
    try:
        path = project / file
        text = path.read_text(encoding="utf-8") if path.is_file() else ""
        if text.count(old) != 1:
            return {"caught": f"can't plant it: {file} should hold `{old}` once"}
        path.write_text(text.replace(old, new), encoding="utf-8")
        for suite_name in ("python", "vitest", "e2e"):       # the quick ones first
            passed, count = run_suite(project, suite_name)
            if count > 0 and not passed:
                return {"caught": True}
        return {"caught": False}
    finally:
        shutil.rmtree(project.parent, ignore_errors=True)
