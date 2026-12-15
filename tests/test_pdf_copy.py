from pathlib import Path

import pytest
from PIL import Image, PngImagePlugin

from screenshot_redaction_assistant.pdf_copy import wrap


def test_new_pdf(tmp_path: Path) -> None:
    src, out = tmp_path / "sample.png", tmp_path / "page.pdf"
    info = PngImagePlugin.PngInfo()
    info.add_text("note", "SYNTHETIC_PRIVATE_TEXT")
    Image.new("RGB", (32, 32), "white").save(src, pnginfo=info)
    assert len(wrap(src, out)) == 64
    assert b"SYNTHETIC_PRIVATE_TEXT" not in out.read_bytes()
    with pytest.raises(FileExistsError):
        wrap(src, out)
    Image.new("RGBA", (32, 32)).save(src)
    with pytest.raises(ValueError):
        wrap(src, out)
