# 089 · The Space in the Path

**Unit 9: Imports, integrations and running for real** · Assignment 89 of 100 · Type: **Debug** (3 bugs) · Time: about 75 minutes

## Mission

mini-Kiro should start by itself when you log in, and come back if it
crashes. On Linux that's a job for **systemd**: you give it a small "unit
file" saying how to start your program. The service generator writes that
file. It works perfectly on the developer's computer... and fails for
anyone whose folder is called `kiro + claude`, `Sam's "best" projects` or
`100% done`. This exact bug happened to the real Kiro. Find the **3**
bugs.

## What you'll learn

- **systemd user services**: unit files, `ExecStart=`, `WorkingDirectory=`,
  `Restart=on-failure`.
- How systemd splits a command line into words, and **quoting** paths with
  spaces, quotes and backslashes.
- Specifiers (`%h`) and variables (`$HOME`): characters that mean
  something, and how to escape them.

## Why it matters

Kiro installs itself as a systemd user service with `kiro install`. Its
`unit_text()` in `kiro.py` writes the unit, and `unit_quote()` and
`unit_escape()` exist because of a real bug: Kiro lived in a folder called
`kiro + claude`, and the first version of the unit split that path at the
spaces, so the service couldn't start. Read their docstrings: they say
exactly what has to be escaped.

## The concept

A **unit file** is a small text file in `~/.config/systemd/user/`:

```ini
[Unit]
Description=Sleep tracker

[Service]
WorkingDirectory=/home/sam/sleep tracker
ExecStart="/usr/bin/python3" "/home/sam/sleep tracker/app.py" --quiet
Restart=on-failure

[Install]
WantedBy=default.target
```

Then `systemctl --user daemon-reload`, `systemctl --user enable --now
sleep.service`, and `journalctl --user -u sleep` for its logs.

**How `ExecStart=` is split.** systemd cuts the line into words at spaces,
like a shell (but it's *not* a shell). To keep a path with spaces in one
word, put it in double quotes. Inside the quotes, a `"` is written `\"`
and a backslash `\\`. Two more characters are special everywhere:

| Write | systemd reads | because |
|-------|---------------|---------|
| `%%` | `%` | `%h`, `%u`... are specifiers (home folder, user...) |
| `$$` | `$` | `$NAME` is replaced by a variable |

So the order matters when you escape: **first** double the backslashes,
**then** escape the quotes. The other way round, you'd double the
backslashes you just added.

`WorkingDirectory=` is not split into words, so it needs no quotes, but
`%` still has to be `%%`.

`service.py` includes `split_exec()`, which splits an `ExecStart=` value
the way systemd does (simplified), so the checks can show you exactly what
systemd would run. `exec_words()` does that for the generated unit.

## Your tasks

1. Run the checks and read the failing cases.
2. Find and fix the 3 bugs in `starter/service.py`. `split_exec()` is
   correct: don't change it.
3. Write each bug down: where it was, what it did, and how you fixed it.
4. Optional, on Linux: `python3 service.py "$PWD" 8089 > ~/.config/systemd/user/minikiro.service`,
   then `systemctl --user daemon-reload` and `systemctl --user cat minikiro`.

## Done when

All 12 cases in `examples/EXAMPLES.md` pass. Three of them:

| Folder | `exec_words` gives |
|--------|--------------------|
| `/home/sam/kiro + claude/Kiro` | `[python, "/home/sam/kiro + claude/Kiro/server.py", "--port", "8089"]` |
| `/home/sam/100% done` | the path with `100% done` in it, not a specifier error |
| `/home/sam/Sam's "best"` | the path with its quotes intact |

```bash
python3 -m unittest discover -s tests -v
```

## Stretch goal

Add an `Environment=` line for `KIRO_DB=<folder>/kiro.db`, quoted the same
way, and a case for it.

## Reflect

- Why do the checks *split* the generated line instead of comparing it
  with a fixed string?
- Why is building command lines by gluing strings together so often a
  source of bugs (and of security holes, in shells)?

## Hints

<details><summary>Hint 1</summary>

Compare how `unit_text()` writes the Python path and the script path on
the `ExecStart=` line.

</details>

<details><summary>Hint 2</summary>

`unit_quote('a"b')` should give `"a\"b"`. Print what it gives.

</details>

<details><summary>Hint 3</summary>

`unit_escape()` doubles `%`. Which of the functions forgets to call it?

</details>
