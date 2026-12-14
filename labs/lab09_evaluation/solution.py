"""Lab 9: compare two versions case by case, with a bootstrap interval."""
import numpy as np


def compare(old: dict, new: dict) -> dict:
    fixed = sorted(c for c in old if not old[c] and new.get(c, False))
    broken = sorted(c for c in old if old[c] and not new.get(c, False))
    return {"fixed": fixed, "broken": broken}


def interval(old: dict, new: dict, rounds: int = 5000, seed: int = 7) -> tuple:
    diff = np.array(
        [int(new.get(c, False)) - int(old[c]) for c in sorted(old)]
    )
    rng = np.random.default_rng(seed)
    samples = rng.choice(diff, size=(rounds, len(diff))).mean(axis=1)
    low, high = np.percentile(samples, [2.5, 97.5])
    return float(low), float(high)


def decide(old: dict, new: dict, critical: set) -> str:
    if any(not new.get(c, False) for c in critical):
        return "BLOCK"
    low, high = interval(old, new)
    if high < 0:
        return "BLOCK"
    return "SHIP" if low > 0 else "REVIEW"


if __name__ == "__main__":
    old = {f"c{i}": i % 3 != 0 for i in range(60)}
    new = {f"c{i}": i % 10 != 0 for i in range(60)}
    print(compare(old, new)["broken"], interval(old, new), decide(old, new, {"c1"}))
