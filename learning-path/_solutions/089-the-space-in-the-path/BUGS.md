# Bugs in 089 The Space in the Path

There were **3** bugs.

## Bug 1: the script path isn't quoted

- **Where:** `service.py`, `unit_text()`: `ExecStart={unit_quote(python)} {unit_escape(script)} --port {port}`.
- **What happened:** the Python path was quoted but the script path
  wasn't, so systemd split `/home/sam/kiro + claude/Kiro/server.py` at
  its spaces into three words. Python was asked to run
  `/home/sam/kiro`, and the service never started. (Kiro's real bug.)
- **Fix:** `{unit_quote(script)}`.
- **Cases that show it:** "A folder with spaces", "Kiro's own folder",
  "Quotes in the folder name", "A dollar sign".

## Bug 2: quotes escaped before backslashes

- **Where:** `service.py`, `unit_quote()`: `.replace('"', '\\"').replace("\\", "\\\\")`.
- **What happened:** escaping `"` adds a backslash (`\"`); doubling the
  backslashes afterwards doubled that one too (`\\"`), which systemd
  reads as a backslash followed by the closing quote. Any path with a `"`
  came out broken.
- **Fix:** double the backslashes first, then escape the quotes:
  `.replace("\\", "\\\\").replace('"', '\\"')`.
- **Cases that show it:** "Quoting a quote", "Quotes in the folder name",
  "A backslash".

## Bug 3: `%` isn't doubled in ExecStart

- **Where:** `service.py`, `unit_quote()` never calls `unit_escape()`.
- **What happened:** in `/home/sam/100% done`, systemd reads `% ` as a
  specifier (like `%h` for the home folder) and refuses the line or
  replaces it with something else. `WorkingDirectory=` was fine because
  it does call `unit_escape()`.
- **Fix:** start `unit_quote()` with `unit_escape(text)`.
- **Cases that show it:** "A percent sign", "Quoting a percent".
