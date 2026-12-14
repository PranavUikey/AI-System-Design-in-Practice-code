import os, importlib.util, pathlib, sys
HERE = pathlib.Path(__file__).parent
_FILE = HERE / ("solution.py" if os.environ.get("BOOK_SOLUTION") else "lab.py")
_NAME = HERE.name + "_target"
_spec = importlib.util.spec_from_file_location(_NAME, _FILE)
target = importlib.util.module_from_spec(_spec)
sys.modules[_NAME] = target
_spec.loader.exec_module(target)



def test_compare_lists_fixed_and_broken():
    old = {"a": True, "b": False, "c": True}
    new = {"a": False, "b": True, "c": True}
    assert target.compare(old, new) == {"fixed": ["b"], "broken": ["a"]}


def test_missing_case_counts_as_failed():
    assert target.compare({"a": True}, {})["broken"] == ["a"]


def test_identical_versions_review():
    same = {f"c{i}": True for i in range(10)}
    assert target.decide(same, same, set()) == "REVIEW"


def test_critical_failure_blocks():
    old = {"c1": True, "c2": False}
    new = {"c1": False, "c2": True}
    assert target.decide(old, new, {"c1"}) == "BLOCK"


def test_clear_improvement_ships():
    old = {f"c{i}": False for i in range(20)}
    new = {f"c{i}": True for i in range(20)}
    assert target.decide(old, new, set()) == "SHIP"
