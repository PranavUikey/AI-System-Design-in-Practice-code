"""Starter for lab08_memory. Complete the functions that raise NotImplementedError.
See the book for the task list. The reference solution is in solution.py."""
import sqlite3

class Memory:

    def __init__(self, path: str=':memory:'):
        self.db = sqlite3.connect(path)
        self.db.execute('CREATE TABLE IF NOT EXISTS facts (user TEXT, key TEXT, value TEXT, expires REAL, PRIMARY KEY (user, key))')

    def remember(self, user: str, key: str, value: str, now: float, ttl: float):
        raise NotImplementedError('your task')

    def recall(self, user: str, now: float) -> dict:
        raise NotImplementedError('your task')

    def forget(self, user: str, key: str=None) -> int:
        raise NotImplementedError('your task')
if __name__ == '__main__':
    m = Memory()
    m.remember('asha', 'city', 'Pune', now=0, ttl=100)
    print(m.recall('asha', now=50), m.recall('asha', now=200), m.recall('ravi', now=50))
