"""Lab 7: a refund workflow in LangGraph with limits and human approval."""
from typing import TypedDict

from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import END, START, StateGraph
from langgraph.types import Command, interrupt

ORDERS = {"QK101": {"user": "asha", "total": 500}}
AUTO_LIMIT = 200


class State(TypedDict, total=False):
    user: str
    order: str
    amount: int
    decision: str


def policy(user: str, order: str, amount: int) -> str:
    record = ORDERS.get(order)
    if not record or record["user"] != user or not 0 < amount <= record["total"]:
        return "reject"
    return "approve" if amount <= AUTO_LIMIT else "review"


def check(state: State):
    return {"decision": policy(state["user"], state["order"], state["amount"])}


def human(state: State):
    answer = interrupt({"order": state["order"], "amount": state["amount"]})
    return {"decision": "approve" if answer == "yes" else "reject"}


def build(ledger: list):
    def pay(state: State):
        entry = (state["order"], state["amount"])
        if entry not in ledger:  # the same request is never paid twice
            ledger.append(entry)
        return {}

    g = StateGraph(State)
    g.add_node("check", check)
    g.add_node("human", human)
    g.add_node("pay", pay)
    g.add_edge(START, "check")
    g.add_conditional_edges(
        "check",
        lambda s: s["decision"],
        {"approve": "pay", "review": "human", "reject": END},
    )
    g.add_conditional_edges(
        "human", lambda s: s["decision"], {"approve": "pay", "reject": END}
    )
    g.add_edge("pay", END)
    return g.compile(checkpointer=InMemorySaver())


if __name__ == "__main__":
    ledger = []
    app = build(ledger)
    config = {"configurable": {"thread_id": "ticket-1"}}
    app.invoke({"user": "asha", "order": "QK101", "amount": 400}, config)
    print("waiting for approval, paid:", ledger)
    app.invoke(Command(resume="yes"), config)
    print("approved, paid:", ledger)
