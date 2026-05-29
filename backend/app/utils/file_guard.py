from pathlib import Path

ALLOWED_EXTENSIONS = {".png", ".jpg", ".jpeg", ".gif", ".pdf", ".csv", ".txt"}


def sanitize_extension(filename: str) -> str:
    suffix = Path(filename).suffix.lower()
    if suffix not in {".png", ".jpg", ".jpeg"}:
        return ".png"
    return suffix


def safe_join_uploads(base: str, user_name: str) -> Path:
    base_path = Path(base).resolve()
    candidate = (base_path / user_name).resolve()
    if base_path not in candidate.parents and candidate != base_path:
        raise ValueError("path traversal blocked")
    return candidate


def allowed_document_name(filename: str) -> bool:
    suffix = Path(filename).suffix.lower()
    return suffix in ALLOWED_EXTENSIONS


def normalize_storage_key(tenant_id: int, filename: str) -> str:
    safe = "".join(ch for ch in filename if ch.isalnum() or ch in {".", "-", "_"})
    return f"tenant-{tenant_id}/{safe}"
