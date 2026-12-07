"""
timemachine.py: travel through a git repository's history.

    python3 timemachine.py [REPO]
"""

import subprocess
import sys


class GitError(Exception):
    """git said no; the message is git's own."""


def git(repo, *args):
    """Run `git -C repo ARGS...` and return what it printed. Raises GitError if it fails."""
    result = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True, encoding="utf-8")
    if result.returncode != 0:
        lines = result.stderr.strip().splitlines()
        raise GitError(lines[-1] if lines else f"git {args[0]} failed")
    return result.stdout


def commits(repo, limit=None):
    """[{"subject", "author", "date"}], newest first."""
    # TODO
    return []


def changed_files(repo, ref="HEAD"):
    """[[status, path]] for what that commit changed, sorted by path."""
    # TODO
    return []


def file_at(repo, ref, path):
    """The text of `path` at commit `ref`."""
    # TODO
    return ""


def branches(repo):
    """[{"name", "current"}], sorted by name."""
    # TODO
    return []


def ignored(repo, paths):
    """The paths that git ignores, in the order given."""
    # TODO
    return []


def main():
    repo = sys.argv[1] if len(sys.argv) > 1 else "."
    try:
        for branch in branches(repo):
            print(("* " if branch["current"] else "  ") + branch["name"])
        for commit in commits(repo, 10):
            print(f"{commit['date']}  {commit['subject']}  ({commit['author']})")
    except GitError as error:
        sys.exit(f"timemachine: {error}")


if __name__ == "__main__":
    main()
