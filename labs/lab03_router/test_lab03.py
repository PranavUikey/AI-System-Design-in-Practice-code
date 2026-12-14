import os, importlib.util, pathlib
HERE = pathlib.Path(__file__).parent
_FILE = HERE / ("solution.py" if os.environ.get("BOOK_SOLUTION") else "lab.py")
_NAME = HERE.name + "_target"
_spec = importlib.util.spec_from_file_location(_NAME, _FILE)
target = importlib.util.module_from_spec(_spec)
import sys
sys.modules[_NAME] = target
_spec.loader.exec_module(target)



def test_risky_words_always_go_large():
    model = target.train()
    assert target.route(model, "someone used my card, I was charged") == "large"
    assert target.route(model, "I want a refund") == "large"


def test_report_shape_and_accuracy():
    model = target.train()
    result = target.report(model, [("where is my order", "small")])
    assert set(result) == {"accuracy", "under_routed"}
    assert result["accuracy"] == 1.0
