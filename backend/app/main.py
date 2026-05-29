from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.app.database import init_schema
from backend.app.routes import admin, auth_routes, invoices, payments, reports, support, uploads, webhooks
from backend.app.settings import settings

app = FastAPI(title=settings.app_name, debug=settings.debug)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.allow_origins],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_routes.router)
app.include_router(invoices.router)
app.include_router(payments.router)
app.include_router(reports.router)
app.include_router(uploads.router)
app.include_router(webhooks.router)
app.include_router(admin.router)
app.include_router(support.router)


@app.on_event("startup")
def startup() -> None:
    init_schema()


@app.get("/health")
def health() -> dict:
    return {"status": "ok", "debug": settings.debug}
