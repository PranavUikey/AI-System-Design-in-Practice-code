"""Starter for lab09_evaluation. Complete the functions that raise NotImplementedError.
See the book for the task list. The reference solution is in solution.py."""
import numpy as np

def compare(old: dict, new: dict) -> dict:
    raise NotImplementedError('your task')

def interval(old: dict, new: dict, rounds: int=5000, seed: int=7) -> tuple:
    raise NotImplementedError('your task')

def decide(old: dict, new: dict, critical: set) -> str:
    raise NotImplementedError('your task')
if __name__ == '__main__':
    old = {f'c{i}': i % 3 != 0 for i in range(60)}
    new = {f'c{i}': i % 10 != 0 for i in range(60)}
    print(compare(old, new)['broken'], interval(old, new), decide(old, new, {'c1'}))
