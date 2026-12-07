# 036 · All or Nothing Bank

**Unit 4: Storing data with SQLite** · Assignment 36 of 100 · Type: **Debug** (2 bugs) · Time: about 50 minutes

## Mission

The Piggy Bank moves coins between piggy accounts. Customers are furious:
a transfer to a piggy that doesn't exist made 30 coins vanish, and paying
three bills when you could only afford two paid two of them anyway. Money
must move **all or nothing**. Find the **2** bugs.

## What you'll learn

- **Transactions**: a group of changes that succeed or fail together.
- `commit()` and `rollback()`.
- Writing a context manager with `@contextmanager`, `try`, `except` and
  `else`.
- `cur.rowcount`: how many rows a statement changed.

## Why it matters

Kiro opens every database connection through `open_db()` in
`backend/db.py`, inside `with con:`. That's sqlite3's own "commit on
success, roll back on error" context manager. When an import fails halfway
through a file, none of its rows are kept, so you never end up with half an
import.

## The concept

A **transaction** groups changes. Until you `commit()`, they're only
*pending*; `rollback()` throws all pending changes away:

```python
con.execute("UPDATE jars SET sweets = sweets - 5 WHERE name = 'red'")
con.execute("UPDATE jars SET sweets = sweets + 5 WHERE name = 'blue'")
con.commit()       # both changes saved together
# or
con.rollback()     # both changes undone together
```

The rule: **commit only if every step worked; otherwise roll back.** A
**context manager** (the thing after `with`) can do that for you. Python's
`@contextmanager` turns a generator function into one: the code before
`yield` runs when the `with` block starts, the block runs at the `yield`,
and you can catch what the block raised:

```python
from contextlib import contextmanager

@contextmanager
def shouting():
    print("START")
    try:
        yield                    # the with-block runs here
    except Exception:
        print("FAILED")          # the block raised an exception
        raise                    # ...pass it on to the caller
    else:
        print("WORKED")          # the block finished normally

with shouting():
    print("inside")              # START, inside, WORKED
```

`finally:` runs **whatever happened**, success or failure. That makes it the
right place for cleanup like closing a file, and the wrong place for
"save my work".

`cur.rowcount` says how many rows an `UPDATE` or `DELETE` changed. An
`UPDATE ... WHERE name = ?` for a name that doesn't exist changes **0
rows**, without any error.

## Your tasks

1. Run the checks. Read the failing cases, especially the balances
   *after* an error.
2. Find the bug in `transaction()` in `starter/bank.py`. It should commit
   when the block works, and roll back and re-raise when it doesn't.
3. Find the bug in `transfer()`: what happens when the target account
   doesn't exist? It should raise `LookupError` and move nothing.

## Done when

All 11 cases in `examples/EXAMPLES.md` pass. Three of them:

| Steps | Results |
|-------|---------|
| Ada 50, Bo 10; transfer 30 Ada to Bo | `[20, 40]` |
| transfer 30 from Ada to "Nobody", then balances | `LookupError`, Ada still has 50 |
| Ada 50 pays bills 20, 20, 20, then balances | `ValueError`, Ada still has 50 |

```bash
python3 -m unittest discover -s tests -v
```

## Stretch goal

Add `close_account(con, name, to)`: move the whole balance to `to`, then
delete the account, all in one transaction.

## Reflect

- Why did fixing only the `transfer` bug still lose money?
- Which other programs you use need "all or nothing"?

## Hints

<details><summary>Hint 1</summary>

Look at `finally:` in `transaction()`. When does it run?

</details>

<details><summary>Hint 2</summary>

`transaction()` should be `try: yield con`, then `except Exception:
con.rollback(); raise`, then `else: con.commit()`.

</details>

<details><summary>Hint 3</summary>

In `transfer()`, keep the cursor from the second `UPDATE` and raise
`LookupError` inside the `with` block if its `rowcount` isn't 1.

</details>
