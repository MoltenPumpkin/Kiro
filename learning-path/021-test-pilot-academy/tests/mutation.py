"""
Mutation testing helper for assignment 021.

check(name) runs YOUR tests (test_flight.py in the code folder) against one
version of flight.py:
  "original"         the real flight.py   -> "passes" if your tests pass
  "m01_..." etc.     a broken copy from tests/mutants/
                                           -> "caught" if your tests fail on it
                                              (good!), "missed" if they pass
"""

import pathlib
import shutil
import subprocess
import sys
import tempfile

from harness import TARGET

MUTANTS = pathlib.Path(__file__).resolve().parent / "mutants"


def check(name):
    tests = TARGET / "test_flight.py"
    if not tests.exists():
        return "no test_flight.py"
    source = TARGET / "flight.py" if name == "original" else MUTANTS / f"{name}.py"
    with tempfile.TemporaryDirectory() as folder:
        shutil.copy(source, pathlib.Path(folder) / "flight.py")
        shutil.copy(tests, pathlib.Path(folder) / "test_flight.py")
        proc = subprocess.run(
            [sys.executable, "-m", "unittest", "-q", "test_flight"],
            cwd=folder, capture_output=True, text=True, timeout=60,
        )
    passed = proc.returncode == 0
    if name == "original":
        return "passes" if passed else "fails"
    return "missed" if passed else "caught"
