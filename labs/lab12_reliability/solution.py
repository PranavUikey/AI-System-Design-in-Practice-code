"""Lab 12: a circuit breaker and latency percentiles."""
import numpy as np


class Breaker:
    def __init__(self, limit: int = 3, cooldown: float = 30):
        self.limit, self.cooldown = limit, cooldown
        self.failures, self.opened_at = 0, None

    def call(self, fn, fallback, now: float):
        if self.opened_at is not None and now - self.opened_at < self.cooldown:
            return fallback
        try:
            result = fn()
        except Exception:
            self.failures += 1
            if self.failures >= self.limit:
                self.opened_at = now
            return fallback
        self.failures, self.opened_at = 0, None
        return result


def summary(traces: list) -> dict:
    ms = [t["ms"] for t in traces]
    return {
        "p50": float(np.percentile(ms, 50)),
        "p95": float(np.percentile(ms, 95)),
        "error_rate": sum(not t["ok"] for t in traces) / len(traces),
    }


if __name__ == "__main__":
    def down():
        raise TimeoutError

    b = Breaker(limit=2, cooldown=10)
    for now in (0, 1, 2, 20):
        fn = down if now < 20 else (lambda: "live")
        print(now, b.call(fn, "fallback", now))
