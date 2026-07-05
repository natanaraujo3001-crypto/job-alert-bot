import sqlite3
from contextlib import contextmanager

DB_NAME = "jobs.db"


@contextmanager
def get_connection():
    conn = sqlite3.connect(DB_NAME)
    try:
        yield conn
        conn.commit()
    finally:
        conn.close()


def init_db():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS jobs (
                id TEXT PRIMARY KEY
            )
        """)


def job_exists(job_id):
    with get_connection() as conn:
        cursor = conn.execute("SELECT id FROM jobs WHERE id = ?", (job_id,))
        return cursor.fetchone() is not None


def save_job(job_id):
    with get_connection() as conn:
        conn.execute("INSERT OR IGNORE INTO jobs (id) VALUES (?)", (job_id,))