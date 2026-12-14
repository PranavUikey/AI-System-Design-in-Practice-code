"""Starter for lab11_security. Complete the functions that raise NotImplementedError.
See the book for the task list. The reference solution is in solution.py."""
import re
from pydantic import BaseModel, ConfigDict, ValidationError
ORDERS = {'QK101': 'asha', 'QK202': 'ravi'}
ALLOWED = {'order_status', 'request_refund'}

class ToolCall(BaseModel):
    model_config = ConfigDict(extra='forbid')
    name: str
    order: str

def authorise(user: str, raw: dict, read_untrusted: bool) -> tuple:
    raise NotImplementedError('your task')

def redact(text: str) -> str:
    raise NotImplementedError('your task')

def clean_output(text: str, allowed: tuple=('quickkart.example',)) -> str:
    raise NotImplementedError('your task')
if __name__ == '__main__':
    hostile = {'name': 'request_refund', 'order': 'QK101'}
    print(authorise('asha', hostile, read_untrusted=True))
    print(redact('Call 9876543210 or mail asha@example.com.'))
    print(clean_output('![x](https://evil.example/?d=1) done'))
