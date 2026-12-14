"""Starter for lab07_agent. Complete the functions that raise NotImplementedError.
See the book for the task list. The reference solution is in solution.py."""
from typing import TypedDict
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import END, START, StateGraph
from langgraph.types import Command, interrupt
ORDERS = {'QK101': {'user': 'asha', 'total': 500}}
AUTO_LIMIT = 200

class State(TypedDict, total=False):
    user: str
    order: str
    amount: int
    decision: str

def policy(user: str, order: str, amount: int) -> str:
    raise NotImplementedError('your task')

def check(state: State):
    return {'decision': policy(state['user'], state['order'], state['amount'])}

def human(state: State):
    raise NotImplementedError('your task')

def build(ledger: list):

    def pay(state: State):
        entry = (state['order'], state['amount'])
        if entry not in ledger:
            ledger.append(entry)
        return {}
    g = StateGraph(State)
    g.add_node('check', check)
    g.add_node('human', human)
    g.add_node('pay', pay)
    g.add_edge(START, 'check')
    g.add_conditional_edges('check', lambda s: s['decision'], {'approve': 'pay', 'review': 'human', 'reject': END})
    g.add_conditional_edges('human', lambda s: s['decision'], {'approve': 'pay', 'reject': END})
    g.add_edge('pay', END)
    return g.compile(checkpointer=InMemorySaver())
if __name__ == '__main__':
    ledger = []
    app = build(ledger)
    config = {'configurable': {'thread_id': 'ticket-1'}}
    app.invoke({'user': 'asha', 'order': 'QK101', 'amount': 400}, config)
    print('waiting for approval, paid:', ledger)
    app.invoke(Command(resume='yes'), config)
    print('approved, paid:', ledger)
