"""Starter for lab13_capacity. Complete the functions that raise NotImplementedError.
See the book for the task list. The reference solution is in solution.py."""
from pydantic import BaseModel, Field

class Design(BaseModel):
    turns_per_day: int = Field(gt=0)
    peak_factor: float = Field(ge=1)
    seconds_per_call: float = Field(gt=0)
    model_share: float = Field(ge=0, le=1)
    tokens_in: int
    tokens_out: int
    price_in: float
    price_out: float

def estimate(d: Design) -> dict:
    raise NotImplementedError('your task')

def review(d: Design, daily_budget: float, max_in_flight: float) -> list:
    raise NotImplementedError('your task')
if __name__ == '__main__':
    d = Design(turns_per_day=40000, peak_factor=5, seconds_per_call=3, model_share=0.5, tokens_in=2000, tokens_out=300, price_in=50, price_out=150)
    print(estimate(d), review(d, 2000, 5))
