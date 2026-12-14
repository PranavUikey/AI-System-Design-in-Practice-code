"""Starter for lab10_serving. Complete the functions that raise NotImplementedError.
See the book for the task list. The reference solution is in solution.py."""
import asyncio
from fastapi import FastAPI
from pydantic import BaseModel, Field

class Ask(BaseModel):
    question: str = Field(min_length=1, max_length=500)

def cache_key(version: str, question: str) -> tuple:
    raise NotImplementedError('your task')

def create_app(model, version: str='v1', timeout: float=0.2) -> FastAPI:
    app = FastAPI()
    cache = {}

    @app.post('/ask')
    async def ask(body: Ask):
        raise NotImplementedError('your task')
    return app

async def fake_model(question: str) -> str:
    await asyncio.sleep(0.01)
    return 'Slots run from 7 am to 11 pm.'
app = create_app(fake_model)
if __name__ == '__main__':
    from fastapi.testclient import TestClient
    client = TestClient(app)
    for q in ['When are slots?', ' when ARE slots? ']:
        print(client.post('/ask', json={'question': q}).json())
