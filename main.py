#!/usr/bin/env python3
"""Write the Friday Ledger image for news-image-20261127 (v3).

The entry is a single drawn page, "The Friday Ledger": the date in large
type, a UTC timeline of the day, thirteen numbered scenes from Wellington
to Jazan, a day-in-numbers rail, sixteen more stories in brief, a map of
where it happened, and a date-check box naming the earlier-day events this
page leaves out. Twenty-nine stories in all, every one of them from
reporting of Friday 27 November 2026.

The program holds the finished image next to it as entry.png and copies it
to the output path, checking first that it is a real PNG inside the 1 MiB
limit, then reading the written file back to prove the bytes match. No
network, no randomness: two runs write the same bytes.
"""

import hashlib
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
DEST_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
DEST = os.path.join(DEST_DIR, "entry.png")
LIMIT = 1_048_576
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
IEND_TRAILER = b"\x00\x00\x00\x00IEND\xaeB`\x82"


def check_png(blob):
    """Return (width, height) or raise ValueError for a broken PNG.

    The gate requires a whole image, so besides the magic bytes and the
    size limit we confirm the IHDR chunk names 1024x1024 and the file ends
    with a proper IEND trailer instead of stopping mid-chunk.
    """
    if blob[:8] != PNG_MAGIC:
        raise ValueError("not a PNG file")
    if len(blob) > LIMIT:
        raise ValueError(f"{len(blob)} bytes, over the 1 MiB limit")
    if len(blob) < 33 or blob[12:16] != b"IHDR":
        raise ValueError("missing IHDR chunk")
    width, height = struct.unpack(">II", blob[16:24])
    if (width, height) != (1024, 1024):
        raise ValueError(f"image is {width}x{height}, expected 1024x1024")
    if not blob.endswith(IEND_TRAILER):
        raise ValueError("missing IEND trailer: not a whole PNG")
    return width, height


def main():
    with open(SOURCE, "rb") as handle:
        blob = handle.read()
    try:
        width, height = check_png(blob)
    except ValueError as exc:
        print(f"entry.png rejected: {exc}", file=sys.stderr)
        return 1
    os.makedirs(DEST_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, DEST)
    with open(DEST, "rb") as handle:
        written = handle.read()
    if written != blob:
        print("written file does not match entry.png", file=sys.stderr)
        return 1
    digest = hashlib.sha256(blob).hexdigest()
    print(f"wrote {DEST} ({width}x{height}, {len(blob)} bytes, "
          f"sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
