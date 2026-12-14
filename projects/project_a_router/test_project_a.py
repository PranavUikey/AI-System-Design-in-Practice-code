import os, importlib.util, pathlib, sys
import pytest
HERE = pathlib.Path(__file__).parent
_FILE = HERE / ("solution.py" if os.environ.get("BOOK_SOLUTION") else "project.py")
if not _FILE.exists():
    pytest.skip("build your own project.py first, or run with --solution", allow_module_level=True)
_NAME = HERE.name + "_target"
_spec = importlib.util.spec_from_file_location(_NAME, _FILE)
target = importlib.util.module_from_spec(_spec)
sys.modules[_NAME] = target
_spec.loader.exec_module(target)



def test_no_held_out_risky_case_reaches_small():
    m = target.train()
    assert target.report(m, target.HELD)["risky_to_small"] == []


def test_router_costs_less_than_always_large():
    m = target.train()
    routed = target.report(m, target.HELD)["cost"]
    baseline = target.report(m, target.HELD, baseline=True)["cost"]
    assert routed < baseline


def test_escalation_when_small_tier_is_down():
    m = target.train()
    result = target.answer(m, "where is my order", "small", fail=frozenset({"small"}))
    assert result["ok"] is True
