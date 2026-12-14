"""Lab 10: a FastAPI service with a safe cache, a timeout and a fallback."""
import asyncio

from fastapi import FastAPI
from pydantic import BaseModel, Field


class Ask(BaseModel):
    question: str = Field(min_length=1, max_length=500)


def cache_key(version: str, question: str) -> tuple:
    return version, " ".join(question.lower().split())


def create_app(model, version: str = "v1", timeout: float = 0.2) -> FastAPI:
    app = FastAPI()
    cache = {}

    @app.post("/ask")
    async def ask(body: Ask):
        key = cache_key(version, body.question)
        if key in cache:
            return {"answer": cache[key], "source": "cache"}
        try:
            answer = await asyncio.wait_for(model(body.question), timeout)
        except Exception:
            return {"answer": "A teammate will help you.", "source": "fallback"}
        cache[key] = answer
        return {"answer": answer, "source": "model"}

    return app


async def fake_model(question: str) -> str:
    await asyncio.sleep(0.01)
    return "Slots run from 7 am to 11 pm."


# Run a real server with: uvicorn solution:app
app = create_app(fake_model)

if __name__ == "__main__":
    from fastapi.testclient import TestClient

    client = TestClient(app)
    for q in ["When are slots?", " when ARE slots? "]:
        print(client.post("/ask", json={"question": q}).json())
