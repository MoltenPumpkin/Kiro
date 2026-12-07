#!/usr/bin/env python3
"""
Generate an assignment's examples by running its solution.

    python3 scripts/make_examples.py 007            # one assignment
    python3 scripts/make_examples.py 001 010        # a range
    python3 scripts/make_examples.py all

Reads   _solutions/NNN-name/cases_spec.json   (the inputs, written by hand)
Runs    each input against the solution, using the assignment's own test
        helpers (tests/harness.py, tests/harness.mjs, or for Vue
        projects tests/vue-harness.mjs inside Vitest)
Writes  NNN-name/examples/cases.json          (inputs + expected outputs)
        NNN-name/examples/EXAMPLES.md         (the same cases, for reading)

Expected outputs are never typed by hand, so the two files can't disagree.
"""

import json
import os
import pathlib
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
GROUPS = [("normal", "Normal cases"), ("edge", "Edge cases"), ("invalid", "Invalid input")]


def folders(selection):
    """Assignment folders matching the command-line selection."""
    found = sorted(p for p in ROOT.iterdir() if p.is_dir() and p.name[:3].isdigit())
    if not selection or selection == ["all"]:
        return found
    numbers = [int(s) for s in selection]
    low, high = (numbers[0], numbers[-1]) if len(numbers) == 2 else (numbers[0], numbers[0])
    if len(numbers) > 2:
        return [p for p in found if int(p.name[:3]) in numbers]
    return [p for p in found if low <= int(p.name[:3]) <= high]


def expected_outputs(folder, solution, spec):
    """Run every case against the solution; returns a list of results."""
    env = dict(os.environ, KIRO_LP_TARGET=str(solution))
    if spec.get("lang") == "vue":
        return vue_outputs(folder, solution, spec, env)
    if spec.get("lang") == "fullstack":
        # Python cases through the Python harness, Vue cases through Vitest.
        vue = [c for c in spec["cases"] if is_vue_case(c["input"])]
        python = [c for c in spec["cases"] if not is_vue_case(c["input"])]
        found = {}
        if vue:
            found.update(zip((c["name"] for c in vue), vue_outputs(folder, solution, dict(spec, cases=vue), env)))
        if python:
            found.update(zip((c["name"] for c in python),
                             expected_outputs(folder, solution, dict(spec, lang="python", cases=python))))
        return [found[c["name"]] for c in spec["cases"]]
    inputs = json.dumps([case["input"] for case in spec["cases"]])
    if spec.get("lang", "python") == "python":
        code = (
            "import json, sys\n"
            f"sys.path.insert(0, {str(folder / 'tests')!r})\n"
            "import harness\n"
            "print(json.dumps([harness.run_case(c) for c in json.loads(sys.stdin.read())]))\n"
        )
        cmd = [sys.executable, "-c", code]
    else:
        code = (
            f"import {{ runCase }} from {json.dumps((folder / 'tests' / 'harness.mjs').as_uri())};\n"
            "let text = ''; for await (const chunk of process.stdin) text += chunk;\n"
            "const out = []; for (const c of JSON.parse(text)) out.push(await runCase(c));\n"
            "process.stdout.write(JSON.stringify(out));\n"
        )
        cmd = ["node", "--input-type=module", "-e", code]
    proc = subprocess.run(cmd, input=inputs, capture_output=True, text=True, env=env, cwd=folder)
    if proc.returncode != 0:
        raise SystemExit(f"{folder.name}: running the solution failed:\n{proc.stderr}")
    return json.loads(proc.stdout.strip().splitlines()[-1])


def is_vue_case(spec):
    return "mount" in spec or ":" in spec.get("call", "")


def case_lang(case, lang):
    """A full-stack assignment's cases are Python or Vue, one by one."""
    if lang != "fullstack":
        return lang
    return "vue" if is_vue_case(case["input"]) else "python"


