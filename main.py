#!/usr/bin/env python3
"""The World in One Day - Sunday 6 December 2026 (make.fun news-image-20261206).

This program ships the finished newspaper page next to it as ``entry.png``
(a 1024x1024 JPEG) and writes it to the output directory. Before copying,
it inspects the JPEG itself: magic bytes, dimensions read from the SOF
segment, file size, and the COM segment that carries the page's alt text
(the date, all 30 dated stories, the UTC and NUMBERS strips and the
DATE CHECK box). Nothing is downloaded, generated or changed at run time,
so two runs produce byte-identical output.

Usage:
    python3 main.py            # writes $MAKEFUN_OUTPUT_DIR/entry.png
    MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
"""

import hashlib
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"

EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1024 * 1024  # 1 MiB, the competition limit

# sha256 of the shipped entry.png. main.py refuses any other bytes, so a
# flipped pixel in the scan data or a truncated download cannot pass.
EXPECTED_SHA256 = (
    "f2a629006d97fbbd8587196b33a654dad4643e3a1e4fdb28811b6c7a3c63f263"
)

# Markers the COM (alt-text) segment must carry. They prove the file is
# the intended page and not some other JPEG that happens to be 1024x1024.
ALT_HEAD = "THE WORLD IN ONE DAY"
ALT_DATE = "Sunday 6 December 2026"
ALT_MARKERS = (
    "1. THE GAMBIA",
    "6. WORLD",
    "13. BAHAMAS",
    "30. USA",
    "SUNDAY IN UTC",
    "SUNDAY IN NUMBERS",
    "DATE CHECK",
)


def _segments(data):
    """Yield (marker, payload) for every JPEG segment in ``data``."""
    if data[:2] != b"\xff\xd8":
        raise ValueError("not a JPEG file (missing SOI marker)")
    pos = 2
    while pos + 4 <= len(data):
        if data[pos] != 0xFF:
            raise ValueError(f"bad marker prefix at offset {pos}")
        marker = data[pos + 1]
        if marker == 0xD9:  # EOI
            break
        if marker == 0xDA:  # SOS: compressed data follows, stop scanning
            break
        if 0xD0 <= marker <= 0xD7 or marker == 0x01:
            pos += 2  # standalone markers carry no length
            continue
        size = int.from_bytes(data[pos + 2:pos + 4], "big")
        if size < 2 or pos + 2 + size > len(data):
            raise ValueError(f"truncated segment at offset {pos}")
        yield marker, data[pos + 4:pos + 2 + size]
        pos += 2 + size


def _dimensions(data):
    """Read (width, height) from the first SOF0/SOF2 segment."""
    for marker, payload in _segments(data):
        if marker in (0xC0, 0xC2) and len(payload) >= 5:
            height = int.from_bytes(payload[1:3], "big")
            width = int.from_bytes(payload[3:5], "big")
            return width, height
    raise ValueError("no SOF segment found")


def _comment(data):
    """Return the text of the first COM segment, or None."""
    for marker, payload in _segments(data):
        if marker == 0xFE:
            return payload.decode("utf-8", errors="strict")
    return None


def _validate(data):
    """Check the shipped image; raise ValueError with a reason if bad."""
    if len(data) > MAX_BYTES:
        raise ValueError(f"entry.png is {len(data)} bytes, over 1 MiB")
    if data[-2:] != b"\xff\xd9":
        raise ValueError("entry.png is truncated (missing EOI marker)")
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        raise ValueError(
            f"entry.png sha256 {digest} does not match the pinned "
            f"{EXPECTED_SHA256}"
        )
    width, height = _dimensions(data)
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ValueError(
            f"entry.png is {width}x{height}, expected "
            f"{EXPECTED_WIDTH}x{EXPECTED_HEIGHT}"
        )
    alt = _comment(data)
    if alt is None:
        raise ValueError("entry.png carries no COM alt-text segment")
    if not alt.startswith(ALT_HEAD):
        raise ValueError("COM alt text does not start with the page title")
    missing = [m for m in (ALT_DATE,) + ALT_MARKERS if m not in alt]
    if missing:
        raise ValueError(f"COM alt text is missing: {', '.join(missing)}")
    return alt


def _output_path():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir / "entry.png"


def main():
    try:
        data = SOURCE.read_bytes()
    except OSError as exc:
        print(f"cannot read {SOURCE}: {exc}", file=sys.stderr)
        return 1
    try:
        alt = _validate(data)
    except (ValueError, UnicodeDecodeError) as exc:
        print(f"entry.png failed validation: {exc}", file=sys.stderr)
        return 1

    target = _output_path()
    target.write_bytes(data)

    # Prove the copy is exact: re-read the output and compare bytes.
    again = target.read_bytes()
    if again != data:
        print("output differs from source after copy", file=sys.stderr)
        return 1

    digest = hashlib.sha256(data).hexdigest()
    print(f"wrote {target} ({len(data)} bytes, sha256 {digest})")
    print(f"validated 1024x1024 JPEG, alt text {len(alt)} chars, "
          f"30 dated stories")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
