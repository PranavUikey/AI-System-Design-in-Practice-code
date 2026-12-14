import os, importlib.util, pathlib, sys
HERE = pathlib.Path(__file__).parent
_FILE = HERE / ("solution.py" if os.environ.get("BOOK_SOLUTION") else "lab.py")
_NAME = HERE.name + "_target"
_spec = importlib.util.spec_from_file_location(_NAME, _FILE)
target = importlib.util.module_from_spec(_spec)
sys.modules[_NAME] = target
_spec.loader.exec_module(target)

import asyncio

from fastapi.testclient import TestClient


def test_cache_key_normalises_case_and_spaces():
    assert target.cache_key("v1", "  Where  IS ") == target.cache_key("v1", "where is")


def test_second_identical_question_is_served_from_cache():
    client = TestClient(target.create_app(target.fake_model))
    first = client.post("/ask", json={"question": "When are slots?"}).json()
    second = client.post("/ask", json={"question": " when ARE slots? "}).json()
    assert first["source"] == "model"
    assert second["source"] == "cache"


def test_slow_model_gives_fallback_and_is_not_cached():
    async def slow(question):
        await asyncio.sleep(1)
        return "late"

    client = TestClient(target.create_app(slow, timeout=0.05))
    assert client.post("/ask", json={"question": "hi"}).json()["source"] == "fallback"
    assert client.post("/ask", json={"question": "hi"}).json()["source"] == "fallback"
