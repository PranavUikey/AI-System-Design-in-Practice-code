"""Starter for lab12_reliability. Complete the functions that raise NotImplementedError.
See the book for the task list. The reference solution is in solution.py."""
import numpy as np

class Breaker:

    def __init__(self, limit: int=3, cooldown: float=30):
        self.limit, self.cooldown = (limit, cooldown)
        self.failures, self.opened_at = (0, None)

    def call(self, fn, fallback, now: float):
        raise NotImplementedError('your task')

def summary(traces: list) -> dict:
    raise NotImplementedError('your task')
if __name__ == '__main__':

    def down():
        raise TimeoutError
    b = Breaker(limit=2, cooldown=10)
    for now in (0, 1, 2, 20):
        fn = down if now < 20 else lambda: 'live'
        print(now, b.call(fn, 'fallback', now))
