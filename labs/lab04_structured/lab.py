"""Starter for lab04_structured. Complete the functions that raise NotImplementedError.
See the book for the task list. The reference solution is in solution.py."""
from typing import Literal
from pydantic import BaseModel, ConfigDict, Field, ValidationError, model_validator

class Action(BaseModel):
    model_config = ConfigDict(extra='forbid', strict=True)
    intent: Literal['order_status', 'refund', 'other']
    amount: int = Field(default=0, ge=0, le=5000)
    reply: str = Field(min_length=1, max_length=300)

    @model_validator(mode='after')
    def amount_matches_intent(self):
        raise NotImplementedError('your task')
FALLBACK = Action.model_construct(intent='other', amount=0, reply='I will connect you to a teammate.')

def ask(model, prompt: str, tries: int=3):
    raise NotImplementedError('your task')

def scripted(*replies):
    queue = iter(replies)
    return lambda prompt: next(queue)
if __name__ == '__main__':
    model = scripted('Sure! refund', '{"intent": "refund", "amount": 90, "reply": "Checking."}')
    print(ask(model, 'Customer: my milk was spoiled'))
