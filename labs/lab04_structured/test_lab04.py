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
from pydantic import ValidationError


def scripted(*replies):
    queue = iter(replies)
    return lambda prompt: next(queue)


def test_valid_refund_is_accepted():
    a = target.Action.model_validate_json(
        '{"intent": "refund", "amount": 90, "reply": "ok"}'
    )
    assert a.amount == 90


def test_refund_without_amount_is_rejected():
    with pytest.raises(ValidationError):
        target.Action.model_validate_json(
            '{"intent": "refund", "amount": 0, "reply": "ok"}'
        )


def test_retry_recovers_after_bad_reply():
    action, attempts = target.ask(scripted("Sure! refund", '{"intent": "other", "reply": "Hi"}'), "x")
    assert action.intent == "other"
    assert attempts == 2


def test_gives_up_with_fallback():
    action, attempts = target.ask(scripted("a", "b", "c"), "x")
    assert action == target.FALLBACK
    assert attempts == 3
