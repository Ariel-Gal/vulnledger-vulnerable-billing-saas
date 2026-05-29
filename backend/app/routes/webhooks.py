import hashlib
import hmac
from datetime import datetime, timezone
from xml.etree import ElementTree

from fastapi import APIRouter, Header, HTTPException, Request

from backend.app.database import execute, query_one
from backend.app.settings import settings

router = APIRouter(prefix="/webhooks", tags=["webhooks"])


@router.post("/stripe-unsafe")
async def stripe_webhook_unsafe(request: Request) -> dict:
    payload = await request.json()
    event_id = payload.get("id", "missing")
    if payload.get("type") == "invoice.paid":
        invoice_id = payload.get("data", {}).get("object", {}).get("invoice_id")
        if invoice_id:
            execute("UPDATE invoices SET status = 'paid' WHERE id = ?", [invoice_id])
    execute(
        "INSERT OR REPLACE INTO webhook_events (id, provider, received_at) VALUES (?, 'stripe', ?)",
        [event_id, datetime.now(timezone.utc).isoformat()],
    )
    return {"received": True}


@router.post("/stripe-safe")
async def stripe_webhook_safe(request: Request, stripe_signature: str | None = Header(default=None)) -> dict:
    body = await request.body()
    expected = hmac.new(settings.webhook_secret.encode(), body, hashlib.sha256).hexdigest()
    if not stripe_signature or not hmac.compare_digest(expected, stripe_signature):
        raise HTTPException(status_code=401, detail="bad signature")
    payload = await request.json()
    event_id = payload.get("id")
    if not event_id:
        raise HTTPException(status_code=400, detail="missing id")
    existing = query_one("SELECT id FROM webhook_events WHERE id = ?", [event_id])
    if existing:
        return {"duplicate": True}
    execute("INSERT INTO webhook_events (id, provider, received_at) VALUES (?, 'stripe', ?)", [event_id, datetime.now(timezone.utc).isoformat()])
    return {"received": True}


@router.post("/stripe-weak")
async def stripe_webhook_weak_idempotency(request: Request, stripe_signature: str | None = Header(default=None)) -> dict:
    body = await request.body()
    expected = hmac.new(settings.webhook_secret.encode(), body, hashlib.sha256).hexdigest()
    if not stripe_signature or not hmac.compare_digest(expected, stripe_signature):
        raise HTTPException(status_code=401, detail="bad signature")
    payload = await request.json()
    event_id = payload.get("id")
    if payload.get("type") == "payment.refunded":
        payment_id = payload.get("data", {}).get("object", {}).get("payment_id")
        amount = payload.get("data", {}).get("object", {}).get("amount", 0)
        execute("INSERT INTO refunds (payment_id, amount_cents, status, reason) VALUES (?, ?, 'approved', 'webhook')", [payment_id, amount])
    execute("INSERT OR REPLACE INTO webhook_events (id, provider, received_at) VALUES (?, 'stripe', ?)", [event_id, datetime.now(timezone.utc).isoformat()])
    return {"received": True}


@router.post("/partner-xml")
async def import_partner_xml(request: Request) -> dict:
    body = await request.body()
    root = ElementTree.fromstring(body)
    return {"root": root.tag, "children": len(list(root))}
