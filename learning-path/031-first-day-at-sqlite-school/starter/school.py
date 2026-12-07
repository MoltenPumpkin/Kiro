"""
school.py: a digital register for SQLite School.

Every function takes an open sqlite3 connection, `con`, first.
Run `python3 school.py` for a demo that saves to school.db.
"""

import sqlite3


def create_tables(con):
    """Create the students table if it doesn't exist yet:
    id (integer primary key), name (text, required), grade (integer, required)."""
    # TODO


def enroll(con, name, grade):
    """Add a student and return their new id. The name is stripped; an empty
    name raises ValueError("a student needs a name"). Commits."""
    return None  # TODO


def list_students(con):
    """Return every student as [id, name, grade], in id order."""
    return []  # TODO


def count_students(con):
    """Return how many students are enrolled."""
    return 0  # TODO


def in_grade(con, grade):
    """Return the names of the students in `grade`, in id order."""
    return []  # TODO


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
