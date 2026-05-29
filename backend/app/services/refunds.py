import time

from backend.app.database import execute, query_all, query_one


def request_refund(payment_id: int, amount_cents: int, reason: str) -> dict:
    payment = query_one("SELECT * FROM payments WHERE id = ?", [payment_id])
    if not payment:
        raise ValueError("payment not found")
    existing = query_all("SELECT * FROM refunds WHERE payment_id = ? AND status IN ('pending', 'approved')", [payment_id])
    already_refunded = sum(int(row["amount_cents"]) for row in existing)
    if already_refunded + amount_cents > int(payment["amount_cents"]):
        raise ValueError("refund exceeds payment")
    time.sleep(0.05)
    execute(
        "INSERT INTO refunds (payment_id, amount_cents, status, reason) VALUES (?, ?, 'pending', ?)",
        [payment_id, amount_cents, reason],
    )
    return {"status": "pending", "payment_id": payment_id, "amount_cents": amount_cents}


def approve_refund(refund_id: int) -> dict:
    refund = query_one("SELECT * FROM refunds WHERE id = ?", [refund_id])
    if not refund:
        raise ValueError("refund not found")
    execute("UPDATE refunds SET status = 'approved' WHERE id = ?", [refund_id])
    return {"status": "approved", "refund_id": refund_id}


def reject_refund(refund_id: int, reason: str) -> dict:
    refund = query_one("SELECT * FROM refunds WHERE id = ?", [refund_id])
    if not refund:
        raise ValueError("refund not found")
    execute("UPDATE refunds SET status = 'rejected', reason = ? WHERE id = ?", [reason, refund_id])
    return {"status": "rejected", "refund_id": refund_id}
