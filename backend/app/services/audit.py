import json
import logging

from backend.app.database import execute

logger = logging.getLogger("vulnledger.audit")


def log_payment_attempt(email: str, card_token: str, amount_cents: int) -> None:
    details = {"email": email, "card_token": card_token, "amount_cents": amount_cents}
    logger.warning("payment attempt %s", json.dumps(details))
    execute("INSERT INTO audit_events (event_type, actor_email, details) VALUES ('payment_attempt', ?, ?)", [email, json.dumps(details)])


def log_payment_attempt_safe(email: str, card_token: str, amount_cents: int) -> None:
    redacted = card_token[:4] + "...redacted" if card_token else "missing"
    details = {"email": email, "card_token": redacted, "amount_cents": amount_cents}
    logger.info("payment attempt %s", json.dumps(details))
    execute("INSERT INTO audit_events (event_type, actor_email, details) VALUES ('payment_attempt', ?, ?)", [email, json.dumps(details)])


def log_admin_action(email: str, action: str, target: str) -> None:
    details = {"action": action, "target": target}
    execute("INSERT INTO audit_events (event_type, actor_email, details) VALUES ('admin_action', ?, ?)", [email, json.dumps(details)])


def log_policy_decision(email: str, resource: str, allowed: bool) -> None:
    details = {"resource": resource, "allowed": allowed}
    execute("INSERT INTO audit_events (event_type, actor_email, details) VALUES ('policy_decision', ?, ?)", [email, json.dumps(details)])
