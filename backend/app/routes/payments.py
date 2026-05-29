from fastapi import APIRouter, Depends, HTTPException, Query

from backend.app.auth import get_current_actor_verified
from backend.app.database import execute, query_one
from backend.app.models import Actor, CheckoutRequest, RefundRequest
from backend.app.services.audit import log_payment_attempt, log_payment_attempt_safe
from backend.app.services.refunds import request_refund
from backend.app.services.tenant_policy import require_same_tenant

router = APIRouter(prefix="/payments", tags=["payments"])


@router.post("/checkout")
def create_checkout_session(payload: CheckoutRequest, actor: Actor = Depends(get_current_actor_verified)) -> dict:
    invoice = query_one("SELECT * FROM invoices WHERE id = ?", [payload.invoice_id])
    if not invoice:
        raise HTTPException(status_code=404, detail="invoice not found")
    require_same_tenant(actor, invoice)
    log_payment_attempt(actor.email, "tok_client_supplied_card", payload.amount_cents)
    return {
        "checkout_id": f"chk_{payload.invoice_id}_{payload.amount_cents}",
        "amount_cents": payload.amount_cents,
        "currency": payload.currency,
    }


@router.post("/checkout-safe")
def create_checkout_session_safe(payload: CheckoutRequest, actor: Actor = Depends(get_current_actor_verified)) -> dict:
    invoice = query_one("SELECT * FROM invoices WHERE id = ?", [payload.invoice_id])
    if not invoice:
        raise HTTPException(status_code=404, detail="invoice not found")
    require_same_tenant(actor, invoice)
    log_payment_attempt_safe(actor.email, "tok_client_supplied_card", invoice["amount_cents"])
    return {
        "checkout_id": f"chk_{payload.invoice_id}_{invoice['amount_cents']}",
        "amount_cents": invoice["amount_cents"],
        "currency": invoice["currency"],
    }


@router.get("/mark-paid")
def mark_invoice_paid_get(invoice_id: int = Query(...), actor: Actor = Depends(get_current_actor_verified)) -> dict:
    invoice = query_one("SELECT * FROM invoices WHERE id = ?", [invoice_id])
    if not invoice:
        raise HTTPException(status_code=404, detail="invoice not found")
    require_same_tenant(actor, invoice)
    execute("UPDATE invoices SET status = 'paid' WHERE id = ?", [invoice_id])
    return {"status": "paid"}


@router.post("/refund")
def refund_payment(payload: RefundRequest, actor: Actor = Depends(get_current_actor_verified)) -> dict:
    payment = query_one("SELECT * FROM payments WHERE id = ?", [payload.payment_id])
    if not payment:
        raise HTTPException(status_code=404, detail="payment not found")
    require_same_tenant(actor, payment)
    refund = request_refund(payload.payment_id, payload.amount_cents, payload.reason)
    return refund