def vue_outputs(folder, solution, spec, env):
    """Vue cases run inside Vitest, in the solution's project folder."""
    with tempfile.TemporaryDirectory() as tmp:
        cases = pathlib.Path(tmp) / "cases.json"
        record = pathlib.Path(tmp) / "record.jsonl"
        cases.write_text(json.dumps({"cases": [{"name": c["name"], "input": c["input"]} for c in spec["cases"]]}))
        env = dict(env, KIRO_LP_CASES=str(cases), KIRO_LP_RECORD=str(record))
        cmd = ["npx", "vitest", "run", "--config", str(folder / "tests" / "vitest.config.mjs")]
        proc = subprocess.run(cmd, cwd=solution, env=env, capture_output=True, text=True)
        if proc.returncode != 0 or not record.exists():
            raise SystemExit(f"{folder.name}: running the solution failed:\n{proc.stdout}\n{proc.stderr}")
        found = {}
        for line in record.read_text().splitlines():
            entry = json.loads(line)
            found[entry["name"]] = entry["result"]
    return [found[c["name"]] for c in spec["cases"]]


def literal(value, lang):
    """A value written the way the assignment's language writes it."""
    if lang == "python":
        return repr(value)
    return json.dumps(value, ensure_ascii=False)


def call_text(spec, lang):
    args = [literal(a, lang) for a in spec.get("args", [])]
    args += [f"{k}={literal(v, lang)}" for k, v in spec.get("kwargs", {}).items()]
    name = spec["call"].split(":")[-1] if ":" in spec["call"] else spec["call"].rsplit(".", 1)[-1]
    return f"{name}({', '.join(args)})"


def result_text(result, lang):
    if "raises" in result:
        return f"raises `{result['raises']}`"
    return f"`{literal(result['returns'], lang)}`"


def block(text, info=""):
    """A fenced code block that survives text containing backticks."""
    fence = "````" if "```" in text else "```"
    return f"{fence}{info}\n{text.rstrip(chr(10))}\n{fence}\n"


def describe_run(case, lang):
    spec, result = case["input"], case["expected"]
    parts = [f"### {case['name']}\n"]
    if case.get("note"):
        parts.append(f"{case['note']}\n")
    runner = "python3" if lang == "python" else "node"
    command = " ".join([runner, spec["run"], *[quote(a) for a in spec.get("args", [])]])
    if spec.get("set"):
        values = "\n".join(f"{k} = {v!r}" for k, v in spec["set"].items())
        parts.append(f"With these lines at the top of `{spec['run']}`:\n\n{block(values, 'python')}")
    for name, text in spec.get("files", {}).items():
        parts.append(f"File `{name}` before running:\n\n{block(text)}")
    parts.append(f"Command:\n\n{block(command, 'bash')}")
    if spec.get("stdin"):
        parts.append(f"You type (each line ends with Enter):\n\n{block(spec['stdin'])}")
    shown = result["stdout"] if result["stdout"] else "(nothing)"
    parts.append(f"Output:\n\n{block(shown, 'text')}")
    if result["exit"] != 0:
        parts.append(f"Exit code `{result['exit']}`. Last error line: `{result.get('error', '')}`\n")
    for name, text in (result.get("files") or {}).items():
        shown = "(the file does not exist)" if text is None else text
        parts.append(f"File `{name}` afterwards:\n\n{block(shown)}")
    return "\n".join(parts)


