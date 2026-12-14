import os, importlib.util, pathlib
HERE = pathlib.Path(__file__).parent
_FILE = HERE / ("solution.py" if os.environ.get("BOOK_SOLUTION") else "lab.py")
_NAME = HERE.name + "_target"
_spec = importlib.util.spec_from_file_location(_NAME, _FILE)
target = importlib.util.module_from_spec(_spec)
import sys
sys.modules[_NAME] = target
_spec.loader.exec_module(target)



def test_rrf_single_list_keeps_order():
    assert target.rrf([["p", "q", "r"]]) == ["p", "q", "r"]


def test_rrf_ties_break_by_id():
    assert target.rrf([["x", "y"], ["y", "x"]]) == ["x", "y"]


def test_exact_code_is_found():
    assert "pay" in target.search("PAY-4012")


def test_staff_documents_hidden_from_public():
    assert "fraud" not in target.search("payment fraud", role="public")
    assert "fraud" in target.search("payment fraud", role="staff")


def test_recall_at_k():
    assert target.recall_at_k(["a", "b", "c"], {"a", "c"}, 2) == 0.5
