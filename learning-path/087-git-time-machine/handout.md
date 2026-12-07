# 087 · Git Time Machine

**Unit 9: Imports, integrations and running for real** · Assignment 87 of 100 · Type: **Build** · Time: about 60 minutes

## Mission

Every project you've built so far has a history you can't see: what
changed, when, and why. **Git** keeps that history, and lets you travel
through it. Build a little time machine on top of git: list a project's
commits, see what a commit changed, read a file as it was back then, see
the branches, and check which files git ignores. Then write the
`.gitignore` that keeps a mini-Kiro's private data out of git for good.

## What you'll learn

- Git's core ideas: **commits**, the **history**, **branches**, refs like
  `HEAD~2`, and `.gitignore`.
- Running another program from Python with `subprocess.run`, and reading
  its output.
- Asking git for machine-readable output (`--format`, `--name-status`).

## Why it matters

Kiro lives in a git repository, and its history is how you'd find when a
bug crept in. But look at its file list: `my_data.db` is **committed**,
right next to the code. Everything you've ever logged is in the history,
and stays there even if the file is deleted later. Kiro's `.gitignore`
should have listed it before the first commit. Your mini-Kiro will do
better.

## The concept

A **commit** is a snapshot of the project with a message, an author and a
date. Each one points to the one before it, which makes the **history**:

```bash
git log --oneline          # newest first: a1b2c3d Fix the streak count ...
git show HEAD              # the newest commit and what it changed
git show HEAD~2:notes.md   # notes.md as it was two commits ago
git branch                 # the branches; * marks the one you're on
```

`HEAD` is "where you are now", `HEAD~1` the commit before it. A
**branch** is a name for a line of commits, so you can try something
(`dark-mode`) without touching `main`.

**`.gitignore`** lists files git should never pick up: one pattern per
line, `*.db` for every database, `cache/` for a whole folder.
`git check-ignore PATH...` prints those of the paths that are ignored.

**Git from Python.** `subprocess.run` runs a program and hands back what
it printed. Ask git for output that's easy to split:

```python
import subprocess
result = subprocess.run(["git", "-C", "my-project", "log", "--format=%s|%ad", "--date=short"],
                        capture_output=True, text=True)
result.returncode           # 0 if it worked
result.stdout.splitlines()  # ['Fix the streak count|2026-12-04', ...]
```

`-C FOLDER` runs git as if you were in that folder. `%s` is the subject,
`%an` the author, `%ad` the date; `%x1f` is a separator character that
never appears in messages, safer than `|`.

## Your tasks

`starter/timemachine.py` has `git(repo, *args)`, which runs git and raises
`GitError` with git's message if it fails. Write:

1. `commits(repo, limit=None)`: `[{"subject", "author", "date"}]`, newest
   first (`date` as `YYYY-MM-DD`); at most `limit` of them if given.
2. `changed_files(repo, ref="HEAD")`: what that commit changed, as
   `[[status, path]]` sorted by path (`A` added, `M` modified, `D` deleted).
3. `file_at(repo, ref, path)`: the file's text at that commit.
4. `branches(repo)`: `[{"name", "current"}]`, sorted by name.
5. `ignored(repo, paths)`: the paths (from `paths`) that git ignores, in
   the order given. (`git check-ignore` exits with 1 when **none** are
   ignored: that's not an error here.)
6. Write `starter/.gitignore` for a mini-Kiro: ignore every `.db` file,
   `__pycache__/`, `.env`, `node_modules/` and `dist/`.

Try it on any repository: `python3 timemachine.py /path/to/repo`.

## Done when

All 11 cases in `examples/EXAMPLES.md` pass. The checks build a small
repository with four commits and a `dark-mode` branch. Three of them:

| Step | Result |
|------|--------|
| `commits(repo, 2)` | the two newest: `Fix the streak count`, `Add a water metric` |
| `file_at(repo, "HEAD~2", "tracker.py")` | the first version of `tracker.py` |
| `ignored(repo, ["kiro.db", "server.py"])` | `["kiro.db"]` |

```bash
python3 -m unittest discover -s tests -v
```

## Stretch goal

Add `blame_line(repo, path, number)`: who last changed that line, and in
which commit (`git blame -L N,N --porcelain`).

## Reflect

- `my_data.db` was committed to Kiro's repository. Why doesn't adding it
  to `.gitignore` now make it go away? What would?
- When is a branch better than just committing to `main`?

## Hints

<details><summary>Hint 1</summary>

```python
out = git(repo, "log", "--format=%s%x1f%an%x1f%ad", "--date=short")
for line in out.splitlines():
    subject, author, date = line.split("\x1f")
```

</details>

<details><summary>Hint 2</summary>

`git show --name-status --format= REF` prints only lines like
`M\ttracker.py` (a tab between status and path).

`git branch --format="%(HEAD) %(refname:short)"` prints `* main` for the
branch you're on and `  dark-mode` for the others. (`%x1f` doesn't work
in this command's format.)

</details>

<details><summary>Hint 3</summary>

For `ignored`, call `subprocess.run` yourself (not `git()`), and treat a
return code of 0 or 1 as fine.

</details>
