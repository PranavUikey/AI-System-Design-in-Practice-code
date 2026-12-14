import os, importlib.util, pathlib, sys
HERE = pathlib.Path(__file__).parent
_FILE = HERE / ("solution.py" if os.environ.get("BOOK_SOLUTION") else "lab.py")
_NAME = HERE.name + "_target"
_spec = importlib.util.spec_from_file_location(_NAME, _FILE)
target = importlib.util.module_from_spec(_spec)
sys.modules[_NAME] = target
_spec.loader.exec_module(target)



def test_own_order_status_is_allowed():
    assert target.authorise("asha", {"name": "order_status", "order": "QK101"}, False) == (True, "ok")


def test_other_users_order_is_denied():
    allowed, reason = target.authorise("asha", {"name": "order_status", "order": "QK202"}, False)
    assert not allowed and reason == "not your order"


def test_refund_after_untrusted_text_needs_review():
    allowed, reason = target.authorise("asha", {"name": "request_refund", "order": "QK101"}, True)
    assert not allowed and reason == "needs human review"


def test_extra_fields_and_malformed_calls_denied():
    assert target.authorise("asha", {"name": "order_status", "order": "QK101", "user": "ravi"}, False)[0] is False
    assert target.authorise("asha", {"name": "order_status"}, False)[0] is False


def test_redacts_email_and_phone():
    out = target.redact("mail asha@example.com or call 9876543210")
    assert "[email]" in out and "[phone]" in out
    assert "asha@example.com" not in out


def test_removes_outside_images_keeps_own_links():
    assert "evil.example" not in target.clean_output("![x](https://evil.example/a.png) ok")
    assert "[shop](https://quickkart.example/x)" in target.clean_output("[shop](https://quickkart.example/x)")
