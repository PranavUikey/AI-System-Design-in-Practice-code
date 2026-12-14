import os, importlib.util, pathlib
HERE = pathlib.Path(__file__).parent
_FILE = HERE / ("solution.py" if os.environ.get("BOOK_SOLUTION") else "lab.py")
_NAME = HERE.name + "_target"
_spec = importlib.util.spec_from_file_location(_NAME, _FILE)
target = importlib.util.module_from_spec(_spec)
import sys
sys.modules[_NAME] = target
_spec.loader.exec_module(target)

from langgraph.types import Command


def test_policy_rules():
    assert target.policy("asha", "QK101", 100) == "approve"
    assert target.policy("asha", "QK101", 400) == "review"
    assert target.policy("asha", "QK101", 600) == "reject"
    assert target.policy("ravi", "QK101", 100) == "reject"


def test_small_refund_is_paid_without_review():
    ledger = []
    app = target.build(ledger)
    app.invoke({"user": "asha", "order": "QK101", "amount": 100}, {"configurable": {"thread_id": "a"}})
    assert ledger == [("QK101", 100)]


def test_large_refund_waits_for_yes():
    ledger = []
    app = target.build(ledger)
    cfg = {"configurable": {"thread_id": "b"}}
    app.invoke({"user": "asha", "order": "QK101", "amount": 400}, cfg)
    assert ledger == []
    app.invoke(Command(resume="yes"), cfg)
    assert ledger == [("QK101", 400)]


def test_refusal_pays_nothing():
    ledger = []
    app = target.build(ledger)
    cfg = {"configurable": {"thread_id": "c"}}
    app.invoke({"user": "asha", "order": "QK101", "amount": 400}, cfg)
    app.invoke(Command(resume="no"), cfg)
    assert ledger == []
