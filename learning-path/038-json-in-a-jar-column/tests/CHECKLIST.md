# Checklist: 038 JSON in a Jar Column

- [ ] The `players` table has exactly two columns: `name` and `settings`.
- [ ] A `DEFAULTS` dictionary holds the six default values, and nothing else
      repeats them.
- [ ] Only changed settings are stored: a new player's `settings` is `{}`
      (check with `SELECT settings FROM players`).
- [ ] `get_settings` is a merge, with no `if` per setting.
- [ ] `change_settings` writes the JSON once, after checking every change.
- [ ] Allowed choices live in a dictionary, not in an `if`/`elif` chain.
- [ ] Function names, parameters and docstrings are unchanged.
- [ ] The checks passed after each step.
