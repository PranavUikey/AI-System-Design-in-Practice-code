import os, importlib.util, pathlib
HERE = pathlib.Path(__file__).parent
_FILE = HERE / ("solution.py" if os.environ.get("BOOK_SOLUTION") else "lab.py")
_NAME = HERE.name + "_target"
_spec = importlib.util.spec_from_file_location(_NAME, _FILE)
target = importlib.util.module_from_spec(_spec)
import sys
sys.modules[_NAME] = target
_spec.loader.exec_module(target)



def test_chunks_are_sentences_with_their_document():
    chunks = target.chunk({"a.md": "One thing. Two things."})
    assert chunks == [("a.md", "One thing."), ("a.md", "Two things.")]


def test_refund_question_cites_its_document():
    answer = target.Index().answer("When are refunds issued?")
    assert "[refund.md]" in answer
    assert "5 working days" in answer


def test_unknown_question_is_refused():
    assert target.Index().answer("Do you sell car insurance?").startswith("I do not know")
