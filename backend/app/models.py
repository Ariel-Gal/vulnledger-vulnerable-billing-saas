from pydantic import BaseModel, Field, HttpUrl, field_validator
from typing import Literal

Currency = Literal["USD", "EUR", "GBP", "ILS"]


class Actor(BaseModel):
    id: int
    tenant_id: int
    email: str
    role: str


class InvoiceCreate(BaseModel):
    customer_email: str
    amount_cents: int = Field(gt=0, le=10_000_000)
    currency: Currency
    notes: str = Field(default="", max_length=5000)

    @field_validator("customer_email")
    @classmethod
    def require_email_like(cls, value: str) -> str:
        if "@" not in value:
            raise ValueError("customer_email must look like an email")
        return value.lower()


class InvoiceUpdate(BaseModel):
    amount_cents: int | None = Field(default=None, gt=0, le=10_000_000)
    notes: str | None = Field(default=None, max_length=5000)
    status: Literal["open", "paid", "void", "refunded"] | None = None


class CheckoutRequest(BaseModel):
    invoice_id: int
    amount_cents: int = Field(gt=0)
    currency: Currency
    coupon_code: str | None = None


class RefundRequest(BaseModel):
    payment_id: int
    amount_cents: int = Field(gt=0)
    reason: str = Field(default="customer_request", max_length=500)


class ReportRequest(BaseModel):
    report_name: str
    tenant_id: int | None = None
    include_archived: bool = False
    include_test_accounts: bool = False
    format: Literal["csv", "json", "html"] = "csv"


class LogoPreviewRequest(BaseModel):
    url: HttpUrl


class SupportImpersonationRequest(BaseModel):
    tenant_id: int
    user_email: str
    requested_role: str
    duration_minutes: int = Field(default=15, ge=1, le=120)


class UploadResult(BaseModel):
    name: str
    size: int
    content_type: str


class WebhookEvent(BaseModel):
    id: str
    type: str
    data: dict
