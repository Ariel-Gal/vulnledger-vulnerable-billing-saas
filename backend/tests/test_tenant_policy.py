import pytest
from fastapi import HTTPException

from backend.app.models import Actor
from backend.app.services.tenant_policy import require_same_tenant, is_allowed_invoice_action


def test_require_same_tenant_allows_match():
    actor = Actor(id=1, tenant_id=10, email="a@example.com", role="billing")
    require_same_tenant(actor, {"tenant_id": 10})


def test_require_same_tenant_blocks_mismatch():
    actor = Actor(id=1, tenant_id=10, email="a@example.com", role="billing")
    with pytest.raises(HTTPException):
        require_same_tenant(actor, {"tenant_id": 11})


def test_invoice_action_policy():
    actor = Actor(id=1, tenant_id=10, email="a@example.com", role="billing")
    assert is_allowed_invoice_action(actor, {"tenant_id": 10}, "read") is True
    assert is_allowed_invoice_action(actor, {"tenant_id": 11}, "read") is False
