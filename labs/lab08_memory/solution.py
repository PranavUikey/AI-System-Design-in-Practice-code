"""Lab 8: memory with ownership, expiry and deletion, in SQLite."""
import sqlite3


class Memory:
    def __init__(self, path: str = ":memory:"):
        self.db = sqlite3.connect(path)
        self.db.execute(
            "CREATE TABLE IF NOT EXISTS facts (user TEXT, key TEXT, "
            "value TEXT, expires REAL, PRIMARY KEY (user, key))"
        )

    def remember(self, user: str, key: str, value: str, now: float, ttl: float):
        with self.db:
            self.db.execute(
                "INSERT OR REPLACE INTO facts VALUES (?, ?, ?, ?)",
                (user, key, value, now + ttl),
            )

    def recall(self, user: str, now: float) -> dict:
        rows = self.db.execute(
            "SELECT key, value FROM facts WHERE user = ? AND expires > ?",
            (user, now),
        )
        return dict(rows.fetchall())

    def forget(self, user: str, key: str = None) -> int:
        with self.db:
            if key is None:
                cur = self.db.execute("DELETE FROM facts WHERE user = ?", (user,))
            else:
                cur = self.db.execute(
                    "DELETE FROM facts WHERE user = ? AND key = ?", (user, key)
                )
        return cur.rowcount


if __name__ == "__main__":
    m = Memory()
    m.remember("asha", "city", "Pune", now=0, ttl=100)
    print(m.recall("asha", now=50), m.recall("asha", now=200), m.recall("ravi", now=50))
