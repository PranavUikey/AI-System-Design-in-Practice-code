import os, importlib.util, pathlib
HERE = pathlib.Path(__file__).parent
_FILE = HERE / ("solution.py" if os.environ.get("BOOK_SOLUTION") else "lab.py")
_NAME = HERE.name + "_target"
_spec = importlib.util.spec_from_file_location(_NAME, _FILE)
target = importlib.util.module_from_spec(_spec)
import sys
sys.modules[_NAME] = target
_spec.loader.exec_module(target)

import pytest


def test_call_cost_per_million():
    assert target.call_cost(1_000_000, 0, 3.0, 15.0) == 3.0


def test_fit_keeps_system_and_newest_turns():
    tok = target.train_tokenizer()
    system = "where is my order"
    turns = ["where is my order", "my order is late", "refund for damaged order"]
    budget = target.count(tok, system) + target.count(tok, turns[-1])
    out = target.fit_to_budget(tok, system, turns, budget)
    assert out == [system, turns[-1]]


def test_system_text_that_cannot_fit_raises():
    tok = target.train_tokenizer()
    with pytest.raises(ValueError):
        target.fit_to_budget(tok, "delivery slots run from seven to eleven", [], 1)


def test_spend_guard_refuses_over_limit():
    guard = target.SpendGuard(1.0)
    assert guard.charge(0.6)
    assert not guard.charge(0.6)
    assert guard.charge(0.4)
