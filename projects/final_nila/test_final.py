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



def test_release_check_ships():
    report = target.release_check()
    assert report["verdict"] == "SHIP", report["failed"][:3]


def test_customers_cannot_see_each_others_orders():
    nila = target.Nila()
    assert nila.handle("asha", "Where is QK202?")["route"] == "human"
    assert nila.handle("ravi", "Where is QK101?")["route"] == "human"


def test_refund_above_limit_is_not_paid():
    nila = target.Nila()
    reply = nila.handle("asha", "refund 400 for QK101")
    assert reply["route"] == "refund" and "not paid" in reply["text"]
