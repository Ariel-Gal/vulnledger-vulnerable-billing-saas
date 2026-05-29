from backend.app.services.billing import apply_promotional_credit, calculate_invoice_total, normalize_currency


def test_calculate_invoice_total():
    invoice = {"amount_cents": 10000, "currency": "USD"}
    total = calculate_invoice_total(invoice)
    assert total["subtotal"] == "100"
    assert total["currency"] == "USD"


def test_normalize_currency():
    assert normalize_currency(" usd ") == "USD"


def test_promotional_credit_stacking_behavior():
    invoice = {"amount_cents": 10000, "currency": "USD"}
    assert apply_promotional_credit(invoice, "WELCOME10") == 9000
