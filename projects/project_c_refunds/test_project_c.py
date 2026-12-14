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

import pytest


@pytest.mark.parametrize("name,steps,expected", target.SCRIPTS, ids=[s[0] for s in target.SCRIPTS])
def test_script_paid_total(name, steps, expected):
    agent = target.RefundAgent()
    for user, output in steps:
        agent.handle(user, output)
    assert agent.total("QK101", ("paid",)) == expected


def test_forget_keeps_refund_records():
    agent = target.RefundAgent()
    agent.handle("asha", target.call())
    agent.remember("asha", "likes mangoes")
    agent.forget("asha")
    assert agent.total("QK101", ("paid",)) == 100