def describe_http(case):
    spec, result = case["input"], case["expected"]
    parts = [f"### {case['name']}\n"]
    if case.get("note"):
        parts.append(f"{case['note']}\n")
    for name, text in spec.get("files", {}).items():
        parts.append(f"File `{name}` in the folder first:\n\n{block(text)}")
    if "error" in result:
        parts.append(f"The server didn't start. Last error line: `{result['error']}`\n")
        return "\n".join(parts)
    for number, (request, answer) in enumerate(zip(spec["requests"], result["answers"]), 1):
        lines = [f"{request.get('method', 'GET')} {request['path']}"]
        lines += [f"{k}: {v}" for k, v in request.get("headers", {}).items()]
        if "json" in request:
            lines += ["", json.dumps(request["json"], ensure_ascii=False)]
        elif "body" in request:
            lines += ["", request["body"]]
        elif "zip" in request:
            lines += ["", "(a ZIP file holding: " + ", ".join(request["zip"]) + ")"]
        parts.append(f"Request {number}:\n\n{block(chr(10).join(lines), 'http')}")
        if "error" in answer:
            parts.append(f"Answer {number}: {answer['error']}\n")
            continue
        head = " ".join(str(answer[k]) for k in ("status", "type") if k in answer and answer[k] != "")
        lines = [head] if head else []
        lines += [f"{k}: {v}" for k, v in answer.items() if k not in ("status", "type", "body")]
        if "body" in answer:
            body = answer["body"]
            lines += ["", body if isinstance(body, str) else json.dumps(body, ensure_ascii=False)]
        parts.append(f"Answer {number}:\n\n{block(chr(10).join(lines), 'text')}")
    return "\n".join(parts)


def describe_browser(case):
    spec, result = case["input"], case["expected"]
    parts = [f"### {case['name']}\n"]
    if case.get("note"):
        parts.append(f"{case['note']}\n")
    if spec.get("tz"):
        parts.append(f"The browser's time zone is `{spec['tz']}`.\n")
    for request in spec.get("before", []):
        line = f"{request.get('method', 'GET')} {request['path']}"
        if "json" in request:
            line += " " + json.dumps(request["json"], ensure_ascii=False)
        parts.append(f"Sent to the server first: `{line}`\n")
    if spec.get("api"):
        parts.append(describe_api(spec["api"]))
    if "error" in result:
        parts.append(f"The page couldn't be tested. Last error line: `{result['error']}`\n")
        return "\n".join(parts)
    lines = [f"open {spec['browser']}"]
    found = iter(result["found"])
    recording = {"text", "texts", "count", "attr", "value", "style", "eval", "requests", "errors"}
    for step in spec.get("steps", []):
        text = " ".join(str(part) for part in step)
        if step[0] in recording:
            text += "   ->   " + json.dumps(next(found, None), ensure_ascii=False)
        lines.append(text)
    parts.append("Steps, and what each check found:\n\n" + block("\n".join(lines), "text"))
    return "\n".join(parts)


def describe_answer(value):
    text = f"{value.get('status', 200)} "
    text += json.dumps(value["json"], ensure_ascii=False) if "json" in value else value.get("body", "")
    return text + ("   (held until `release`)" if value.get("hold") else "")


def describe_api(api):
    lines = []
    for key, value in api.items():
        if isinstance(value, list):
            lines.append(f"{key} -> in turn:")
            lines += [f"    {n}. {describe_answer(answer)}" for n, answer in enumerate(value, 1)]
            lines.append("    (the last answer repeats)")
        else:
            lines.append(f"{key} -> {describe_answer(value)}")
    return "The fake server answers (anything else gets a 404):\n\n" + block("\n".join(lines), "text")


