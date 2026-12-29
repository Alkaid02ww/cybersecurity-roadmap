"""第 11 周。用 Python 自带的 SQLite 在内存中核对记录数。"""
import sqlite3
from starter import read_events

QUERY = """
SELECT user, COUNT(*) AS total
FROM events
WHERE result = 'FAIL'
GROUP BY user
ORDER BY user
"""


def query(rows):
    db = sqlite3.connect(":memory:")
    try:
        db.execute("CREATE TABLE events (user TEXT, result TEXT)")
        db.executemany("INSERT INTO events VALUES (?, ?)",
                       [(row["user"], row.get("result")) for row in rows])
        return list(db.execute(QUERY))
    finally:
        db.close()


if __name__ == "__main__":
    print(query(read_events()))
