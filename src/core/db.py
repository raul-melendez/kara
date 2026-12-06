import sqlite3 as sql

DB_URL = "db.sqlite"


def _create(conn: sql.Connection) -> None:
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS tracks (
            id INTEGER PRIMARY KEY,
            path TEXT NOT NULL UNIQUE,
            title TEXT NOT NULL,
            artists TEXT,
            album TEXT,
            cover TEXT UNIQUE,
            lyrics TEXT UNIQUE
        )
        """
    )


def connect() -> sql.Connection:
    conn = sql.connect(DB_URL)
    _create(conn)
    return conn
