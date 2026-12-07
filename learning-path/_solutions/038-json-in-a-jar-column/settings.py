"""
settings.py: player settings for Pixel Quest.

Every function takes an open sqlite3 connection, `con`, first.
"""

import json
import sqlite3

DEFAULTS = {
    "volume": 7,
    "music": True,
    "theme": "light",
    "language": "en",
    "difficulty": "normal",
    "hints": True,
}

CHOICES = {
    "theme": ("light", "dark"),
    "difficulty": ("easy", "normal", "hard"),
}


def create_tables(con):
    con.execute(
        "CREATE TABLE IF NOT EXISTS players ("
        " name TEXT PRIMARY KEY,"
        " settings TEXT NOT NULL DEFAULT '{}')"
    )


def add_player(con, name):
    """Add a player with default settings and return their settings."""
    name = name.strip()
    if not name:
        raise ValueError("a player needs a name")
    try:
        con.execute("INSERT INTO players (name) VALUES (?)", (name,))
    except sqlite3.IntegrityError:
        raise ValueError(f"{name!r} already exists") from None
    con.commit()
    return get_settings(con, name)


def stored(con, name):
    """Only the settings this player changed."""
    row = con.execute("SELECT settings FROM players WHERE name = ?", (name,)).fetchone()
    if row is None:
        raise LookupError(f"no player called {name!r}")
    return json.loads(row[0])


def get_settings(con, name):
    """All six settings for a player, defaults filled in.
    LookupError if there's no such player."""
    return {**DEFAULTS, **stored(con, name)}


def checked(key, value):
    """The value to store for one change, or KeyError / ValueError."""
    if key not in DEFAULTS:
        raise KeyError(key)
    if key == "volume" and (not isinstance(value, int) or not 0 <= value <= 10):
        raise ValueError("volume goes from 0 to 10")
    if key in CHOICES and value not in CHOICES[key]:
        raise ValueError(f"no {key} called {value!r}")
    if key == "language" and (not isinstance(value, str) or not value):
        raise ValueError("a language is a code like 'en'")
    if isinstance(DEFAULTS[key], bool):
        return bool(value)
    return value


def change_settings(con, name, changes):
    """Change some settings, e.g. {"volume": 3}. Every change is checked
    first: an unknown key raises KeyError, a bad value ValueError, and then
    nothing is changed. Returns the player's full settings."""
    saved = stored(con, name)
    for key, value in changes.items():
        saved[key] = checked(key, value)
    con.execute("UPDATE players SET settings = ? WHERE name = ?", (json.dumps(saved), name))
    con.commit()
    return get_settings(con, name)


def reset(con, name):
    """Put every setting back to its default. Returns the settings."""
    stored(con, name)
    con.execute("UPDATE players SET settings = '{}' WHERE name = ?", (name,))
    con.commit()
    return get_settings(con, name)
