"""
bank.py: the Piggy Bank. Coins move between piggy accounts.

Every function takes an open sqlite3 connection, `con`, first.
Run `python3 bank.py` for a short demo.
"""

import sqlite3
from contextlib import contextmanager


def create_tables(con):
    con.execute("CREATE TABLE IF NOT EXISTS accounts (name TEXT PRIMARY KEY, balance INTEGER NOT NULL)")


@contextmanager
def transaction(con):
    """Run the with-block as one transaction: commit if it finishes, roll
    back (undo everything) and re-raise if it raises."""
    try:
        yield con
    except Exception:
        con.rollback()
        raise
    else:
        con.commit()


def open_account(con, name, balance=0):
    """Open an account and return its balance."""
    if balance < 0:
        raise ValueError("can't open an account in debt")
    with transaction(con):
        con.execute("INSERT INTO accounts (name, balance) VALUES (?, ?)", (name, balance))
    return balance


def balance(con, name):
    """One account's balance. LookupError if there's no such account."""
    row = con.execute("SELECT balance FROM accounts WHERE name = ?", (name,)).fetchone()
    if row is None:
        raise LookupError(f"no account called {name!r}")
    return row[0]


def balances(con):
    """Every account as [name, balance], A-Z."""
    return [list(row) for row in con.execute("SELECT name, balance FROM accounts ORDER BY name")]


def transfer(con, source, target, amount):
    """Move `amount` coins from `source` to `target`, all or nothing.
    Returns [source balance, target balance]."""
    if amount <= 0:
        raise ValueError("the amount must be more than 0")
    with transaction(con):
        cur = con.execute(
            "UPDATE accounts SET balance = balance - ? WHERE name = ? AND balance >= ?",
            (amount, source, amount),
        )
        if cur.rowcount != 1:
            raise ValueError(f"{source!r} can't pay {amount}")
        cur = con.execute("UPDATE accounts SET balance = balance + ? WHERE name = ?", (amount, target))
        if cur.rowcount != 1:
            raise LookupError(f"no account called {target!r}")
    return [balance(con, source), balance(con, target)]


def pay_bills(con, name, bills):
    """Pay every bill in the list, all or nothing. Returns the new balance."""
    with transaction(con):
        for amount in bills:
            cur = con.execute(
                "UPDATE accounts SET balance = balance - ? WHERE name = ? AND balance >= ?",
                (amount, name, amount),
            )
            if cur.rowcount != 1:
                raise ValueError(f"{name!r} can't pay {amount}")
    return balance(con, name)


def main():
    con = sqlite3.connect(":memory:")
    create_tables(con)
    open_account(con, "Ada", 50)
    open_account(con, "Bo", 10)
    try:
        transfer(con, "Ada", "Nobody", 30)
    except LookupError as error:
        print("Transfer failed:", error)
    print("Balances:", balances(con))


if __name__ == "__main__":
    main()
