"""
settings.py: player settings for Pixel Quest.

Every function takes an open sqlite3 connection, `con`, first.
"""

import sqlite3


def create_tables(con):
    con.execute(
        "CREATE TABLE IF NOT EXISTS players ("
        " name TEXT PRIMARY KEY,"
        " volume INTEGER,"
        " music INTEGER,"
        " theme TEXT,"
        " language TEXT,"
        " difficulty TEXT,"
        " hints INTEGER)"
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


def get_settings(con, name):
    """All six settings for a player, defaults filled in.
    LookupError if there's no such player."""
    row = con.execute(
        "SELECT volume, music, theme, language, difficulty, hints FROM players WHERE name = ?",
        (name,),
    ).fetchone()
    if row is None:
        raise LookupError(f"no player called {name!r}")
    settings = {}
    if row[0] is None:
        settings["volume"] = 7
    else:
        settings["volume"] = row[0]
    if row[1] is None:
        settings["music"] = True
    else:
        settings["music"] = bool(row[1])
    if row[2] is None:
        settings["theme"] = "light"
    else:
        settings["theme"] = row[2]
    if row[3] is None:
        settings["language"] = "en"
    else:
        settings["language"] = row[3]
    if row[4] is None:
        settings["difficulty"] = "normal"
    else:
        settings["difficulty"] = row[4]
    if row[5] is None:
        settings["hints"] = True
    else:
        settings["hints"] = bool(row[5])
    return settings


def change_settings(con, name, changes):
    """Change some settings, e.g. {"volume": 3}. Every change is checked
    first: an unknown key raises KeyError, a bad value ValueError, and then
    nothing is changed. Returns the player's full settings."""
    get_settings(con, name)
    for key, value in changes.items():
        if key == "volume":
            if not isinstance(value, int) or value < 0 or value > 10:
                raise ValueError("volume goes from 0 to 10")
        elif key == "music":
            pass
        elif key == "theme":
            if value not in ("light", "dark"):
                raise ValueError(f"no theme called {value!r}")
        elif key == "language":
            if not isinstance(value, str) or not value:
                raise ValueError("a language is a code like 'en'")
        elif key == "difficulty":
            if value not in ("easy", "normal", "hard"):
                raise ValueError(f"no difficulty called {value!r}")
        elif key == "hints":
            pass
        else:
            raise KeyError(key)
    for key, value in changes.items():
        if key == "volume":
            con.execute("UPDATE players SET volume = ? WHERE name = ?", (value, name))
        elif key == "music":
            con.execute("UPDATE players SET music = ? WHERE name = ?", (int(bool(value)), name))
        elif key == "theme":
            con.execute("UPDATE players SET theme = ? WHERE name = ?", (value, name))
        elif key == "language":
            con.execute("UPDATE players SET language = ? WHERE name = ?", (value, name))
        elif key == "difficulty":
            con.execute("UPDATE players SET difficulty = ? WHERE name = ?", (value, name))
        elif key == "hints":
            con.execute("UPDATE players SET hints = ? WHERE name = ?", (int(bool(value)), name))
    con.commit()
    return get_settings(con, name)


def reset(con, name):
    """Put every setting back to its default. Returns the settings."""
    get_settings(con, name)
    con.execute(
        "UPDATE players SET volume = NULL, music = NULL, theme = NULL,"
        " language = NULL, difficulty = NULL, hints = NULL WHERE name = ?",
        (name,),
    )
    con.commit()
    return get_settings(con, name)
