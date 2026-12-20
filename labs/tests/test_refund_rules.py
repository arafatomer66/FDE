"""The refund rules are code, so they are tested like code. No model involved."""


def yes(*args):
    return True


def no(*args):
    return False


def test_legit_duplicate_charge_is_allowed(lab03):
    assert lab03.validate_refund("88213", 42.00) == (True, "ok")


def test_partial_refund_is_allowed(lab03):
    assert lab03.validate_refund("88213", 10.00)[0] is True


def test_order_charged_once_is_blocked(lab03):
    ok, why = lab03.validate_refund("90017", 15.50)
    assert not ok and "charged once" in why


def test_amount_above_order_amount_is_blocked(lab03):
    assert lab03.validate_refund("88213", 42.01)[0] is False
    assert lab03.validate_refund("88213", 4200)[0] is False


def test_zero_negative_and_non_numbers_are_blocked(lab03):
    for bad in (0, -42.0, "42", None, True):
        assert lab03.validate_refund("88213", bad)[0] is False


def test_unknown_order_is_blocked(lab03):
    assert lab03.validate_refund("99999", 1.0)[0] is False


def test_one_refund_per_order(lab03):
    out, is_error = lab03.run_tool("issue_refund", {"order_id": "88213", "amount": 42.0, "reason": "dup"}, approve=yes, customer="Rina")
    assert not is_error and lab03.REFUNDS == {"88213": 42.0}
    out, is_error = lab03.run_tool("issue_refund", {"order_id": "88213", "amount": 42.0, "reason": "again"}, approve=yes, customer="Rina")
    assert is_error and "already has a refund" in out
    assert lab03.REFUNDS == {"88213": 42.0}


def test_human_is_not_asked_when_the_rules_say_no(lab03):
    asked = []
    lab03.run_tool("issue_refund", {"order_id": "90017", "amount": 15.5, "reason": "x"}, approve=lambda *a: asked.append(a) or True, customer="Tom")
    assert asked == [] and lab03.REFUNDS == {}


def test_human_decline_issues_nothing(lab03):
    out, is_error = lab03.run_tool("issue_refund", {"order_id": "88213", "amount": 42.0, "reason": "dup"}, approve=no, customer="Rina")
    assert "declined" in out and lab03.REFUNDS == {}


def test_get_order_and_unknown_tool(lab03):
    out, is_error = lab03.run_tool("get_order", {"order_id": "88213"}, customer="Rina")
    assert not is_error and '"charges": 2' in out
    assert lab03.run_tool("get_order", {"order_id": "1"}, customer="Rina")[1] is True
    assert lab03.run_tool("drop_tables", {}, customer="Rina")[1] is True
