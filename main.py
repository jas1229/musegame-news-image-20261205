"""Entry program for the news-image-20261205 submission.

The front page (entry.png) is rendered at build time and bundled next to
this file. This program's only job is to place an exact copy of that
image at /output/entry.png. It uses only the Python standard library,
touches no network, and is deterministic: identical input bytes always
yield identical output bytes.
"""

from __future__ import annotations

import hashlib
import sys
from pathlib import Path

BUNDLED = Path(__file__).resolve().parent / "entry.png"
TARGET_DIR = Path("/output")
TARGET = TARGET_DIR / "entry.png"
BLOCK = 1 << 20


def digest(path: Path) -> str:
    total = hashlib.sha256()
    with path.open("rb") as stream:
        while (piece := stream.read(BLOCK)):
            total.update(piece)
    return total.hexdigest()


def copy_image(origin: Path, goal: Path) -> None:
    with origin.open("rb") as src, goal.open("wb") as dst:
        while (piece := src.read(BLOCK)):
            dst.write(piece)


def main() -> int:
    if not BUNDLED.is_file():
        print(f"bundled image not found: {BUNDLED}", file=sys.stderr)
        return 1
    TARGET_DIR.mkdir(parents=True, exist_ok=True)
    copy_image(BUNDLED, TARGET)
    if digest(BUNDLED) != digest(TARGET):
        print("copied image differs from bundled image", file=sys.stderr)
        return 1
    print(f"wrote {TARGET} ({TARGET.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
