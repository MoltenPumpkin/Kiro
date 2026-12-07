"""
school.py: a digital register for SQLite School.

Every function takes an open sqlite3 connection, `con`, first.
Run `python3 school.py` for a demo that saves to school.db.
"""

import sqlite3


def create_tables(con):
    """Create the students table if it doesn't exist yet."""
    con.execute(
        "CREATE TABLE IF NOT EXISTS students ("
        " id INTEGER PRIMARY KEY,"
        " name TEXT NOT NULL,"
        " grade INTEGER NOT NULL)"
    )


def enroll(con, name, grade):
    """Add a student and return their new id."""
    name = name.strip()
    if not name:
        raise ValueError("a student needs a name")
    cur = con.execute("INSERT INTO students (name, grade) VALUES (?, ?)", (name, grade))
    con.commit()
    return cur.lastrowid


def list_students(con):
    """Return every student as [id, name, grade], in id order."""
    rows = con.execute("SELECT id, name, grade FROM students ORDER BY id").fetchall()
    return [list(row) for row in rows]


def count_students(con):
    """Return how many students are enrolled."""
    return con.execute("SELECT COUNT(*) FROM students").fetchone()[0]


def in_grade(con, grade):
    """Return the names of the students in `grade`, in id order."""
    rows = con.execute("SELECT name FROM students WHERE grade = ? ORDER BY id", (grade,)).fetchall()
    return [row[0] for row in rows]


def main():
    con = sqlite3.connect("school.db")
    create_tables(con)
    enroll(con, "Ada", 7)
    enroll(con, "Grace", 8)
    print(f"{count_students(con)} students enrolled:")
    for student_id, name, grade in list_students(con):
        print(f"  #{student_id} {name} (grade {grade})")
    con.close()


if __name__ == "__main__":
    main()
