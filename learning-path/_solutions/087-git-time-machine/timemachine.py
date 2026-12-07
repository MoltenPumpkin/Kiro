"""
timemachine.py: travel through a git repository's history.

    python3 timemachine.py [REPO]
"""

import subprocess
import sys

SEP = "\x1f"                          # a separator that never appears in messages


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
    args = ["log", "--format=%s%x1f%an%x1f%ad", "--date=short"]
    if limit is not None:
        args.append(f"--max-count={limit}")
    found = []
    for line in git(repo, *args).splitlines():
        subject, author, date = line.split(SEP)
        found.append({"subject": subject, "author": author, "date": date})
    return found


def changed_files(repo, ref="HEAD"):
    """[[status, path]] for what that commit changed, sorted by path."""
    out = git(repo, "show", "--name-status", "--format=", ref)
    rows = [line.split("\t", 1) for line in out.splitlines() if line.strip()]
    return sorted(rows, key=lambda row: row[1])


def file_at(repo, ref, path):
    """The text of `path` at commit `ref`."""
    return git(repo, "show", f"{ref}:{path}")


def branches(repo):
    """[{"name", "current"}], sorted by name."""
    # %(HEAD) is "*" for the branch you're on, " " for the others.
    out = git(repo, "branch", "--format=%(HEAD) %(refname:short)")
    found = []
    for line in out.splitlines():
        found.append({"name": line[2:], "current": line[0] == "*"})
    return sorted(found, key=lambda branch: branch["name"])


def ignored(repo, paths):
    """The paths that git ignores, in the order given."""
    result = subprocess.run(["git", "-C", str(repo), "check-ignore", *paths],
                            capture_output=True, text=True, encoding="utf-8")
    if result.returncode not in (0, 1):
        raise GitError(result.stderr.strip().splitlines()[-1])
    printed = set(result.stdout.splitlines())
    return [path for path in paths if path in printed]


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
