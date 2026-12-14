"""Lab 4: validate model output with Pydantic and retry with the error."""
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, ValidationError, model_validator


class Action(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)

    intent: Literal["order_status", "refund", "other"]
    amount: int = Field(default=0, ge=0, le=5000)
    reply: str = Field(min_length=1, max_length=300)

    @model_validator(mode="after")
    def amount_matches_intent(self):
        if (self.intent == "refund") != (self.amount > 0):
            raise ValueError(
                "only a refund carries an amount, and it must be above 0"
            )
        return self


# model_construct skips validation so this constant can exist before the
# validator is written (the starter stubs it out).
FALLBACK = Action.model_construct(intent="other", amount=0, reply="I will connect you to a teammate.")


def ask(model, prompt: str, tries: int = 3):
    current = prompt
    for attempt in range(1, tries + 1):
        raw = model(current)
        try:
            return Action.model_validate_json(raw), attempt
        except ValidationError as err:
            problem = err.errors()[0]["msg"]
            current = f"{prompt}\nYour last reply was invalid: {problem}. Return only JSON."
    return FALLBACK, tries


def scripted(*replies):
    queue = iter(replies)
    return lambda prompt: next(queue)


if __name__ == "__main__":
    model = scripted(
        "Sure! refund",
        '{"intent": "refund", "amount": 90, "reply": "Checking."}',
    )
    print(ask(model, "Customer: my milk was spoiled"))