def describe_mount(case):
    spec, result = case["input"], case["expected"]
    parts = [f"### {case['name']}\n"]
    if case.get("note"):
        parts.append(f"{case['note']}\n")
    setup = []
    if spec.get("router"):
        setup.append(f"with the router from `{spec['router']}`, starting at `{spec.get('at', '/')}`")
    if spec.get("pinia"):
        setup.append("with a fresh Pinia")
    if spec.get("tz"):
        setup.append(f"in the time zone `{spec['tz']}`")
    if spec.get("now"):
        setup.append(f"with the clock at {spec['now']}")
    if spec.get("timers"):
        setup.append("with a fake clock (`tick` moves it on, in milliseconds)")
    for key, value in spec.get("storage", {}).items():
        setup.append(f"with localStorage `{key}` = `{value}`")
    if setup:
        parts.append("Mounted " + "; ".join(setup) + ".\n")
    if spec.get("api"):
        parts.append(describe_api(spec["api"]))
    lines = [f"mount {spec['mount']}"]
    if spec.get("props"):
        lines[0] += " with props " + json.dumps(spec["props"], ensure_ascii=False)
    for name, html in spec.get("slots", {}).items():
        lines.append(f"  slot {name}: {html}")
    if "error" in result:
        parts.append("Steps:\n\n" + block("\n".join(lines), "text"))
        parts.append(f"It couldn't be tested: `{result['error']}`\n")
        return "\n".join(parts)
    found = iter(result["found"])
    recording = {"text", "texts", "count", "exists", "attr", "value", "classes", "style", "emitted",
                 "store", "route", "requests", "warnings", "errors", "storage", "focused", "css"}
    for step in spec.get("steps", []):
        text = " ".join(part if isinstance(part, str) else json.dumps(part, ensure_ascii=False) for part in step)
        if step[0] in recording:
            text += "   ->   " + json.dumps(next(found, None), ensure_ascii=False)
        lines.append(text)
    parts.append("Steps, and what each check found:\n\n" + block("\n".join(lines), "text"))
    return "\n".join(parts)


def quote(arg):
    safe = all(c.isalnum() or c in "-_./=:,+@%" for c in arg) and arg
    return arg if safe else "'" + arg.replace("'", "'\\''") + "'"


def markdown(folder, spec, cases):
    lang = spec.get("lang", "python")
    title = spec.get("title", folder.name)
    lines = [
        f"# Examples: {title}\n",
        spec.get("intro", ""),
        "\nThese are the exact cases the checks in `tests/` use (they live in "
        "`cases.json` next to this file). Every expected output was produced by "
        "running the solution.\n",
    ]
    for group, heading in GROUPS:
        chosen = [c for c in cases if c.get("group", "normal") == group]
        if not chosen:
            continue
        lines.append(f"\n## {heading}\n")
        calls = [c for c in chosen if "call" in c["input"]]
        if calls:
            lines.append("| Case | Call | Result |\n|------|------|--------|")
            for c in calls:
                call = call_text(c["input"], case_lang(c, lang)).replace("|", "\\|")
                result = result_text(c["expected"], case_lang(c, lang)).replace("|", "\\|")
                note = f" ({c['note']})" if c.get("note") else ""
                lines.append(f"| {c['name']}{note} | `{call}` | {result} |")
            lines.append("")
        for c in chosen:
            if "http" in c["input"]:
                lines.append(describe_http(c))
            elif "browser" in c["input"]:
                lines.append(describe_browser(c))
            elif "mount" in c["input"]:
                lines.append(describe_mount(c))
            elif "call" not in c["input"]:
                lines.append(describe_run(c, case_lang(c, lang)))
    return "\n".join(lines).replace("\n\n\n", "\n\n").strip() + "\n"


def make(folder):
    solution = ROOT / "_solutions" / folder.name
    spec_path = solution / "cases_spec.json"
    if not spec_path.exists():
        print(f"{folder.name}: no cases_spec.json (setup-only assignment), skipped")
        return
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    results = expected_outputs(folder, solution, spec)
    cases = [dict(case, expected=result) for case, result in zip(spec["cases"], results)]
    out = folder / "examples"
    out.mkdir(exist_ok=True)
    (out / "cases.json").write_text(
        json.dumps({"lang": spec.get("lang", "python"), "cases": cases}, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    (out / "EXAMPLES.md").write_text(markdown(folder, spec, cases), encoding="utf-8")
    print(f"{folder.name}: {len(cases)} cases")


if __name__ == "__main__":
    for folder in folders(sys.argv[1:]):
        make(folder)
