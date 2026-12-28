import os
import sqlite3
from contextlib import contextmanager

SCHEMA = """
CREATE TABLE IF NOT EXISTS members(
id      INT     PRIMARY KEY,
username    TEXT    NOT NULL,
pin     TEXT    NOT NULL
);
CREATE TABLE IF NOT EXISTS books(
id      INT     PRIMARY KEY,
title   TEXT    NOT NULL,
copies  INTEGER     NOT NULL CHECK (copies >= 0)
);
CREATE TABLE IF NOT EXISTS loans(
id      INTEGER     PRIMARY KEY,
member_id   INTEFER     NOT NULL REFERENCES members(id),
book_id     INTEGER     NOT NULL REFERENCES books(id),
days    INTEGER     NOT NULL
);
"""

MEMBERS = [(1, "meera", "1111"), (2, "john", "2222")]
BOOKS = [(10, "Python Basics", "2"), (11, "Sql im Practice", "1"), (12, "Testing Web Apps", "0")]


@contextmanager
def connect():
    con = sqlite3.connect(os.environ.get("LIBRARY_DB", "Library.db"))
    con.row_factory = sqlite3.Row
    try:
        with con:
            yield con
    finally:
        con.close()


def seed():
    with connect() as con:
        con.executescript(SCHEMA)
        con.executemany("INSERT OR IGNORE INTO members VALUES (?, ?, ?)", MEMBERS)
        con.executemany("INSERT OR IGNORE INTO books VALUES (?, ?, ?)", BOOKS)
