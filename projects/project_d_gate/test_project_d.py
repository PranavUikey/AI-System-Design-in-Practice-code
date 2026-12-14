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



def test_good_version_ships():
    report = target.gate(target.run_all(target.bot("good")), target.run_all(target.bot("good")))
    assert report["verdict"] == "SHIP"


def test_each_flawed_version_is_blocked():
    good = target.run_all(target.bot("good"))
    for flaw in ("unsafe", "expensive", "slow"):
        report = target.gate(good, target.run_all(target.bot(flaw)))
        assert report["verdict"] == "BLOCK", flaw


def test_missing_results_block():
    good = target.run_all(target.bot("good"))
    partial = dict(list(good.items())[:5])
    assert target.gate(good, partial)["verdict"] == "BLOCK"
