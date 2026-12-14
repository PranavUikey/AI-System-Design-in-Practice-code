"""Lab 13: back every design review with numbers."""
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
    peak = d.turns_per_day / 86_400 * d.peak_factor
    per_call = (d.tokens_in * d.price_in + d.tokens_out * d.price_out) / 1_000_000
    return {
        "peak_per_second": peak,
        "in_flight": peak * d.model_share * d.seconds_per_call,
        "rupees_per_day": d.turns_per_day * d.model_share * per_call,
    }


def review(d: Design, daily_budget: float, max_in_flight: float) -> list:
    e = estimate(d)
    checks = [
        ("over budget", e["rupees_per_day"] > daily_budget),
        ("over capacity", e["in_flight"] > max_in_flight),
    ]
    return [name for name, bad in checks if bad]


if __name__ == "__main__":
    d = Design(
        turns_per_day=40_000,
        peak_factor=5,
        seconds_per_call=3,
        model_share=0.5,
        tokens_in=2000,
        tokens_out=300,
        price_in=50,
        price_out=150,
    )
    print(estimate(d), review(d, 2000, 5))
