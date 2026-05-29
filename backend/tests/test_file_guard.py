from pathlib import Path
import pytest

from backend.app.utils.file_guard import safe_join_uploads, sanitize_extension


def test_sanitize_extension_defaults_to_png():
    assert sanitize_extension("avatar.svg") == ".png"


def test_safe_join_uploads_blocks_traversal(tmp_path):
    with pytest.raises(ValueError):
        safe_join_uploads(str(tmp_path), "../secret.txt")


def test_safe_join_uploads_allows_local(tmp_path):
    path = safe_join_uploads(str(tmp_path), "avatar.png")
    assert path == Path(tmp_path / "avatar.png").resolve()
