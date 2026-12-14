import os, importlib.util, pathlib, sys
HERE = pathlib.Path(__file__).parent
_FILE = HERE / ("solution.py" if os.environ.get("BOOK_SOLUTION") else "lab.py")
_NAME = HERE.name + "_target"
_spec = importlib.util.spec_from_file_location(_NAME, _FILE)
target = importlib.util.module_from_spec(_spec)
sys.modules[_NAME] = target
_spec.loader.exec_module(target)



def test_breaker_opens_and_stops_calling():
    calls = []

    def down():
        calls.append(1)
        raise TimeoutError

    b = target.Breaker(limit=2, cooldown=10)
    b.call(down, "fb", 0)
    b.call(down, "fb", 1)
    assert b.call(down, "fb", 2) == "fb"
    assert len(calls) == 2  # open: the dependency is not called


def test_breaker_recovers_after_cooldown():
    b = target.Breaker(limit=1, cooldown=10)
    b.call(lambda: 1 / 0, "fb", 0)
    assert b.call(lambda: "live", "fb", 20) == "live"


def test_summary_percentiles_and_errors():
    traces = [{"ms": m, "ok": m < 500} for m in range(100, 1100, 100)]
    s = target.summary(traces)
    assert s["p50"] == 550
    assert s["error_rate"] == 0.6
