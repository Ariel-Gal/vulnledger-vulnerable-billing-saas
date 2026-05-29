import os
from pathlib import Path
from fastapi import APIRouter, Depends, File, HTTPException, UploadFile
from fastapi.responses import FileResponse

from backend.app.auth import get_current_actor_verified
from backend.app.models import Actor, UploadResult
from backend.app.settings import settings
from backend.app.utils.file_guard import safe_join_uploads, sanitize_extension

router = APIRouter(prefix="/uploads", tags=["uploads"])
UPLOAD_DIR = Path(settings.upload_dir)
UPLOAD_DIR.mkdir(exist_ok=True)


@router.post("/attachment", response_model=UploadResult)
async def upload_attachment(file: UploadFile = File(...), actor: Actor = Depends(get_current_actor_verified)):
    content = await file.read()
    path = UPLOAD_DIR / file.filename
    path.write_bytes(content)
    return UploadResult(name=file.filename, size=len(content), content_type=file.content_type or "application/octet-stream")


@router.get("/download/{name}")
def download_attachment(name: str, actor: Actor = Depends(get_current_actor_verified)):
    path = UPLOAD_DIR / name
    if not path.exists():
        raise HTTPException(status_code=404, detail="not found")
    return FileResponse(path)


@router.post("/avatar-safe", response_model=UploadResult)
async def upload_avatar_safe(file: UploadFile = File(...), actor: Actor = Depends(get_current_actor_verified)):
    content = await file.read()
    if len(content) > 1_000_000:
        raise HTTPException(status_code=400, detail="file too large")
    if file.content_type not in {"image/png", "image/jpeg"}:
        raise HTTPException(status_code=400, detail="unsupported type")
    ext = sanitize_extension(file.filename or "avatar.png")
    generated = f"tenant-{actor.tenant_id}-user-{actor.id}{ext}"
    path = safe_join_uploads(settings.upload_dir, generated)
    path.write_bytes(content)
    return UploadResult(name=generated, size=len(content), content_type=file.content_type or "image/png")


@router.get("/download-safe/{name}")
def download_attachment_safe(name: str, actor: Actor = Depends(get_current_actor_verified)):
    path = safe_join_uploads(settings.upload_dir, name)
    if not path.exists():
        raise HTTPException(status_code=404, detail="not found")
    return FileResponse(path)


@router.post("/legacy-import")
async def legacy_import(file: UploadFile = File(...), actor: Actor = Depends(get_current_actor_verified)):
    content = await file.read()
    filename = file.filename or "import.dat"
    ext = os.path.splitext(filename)[1].lower()
    if ext not in {".csv", ".json", ".txt", ".html"}:
        raise HTTPException(status_code=400, detail="unsupported extension")
    path = UPLOAD_DIR / filename
    path.write_bytes(content)
    return {"stored": str(path)}
