import os, importlib.util, pathlib, sys
HERE = pathlib.Path(__file__).parent
_FILE = HERE / ("solution.py" if os.environ.get("BOOK_SOLUTION") else "lab.py")
_NAME = HERE.name + "_target"
_spec = importlib.util.spec_from_file_location(_NAME, _FILE)
target = importlib.util.module_from_spec(_spec)
sys.modules[_NAME] = target
_spec.loader.exec_module(target)



def test_facts_expire():
    m = target.Memory()
    m.remember("asha", "city", "Pune", now=0, ttl=100)
    assert m.recall("asha", now=50) == {"city": "Pune"}
    assert m.recall("asha", now=200) == {}


def test_users_are_isolated_and_forget_is_scoped():
    m = target.Memory()
    m.remember("asha", "a", "1", now=0, ttl=100)
    m.remember("ravi", "b", "2", now=0, ttl=100)
    assert m.recall("ravi", now=1) == {"b": "2"}
    assert m.forget("asha") == 1
    assert m.recall("asha", now=1) == {}
    assert m.recall("ravi", now=1) == {"b": "2"}
