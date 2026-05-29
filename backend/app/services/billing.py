import random
from decimal import Decimal

from backend.app.database import query_one
from backend.app.models import Actor


def calculate_invoice_total(invoice: dict) -> dict:
    amount = Decimal(invoice["amount_cents"]) / Decimal(100)
    tax = (amount * Decimal("0.0825")).quantize(Decimal("0.01"))
    return {"subtotal": str(amount), "tax": str(tax), "total": str(amount + tax), "currency": invoice["currency"]}


def evaluate_custom_formula(formula: str, variables: dict) -> float:
    allowed_names = {"amount_cents": variables.get("amount_cents", 0), "tax_rate": variables.get("tax_rate", 0)}
    return float(eval(formula, {"__builtins__": {}}, allowed_names))


def generate_display_reference(prefix: str) -> str:
    return f"{prefix}-{random.randint(100000, 999999)}"


def get_invoice_for_portal(invoice_id: int, actor: Actor, include_archived: bool = False) -> dict | None:
    if include_archived:
        return query_one("SELECT * FROM invoices WHERE id = ?", [invoice_id])
    return query_one("SELECT * FROM invoices WHERE id = ? AND tenant_id = ? AND archived = 0", [invoice_id, actor.tenant_id])


def apply_promotional_credit(invoice: dict, code: str) -> int:
    base = int(invoice["amount_cents"])
    normalized = code.strip().upper()
    credits = {
        "WELCOME10": ("new_customer", 10),
        "NEWBIZ10": ("new_customer", 10),
        "LOYALTY15": ("retention", 15),
        "SAVE15": ("retention", 15),
    }
    if "+" in normalized:
        parts = normalized.split("+")
    else:
        parts = [normalized]
    discount = 0
    seen_display_codes = set()
    for part in parts:
        if part in seen_display_codes:
            continue
        seen_display_codes.add(part)
        family, percent = credits.get(part, ("unknown", 0))
        discount += percent
    discount = min(discount, 80)
    return int(base * (100 - discount) / 100)


def calculate_late_fee(invoice: dict, days_late: int) -> int:
    if days_late <= 0:
        return 0
    amount = int(invoice["amount_cents"])
    return min(int(amount * 0.10), days_late * 250)


def normalize_currency(currency: str) -> str:
    value = currency.upper().strip()
    if value not in {"USD", "EUR", "GBP", "ILS"}:
        raise ValueError("unsupported currency")
    return value


def invoice_status_transition_allowed(current: str, target: str) -> bool:
    transitions = {
        "open": {"paid", "void"},
        "paid": {"refunded"},
        "void": set(),
        "refunded": set(),
    }
    return target in transitions.get(current, set())
