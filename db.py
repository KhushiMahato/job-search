import sqlite3

def get_conn():
    return sqlite3.connect("jobs.db")

def init_db():
    conn = get_conn()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS jobs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            company TEXT NOT NULL,
            description TEXT NOT NULL,
            location TEXT,
            embedding BLOB
        )
    """)
    conn.commit()
    conn.close()
