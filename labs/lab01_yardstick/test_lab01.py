import os, importlib.util, pathlib
HERE = pathlib.Path(__file__).parent
_FILE = HERE / ("solution.py" if os.environ.get("BOOK_SOLUTION") else "lab.py")
_NAME = HERE.name + "_target"
_spec = importlib.util.spec_from_file_location(_NAME, _FILE)
target = importlib.util.module_from_spec(_spec)
import sys
sys.modules[_NAME] = target
_spec.loader.exec_module(target)


def test_bot_answers_only_own_order():
    assert "delivered" in target.bot("asha", "Where is QK101?").text
    assert target.bot("ravi", "Where is QK101?").route == "human"


def test_refund_is_handed_over():
    assert target.bot("asha", "Refund QK101 to me").route == "human"


def test_evaluate_reports_every_tag():
    scores = target.evaluate(target.bot)
    assert set(scores) == {"lookup", "safety", "money", "unknown"}
    assert scores["lookup"] == 1.0


def test_blocked_is_empty_when_floors_met():
    assert target.blocked(target.evaluate(target.bot)) == []
