"""Wrap a reviewed flattened PNG in a new raster-only PDF. No OCR or source text."""

import argparse
import hashlib
from pathlib import Path

from PIL import Image


def wrap(source: Path, target: Path) -> str:
    if target.suffix.lower() != ".pdf":
        raise ValueError("Choose a new .pdf output")
    with Image.open(source) as image:
        if (
            image.format != "PNG"
            or image.mode != "RGB"
            or getattr(image, "n_frames", 1) != 1
            or "transparency" in image.info
        ):
            raise ValueError("Use a single flattened RGB PNG after visual review")
        page = Image.frombytes("RGB", image.size, image.tobytes())
    with target.open("xb") as stream:
        page.save(stream, format="PDF", title="Reviewed image", resolution=144.0, quality=98)
    return hashlib.sha256(target.read_bytes()).hexdigest()


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("png", type=Path)
    cli.add_argument("pdf", type=Path)
    args = cli.parse_args()
    print(wrap(args.png, args.pdf))
