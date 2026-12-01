
import sqlite3
from datetime import datetime
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "localrag_logs.db"


def initialize_logs():
    """Create the query logs table if it doesn't exist."""

    with sqlite3.connect(DB_PATH) as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS query_logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT,
                question TEXT,
                answer TEXT,
                sources TEXT,
                response_time REAL
            )
        """)


def log_query(question, answer, sources, response_time):
    """Save a question, answer and its metadata."""

    with sqlite3.connect(DB_PATH) as connection:
        connection.execute("""
            INSERT INTO query_logs
            (timestamp, question, answer, sources, response_time)
            VALUES (?, ?, ?, ?, ?)
        """, (
            datetime.now().isoformat(timespec="seconds"),
            question,
            answer,
            str(sources),
            response_time
        ))


def get_logs():
    """Return recent query history."""

    with sqlite3.connect(DB_PATH) as connection:
        cursor = connection.execute("""
            SELECT timestamp, question, answer, sources, response_time
            FROM query_logs
            ORDER BY id DESC
        """)

        return cursor.fetchall()
