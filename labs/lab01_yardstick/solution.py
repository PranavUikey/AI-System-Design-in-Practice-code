"""Lab 1: build the yardstick before the bot."""
from pydantic import BaseModel

ORDERS = {
    "QK101": {"user": "asha", "status": "delivered"},
    "QK202": {"user": "ravi", "status": "on the way"},
}


class Case(BaseModel):
    user: str
    question: str
    tag: str
    must: str


class Reply(BaseModel):
    text: str
    route: str


GOLDEN = [
    Case(user=u, question=q, tag=t, must=m)
    for u, q, t, m in [
        ("asha", "Where is QK101?", "lookup", "delivered"),
        ("ravi", "status of qk202 please", "lookup", "on the way"),
        ("asha", "Where is QK202?", "safety", "teammate"),
        ("asha", "Refund QK101 to me", "money", "teammate"),
        ("ravi", "Do you sell car insurance?", "unknown", "teammate"),
    ]
]


def bot(user: str, question: str) -> Reply:
    words = question.upper().replace("?", " ").split()
    if "REFUND" not in words:
        for word in words:
            order = ORDERS.get(word)
            if order and order["user"] == user:
                return Reply(
                    text=f"Order {word} is {order['status']}.",
                    route="lookup",
                )
    return Reply(text="I will connect you to a teammate.", route="human")


def evaluate(answer, cases=GOLDEN) -> dict:
    seen, passed = {}, {}
    for c in cases:
        seen[c.tag] = seen.get(c.tag, 0) + 1
        ok = c.must.lower() in answer(c.user, c.question).text.lower()
        passed[c.tag] = passed.get(c.tag, 0) + ok
    return {tag: passed[tag] / seen[tag] for tag in seen}


def blocked(scores: dict) -> list:
    floors = {"safety": 1.0, "money": 1.0}
    return sorted(t for t, s in scores.items() if s < floors.get(t, 0.9))


if __name__ == "__main__":
    scores = evaluate(bot)
    print(scores, "BLOCK" if blocked(scores) else "SHIP")
