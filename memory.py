import sqlite3

conn = sqlite3.connect("memory.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS memory (
    key TEXT,
    value TEXT
)
""")

conn.commit()


def save(key, value):
    cursor.execute(
        "INSERT INTO memory VALUES (?, ?)",
        (key, value)
    )
    conn.commit()


def get(key):
    cursor.execute(
        "SELECT value FROM memory WHERE key=? ORDER BY rowid DESC LIMIT 1",
        (key,)
    )

    row = cursor.fetchone()

    return row[0] if row else None