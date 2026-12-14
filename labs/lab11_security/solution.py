"""Lab 11: assume the model will be fooled and limit what it can do."""
import re

from pydantic import BaseModel, ConfigDict, ValidationError

ORDERS = {"QK101": "asha", "QK202": "ravi"}
ALLOWED = {"order_status", "request_refund"}


class ToolCall(BaseModel):
    model_config = ConfigDict(extra="forbid")
    name: str
    order: str


def authorise(user: str, raw: dict, read_untrusted: bool) -> tuple:
    try:
        call = ToolCall.model_validate(raw)
    except ValidationError:
        return False, "malformed"
    if call.name not in ALLOWED:
        return False, "unknown tool"
    if ORDERS.get(call.order) != user:
        return False, "not your order"
    if read_untrusted and call.name == "request_refund":
        return False, "needs human review"
    return True, "ok"


def redact(text: str) -> str:
    text = re.sub(r"[\w.+-]+@[\w-]+\.[\w.]*\w", "[email]", text)
    return re.sub(r"(?<!\d)(?:\+91[ -]?)?\d{10}(?!\d)", "[phone]", text)


def clean_output(text: str, allowed: tuple = ("quickkart.example",)) -> str:
    def keep(match):
        is_image, label, host = match.group(1), match.group(2), match.group(3)
        return match.group(0) if not is_image and host in allowed else label

    return re.sub(r"(!?)\[([^\]]*)\]\(https?://([^/)\s]+)[^)]*\)", keep, text)


if __name__ == "__main__":
    hostile = {"name": "request_refund", "order": "QK101"}
    print(authorise("asha", hostile, read_untrusted=True))
    print(redact("Call 9876543210 or mail asha@example.com."))
    print(clean_output("![x](https://evil.example/?d=1) done"))
