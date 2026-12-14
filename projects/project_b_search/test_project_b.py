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



def test_restricted_document_never_shown_to_public():
    engine = target.Engine()
    for kind, question, _ in target.QUESTIONS:
        if kind != "acl":
            assert "stf1" not in engine.search(question, staff=False)


def test_staff_can_see_restricted_document():
    assert "stf1" in target.Engine().search("payment fraud guide", staff=True)


def test_deleted_text_cannot_be_retrieved():
    engine = target.Engine()
    engine.delete("ret1")
    for method in ("keyword", "chars", "hybrid"):
        assert "ret1" not in engine.search("damaged item refunds", method=method)


def test_unanswerable_questions_are_refused_by_keyword_search():
    engine = target.Engine()
    for kind, question, want in target.QUESTIONS:
        if kind == "none":
            assert engine.search(question, method="keyword") == []
