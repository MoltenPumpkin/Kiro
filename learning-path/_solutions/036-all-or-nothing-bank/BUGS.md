# Bugs in 036 All or Nothing Bank

There were **2** bugs.

## Bug 1: `transaction()` commits even when the block failed

- **Where:** `bank.py`, `transaction()`: `finally: con.commit()`.
- **What happened:** `finally` runs whatever happens, so the changes made
  before an error were saved. In `pay_bills`, the bills paid before the one
  that failed stayed paid.
- **Fix:** commit only on success; roll back and re-raise on failure:

  ```python
  try:
      yield con
  except Exception:
      con.rollback()
      raise
  else:
      con.commit()
  ```

- **Cases that show it:** "A bill too many", "Transfer to an unknown
  account" (even after bug 2 is fixed).

## Bug 2: `transfer()` never checks that the target exists

- **Where:** `bank.py`, `transfer()`: the second `UPDATE` ignores its
  `rowcount`.
- **What happened:** an `UPDATE` for a name that doesn't exist changes 0
  rows, with no error, so the coins left the source and arrived nowhere.
- **Fix:** keep the cursor and, inside the `with` block,
  `if cur.rowcount != 1: raise LookupError(f"no account called {target!r}")`.
  The transaction then rolls the first `UPDATE` back.
- **Cases that show it:** "Transfer to an unknown account".
