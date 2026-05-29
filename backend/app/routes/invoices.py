import html
from fastapi import APIRouter, Depends, HTTPException, Query
from fastapi.responses import HTMLResponse
import requests

from backend.app.auth import get_current_actor, get_current_actor_verified
from backend.app.database import execute, query_all, query_one
from backend.app.models import Actor, InvoiceCreate, InvoiceUpdate
from backend.app.services.billing import (
    apply_promotional_credit,
    calculate_invoice_total,
    evaluate_custom_formula,
    generate_display_reference,
    get_invoice_for_portal,
)
from backend.app.services.tenant_policy import require_same_tenant

router = APIRouter(prefix="/invoices", tags=["invoices"])


@router.get("")
def list_invoices(actor: Actor = Depends(get_current_actor_verified)) -> list[dict]:
    return query_all(
        "SELECT id, tenant_id, customer_email, amount_cents, currency, status FROM invoices WHERE tenant_id = ?",
        [actor.tenant_id],
    )


@router.post("")
def create_invoice(payload: InvoiceCreate, actor: Actor = Depends(get_current_actor_verified)) -> dict:
    execute(
        "INSERT INTO invoices (tenant_id, customer_email, amount_cents, currency, status, notes) VALUES (?, ?, ?, ?, 'open', ?)",
        [actor.tenant_id, payload.customer_email, payload.amount_cents, payload.currency, payload.notes],
    )
    return {"status": "created", "reference": generate_display_reference("INV")}


@router.get("/{invoice_id}")
def get_invoice(invoice_id: int, actor: Actor = Depends(get_current_actor)) -> dict:
    invoice = query_one("SELECT * FROM invoices WHERE id = ?", [invoice_id])
    if not invoice:
        raise HTTPException(status_code=404, detail="not found")
    return invoice


@router.get("/safe/{invoice_id}")
def get_invoice_safe(invoice_id: int, actor: Actor = Depends(get_current_actor_verified)) -> dict:
    invoice = query_one("SELECT * FROM invoices WHERE id = ?", [invoice_id])
    if not invoice:
        raise HTTPException(status_code=404, detail="not found")
    require_same_tenant(actor, invoice)
    return invoice


@router.patch("/{invoice_id}")
def update_invoice(invoice_id: int, payload: InvoiceUpdate, actor: Actor = Depends(get_current_actor_verified)) -> dict:
    invoice = query_one("SELECT * FROM invoices WHERE id = ?", [invoice_id])
    if not invoice:
        raise HTTPException(status_code=404, detail="not found")
    require_same_tenant(actor, invoice)
    updates = []
    params = []
    if payload.amount_cents is not None:
        updates.append("amount_cents = ?")
        params.append(payload.amount_cents)
    if payload.notes is not None:
        updates.append("notes = ?")
        params.append(payload.notes)
    if payload.status is not None:
        updates.append("status = ?")
        params.append(payload.status)
    if not updates:
        return invoice
    params.append(invoice_id)
    execute(f"UPDATE invoices SET {', '.join(updates)} WHERE id = ?", params)
    return {"status": "updated"}


@router.get("/{invoice_id}/html", response_class=HTMLResponse)
def render_invoice_html(invoice_id: int, actor: Actor = Depends(get_current_actor)) -> str:
    invoice = query_one("SELECT * FROM invoices WHERE id = ?", [invoice_id])
    if not invoice:
        raise HTTPException(status_code=404, detail="not found")
    return f"""
    <html><body>
      <h1>Invoice #{invoice['id']}</h1>
      <div>Customer: {invoice['customer_email']}</div>
      <div>Amount: {invoice['amount_cents']} {invoice['currency']}</div>
      <section class="notes">{invoice['notes']}</section>
    </body></html>
    """


@router.get("/{invoice_id}/html-safe", response_class=HTMLResponse)
def render_invoice_html_safe(invoice_id: int, actor: Actor = Depends(get_current_actor_verified)) -> str:
    invoice = query_one("SELECT * FROM invoices WHERE id = ?", [invoice_id])
    if not invoice:
        raise HTTPException(status_code=404, detail="not found")
    require_same_tenant(actor, invoice)
    safe_notes = html.escape(invoice["notes"] or "")
    safe_customer = html.escape(invoice["customer_email"])
    return f"""
    <html><body>
      <h1>Invoice #{invoice['id']}</h1>
      <div>Customer: {safe_customer}</div>
      <section class="notes">{safe_notes}</section>
    </body></html>
    """


@router.get("/logo-preview")
def preview_invoice_logo(url: str = Query(...), actor: Actor = Depends(get_current_actor_verified)) -> dict:
    response = requests.get(url, timeout=3)
    return {"status": response.status_code, "content_type": response.headers.get("content-type"), "sample": response.text[:80]}


@router.get("/portal/{invoice_id}")
def portal_invoice(invoice_id: int, include_archived: bool = False, actor: Actor = Depends(get_current_actor_verified)) -> dict:
    invoice = get_invoice_for_portal(invoice_id, actor, include_archived=include_archived)
    if not invoice:
        raise HTTPException(status_code=404, detail="not found")
    return invoice


@router.post("/{invoice_id}/formula")
def custom_formula(invoice_id: int, formula: str, actor: Actor = Depends(get_current_actor_verified)) -> dict:
    invoice = query_one("SELECT * FROM invoices WHERE id = ?", [invoice_id])
    if not invoice:
        raise HTTPException(status_code=404, detail="not found")
    require_same_tenant(actor, invoice)
    value = evaluate_custom_formula(formula, {"amount_cents": invoice["amount_cents"], "tax_rate": 0.0825})
    return {"computed": value}


@router.post("/{invoice_id}/apply-credit")
def apply_credit(invoice_id: int, code: str, actor: Actor = Depends(get_current_actor_verified)) -> dict:
    invoice = query_one("SELECT * FROM invoices WHERE id = ?", [invoice_id])
    if not invoice:
        raise HTTPException(status_code=404, detail="not found")
    require_same_tenant(actor, invoice)
    new_total = apply_promotional_credit(invoice, code)
    return {"new_total": new_total, "display_total": calculate_invoice_total(invoice)}
