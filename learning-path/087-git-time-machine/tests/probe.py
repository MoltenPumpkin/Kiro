"""
probe.py: builds a small git repository and runs the time machine on it.

play(steps) makes a fresh repository in a temporary folder, with your
.gitignore and this history (oldest first):

  2026-12-01  Start the tracker      adds tracker.py and README.md
  2026-12-02  Add a water metric     changes tracker.py, adds metrics.json
  2026-12-03  Try a dark theme       adds style.css        (on branch dark-mode)
  2026-12-04  Fix the streak count   changes tracker.py, deletes README.md   (on main)

and ends on main. Each step is [function name, arg, ...] and calls
timemachine.<function>(repo, arg, ...). A step that raises gives
{"error": "ErrorName"}.
"""

import os
import pathlib
import shutil
import subprocess
import tempfile

import harness
import timemachine

HISTORY = [
    ("2026-12-01", "Start the tracker", {"tracker.py": "def streak(days):\n    return 0\n",
                                         "README.md": "# Tracker\n"}),
    ("2026-12-02", "Add a water metric", {"tracker.py": "def streak(days):\n    return len(days)\n",
                                          "metrics.json": '["water"]\n'}),
    ("2026-12-03", "Try a dark theme", {"style.css": "body { background: black; }\n"}),
    ("2026-12-04", "Fix the streak count", {"tracker.py": "def streak(days):\n    return longest_run(days)\n",
                                            "README.md": None}),
]


def run(repo, *args, date=None):
    env = dict(os.environ, GIT_AUTHOR_NAME="Sam", GIT_AUTHOR_EMAIL="sam@example.com",
               GIT_COMMITTER_NAME="Sam", GIT_COMMITTER_EMAIL="sam@example.com")
    if date:
        env["GIT_AUTHOR_DATE"] = env["GIT_COMMITTER_DATE"] = f"{date}T12:00:00+00:00"
    subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True, env=env)


def build(repo):
    run(repo, "init", "-q", "-b", "main")
    gitignore = harness.TARGET / ".gitignore"
    if gitignore.exists():
        shutil.copy(gitignore, repo / ".gitignore")
    for date, message, files in HISTORY:
        if message == "Try a dark theme":
            run(repo, "checkout", "-q", "-b", "dark-mode")
        if message == "Fix the streak count":
            run(repo, "checkout", "-q", "main")
        for name, text in files.items():
            if text is None:
                (repo / name).unlink()
            else:
                (repo / name).write_text(text, encoding="utf-8")
        run(repo, "add", "-A", ".")
        run(repo, "commit", "-q", "-m", message, date=date)


def play(steps):
    results = []
    with tempfile.TemporaryDirectory() as folder:
        home = pathlib.Path(folder) / "home"
        home.mkdir()
        # Your own git settings (like a global ignore file) mustn't change the results.
        saved = {name: os.environ.get(name) for name in ("HOME", "XDG_CONFIG_HOME", "GIT_CONFIG_GLOBAL", "GIT_CONFIG_NOSYSTEM")}
        os.environ.update(HOME=str(home), XDG_CONFIG_HOME=str(home), GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1")
        try:
            repo = pathlib.Path(folder) / "project"
            repo.mkdir()
            build(repo)
            for name, *args in steps:
                try:
                    results.append(getattr(timemachine, name)(repo, *args))
                except Exception as error:
                    results.append({"error": type(error).__name__})
        finally:
            for name, value in saved.items():
                if value is None:
                    os.environ.pop(name, None)
                else:
                    os.environ[name] = value
    return results
