import os, importlib.util, pathlib, sys
HERE = pathlib.Path(__file__).parent
_FILE = HERE / ("solution.py" if os.environ.get("BOOK_SOLUTION") else "lab.py")
_NAME = HERE.name + "_target"
_spec = importlib.util.spec_from_file_location(_NAME, _FILE)
target = importlib.util.module_from_spec(_spec)
sys.modules[_NAME] = target
_spec.loader.exec_module(target)



def simple(**kw):
    base = dict(turns_per_day=86_400, peak_factor=1, seconds_per_call=2,
                model_share=1, tokens_in=1000, tokens_out=0, price_in=10, price_out=0)
    base.update(kw)
    return target.Design(**base)


def test_estimate_arithmetic():
    e = target.estimate(simple())
    assert e["peak_per_second"] == 1.0
    assert e["in_flight"] == 2.0
    assert e["rupees_per_day"] == 864.0


def test_review_flags_budget_and_capacity():
    assert target.review(simple(), daily_budget=100, max_in_flight=10) == ["over budget"]
    assert target.review(simple(), daily_budget=10_000, max_in_flight=1) == ["over capacity"]
    assert target.review(simple(), daily_budget=10_000, max_in_flight=10) == []
