#!/usr/bin/env python3
"""
Check that assignments are built correctly. For course authors; learners
don't need it.

    python3 scripts/verify.py 7          # one assignment
    python3 scripts/verify.py 1 10       # a range
    python3 scripts/verify.py all

For each assignment it checks that:
  - the handout has every required section, and its PDF is up to date;
  - there are at least 10 example cases (or a CHECKLIST.md for setup-only);
  - the checks FAIL on the starter (Refactor: they PASS, since the starter
    already works);
  - the checks PASS on the solution in _solutions/.
"""

import json
import os
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SECTIONS = [
    "## Mission", "## What you'll learn", "## Why it matters", "## The concept",
    "## Your tasks", "## Done when", "## Stretch goal", "## Reflect", "## Hints",
]


def curriculum():
    """{number: (folder, type)} from the table rows in CURRICULUM.md."""
    rows = {}
    for line in (ROOT / "CURRICULUM.md").read_text(encoding="utf-8").splitlines():
        m = re.match(r"\| (\d+) \| `([^`]+)` \|.*\| (Build|Extend|Debug|Refactor)\b", line)
        if m:
            rows[int(m.group(1))] = (m.group(2), m.group(3))
    return rows


def run_checks(folder, target):
    """Run the assignment's checks; returns (passed, output)."""
    env = dict(os.environ)
    if target is not None:
        env["KIRO_LP_TARGET"] = str(target)
    else:
        env.pop("KIRO_LP_TARGET", None)
    tests = folder / "tests"
    if (tests / "vitest.config.mjs").exists() and list(tests.glob("test_*.py")):
        # Full-stack assignments (unit 10): both the Python and the Vue checks.
        outputs, passed = [], True
        for cmd, cwd in (([sys.executable, "-m", "unittest", "discover", "-s", "tests"], folder),
                         (["npx", "vitest", "run", "--config", str(tests / "vitest.config.mjs")],
                          target or folder / "starter")):
            proc = subprocess.run(cmd, cwd=cwd, env=env, capture_output=True, text=True, timeout=900)
            passed = passed and proc.returncode == 0
            outputs.append(proc.stdout + proc.stderr)
        return passed, "\n".join(outputs)
    if (tests / "vitest.config.mjs").exists():
        # Vue assignments: tests run with Vitest from the code folder.
        code = target or folder / "starter"
        cmd = ["npx", "vitest", "run", "--config", str(tests / "vitest.config.mjs")]
        proc = subprocess.run(cmd, cwd=code, env=env, capture_output=True, text=True, timeout=600)
    elif list(tests.glob("*.test.mjs")):
        cmd = ["node", "--test", *sorted(str(p) for p in tests.glob("*.test.mjs"))]
        proc = subprocess.run(cmd, cwd=folder, env=env, capture_output=True, text=True, timeout=600)
    else:
        cmd = [sys.executable, "-m", "unittest", "discover", "-s", "tests"]
        proc = subprocess.run(cmd, cwd=folder, env=env, capture_output=True, text=True, timeout=600)
    return proc.returncode == 0, proc.stdout + proc.stderr


def verify(number, name, kind):
    folder = ROOT / name
    solution = ROOT / "_solutions" / name
    problems = []
    if not folder.is_dir():
        return [f"folder {name} is missing"]
    handout = folder / "handout.md"
    if not handout.exists():
        problems.append("no handout.md")
    else:
        text = handout.read_text(encoding="utf-8")
        problems += [f"handout lacks '{s}'" for s in SECTIONS if s not in text]
        pdf = folder / f"{name}.pdf"
        if not pdf.exists() or pdf.stat().st_mtime < handout.stat().st_mtime:
            problems.append("PDF missing or older than handout.md")
    if not (folder / "starter").is_dir():
        problems.append("no starter/")
    else:
        # The starter must at least be valid Python, so it runs as-is.
        for source in (folder / "starter").rglob("*.py"):
            proc = subprocess.run([sys.executable, "-m", "py_compile", str(source)],
                                  capture_output=True, text=True)
            if proc.returncode != 0:
                problems.append(f"starter file {source.name} doesn't compile:\n{tail(proc.stderr)}")
    if not solution.is_dir():
        problems.append("no solution folder")
    # npm projects (unit 7 on) must also build for production as they are.
    for code in (folder / "starter", solution):
        package = code / "package.json"
        if package.exists() and "build" in json.loads(package.read_text()).get("scripts", {}):
            problems += build(code)
    cases = folder / "examples" / "cases.json"
    if cases.exists():
        n = len(json.loads(cases.read_text(encoding="utf-8"))["cases"])
        if n < 10:
            problems.append(f"only {n} example cases")
        if not (folder / "examples" / "EXAMPLES.md").exists():
            problems.append("no examples/EXAMPLES.md")
    elif not (folder / "tests" / "CHECKLIST.md").exists():
        problems.append("no examples/cases.json and no tests/CHECKLIST.md")
    if kind == "Debug" and solution.is_dir() and not (solution / "BUGS.md").exists():
        problems.append("Debug solution lacks BUGS.md")
    if (folder / "tests").is_dir() and any((folder / "tests").iterdir()):
        ok, out = run_checks(folder, None)
        if kind == "Refactor" and not ok:
            problems.append("checks should PASS on the Refactor starter:\n" + tail(out))
        if kind != "Refactor" and ok:
            problems.append("checks should FAIL on the starter but pass")
        if solution.is_dir():
            ok, out = run_checks(folder, solution)
            if not ok:
                problems.append("checks FAIL on the solution:\n" + tail(out))
    return problems


def build(code):
    """Run `vite build` into a temporary folder; returns problems."""
    import tempfile
    with tempfile.TemporaryDirectory() as out:
        proc = subprocess.run(["npx", "vite", "build", "--outDir", out, "--emptyOutDir", "--logLevel", "error"],
                              cwd=code, capture_output=True, text=True, timeout=600)
    if proc.returncode != 0:
        return [f"{code.parent.name}/{code.name} doesn't build:\n" + tail(proc.stdout + proc.stderr)]
    return []


def tail(text, lines=25):
    return "\n".join(text.strip().splitlines()[-lines:])


def main(args):
    rows = curriculum()
    if not args or args == ["all"]:
        numbers = sorted(rows)
    elif len(args) == 2:
        numbers = list(range(int(args[0]), int(args[1]) + 1))
    else:
        numbers = [int(a) for a in args]
    failed = 0
    for number in numbers:
        name, kind = rows[number]
        problems = verify(number, name, kind)
        status = "ok" if not problems else "PROBLEMS"
        print(f"{number:3} {kind:8} {name}: {status}")
        for p in problems:
            print("      - " + p.replace("\n", "\n        "))
        failed += bool(problems)
    print(f"\n{len(numbers) - failed}/{len(numbers)} assignments verified")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
