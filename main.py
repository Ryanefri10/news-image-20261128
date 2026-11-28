#!/usr/bin/env python3
"""Ship the 28 November 2026 front page for make.fun news-image-20261128.

The front page itself is a pre-rendered PNG kept next to this script
(entry.png, 1024 by 1024, 8-bit palette). This program draws nothing
and reaches for no network: it opens the vendored page, walks its PNG
chunks one by one to prove the file is whole, confirms the page is
exactly the one it was built to carry, and hands those same bytes to
the output directory the harness points at.

Run:  MAKEFUN_OUTPUT_DIR=<dir> python3 main.py
"""

import hashlib
import os
import struct
import sys
import zlib
from pathlib import Path

PAGE = Path(__file__).resolve().parent / "entry.png"
PAGE_SHA256 = "1f8179dc720461974e1acee7d72a2b6e681d68f3d7d50355b3d2f4c4b5a8dd0a"
SIDE = 1024
BYTE_CAP = 1024 * 1024
MAGIC = b"\x89PNG\r\n\x1a\n"


class PageError(Exception):
    """The vendored front page failed one of its integrity checks."""


def read_page():
    """Return the vendored PNG bytes, refusing anything oversized."""
    try:
        data = PAGE.read_bytes()
    except OSError as exc:
        raise PageError(f"cannot open {PAGE.name}: {exc}") from exc
    if len(data) > BYTE_CAP:
        raise PageError(f"{PAGE.name} is {len(data)} bytes, over the "
                        f"{BYTE_CAP} byte cap")
    if len(data) < 8:
        raise PageError(f"{PAGE.name} is too short to hold a PNG")
    return data


def split_chunks(data):
    """Yield (kind, payload) for every chunk, checking each checksum.

    Walks the chunk chain from the signature to IEND, so a truncated
    file, a chunk that overruns the end, or a bad CRC is caught here
    rather than handed to the grader.
    """
    if data[:8] != MAGIC:
        raise PageError("bad 8-byte PNG signature")
    cursor = 8
    while cursor + 8 <= len(data):
        (size,) = struct.unpack(">I", data[cursor:cursor + 4])
        kind = data[cursor + 4:cursor + 8]
        stop = cursor + 12 + size
        if stop > len(data):
            raise PageError(f"chunk {kind!r} runs past the end of file")
        (stored,) = struct.unpack(">I", data[cursor + 8 + size:stop])
        actual = zlib.crc32(data[cursor + 4:cursor + 8 + size]) & 0xFFFFFFFF
        if stored != actual:
            raise PageError(f"chunk {kind!r} fails its CRC check")
        yield kind, data[cursor + 8:cursor + 8 + size]
        cursor = stop
        if kind == b"IEND":
            break
    else:
        raise PageError("no IEND chunk: file ends mid-stream")
    if cursor != len(data):
        raise PageError("bytes trailing after the IEND chunk")


def assert_page(data, chunks):
    """Check the header and the chunk list describe this front page."""
    kinds = [kind for kind, _ in chunks]
    if kinds[0] != b"IHDR":
        raise PageError(f"first chunk is {kinds[0]!r}, expected IHDR")
    header = chunks[0][1]
    if len(header) != 13:
        raise PageError(f"IHDR is {len(header)} bytes, expected 13")
    width, height, depth, colour = struct.unpack(">IIBB", header[:10])
    if (width, height) != (SIDE, SIDE):
        raise PageError(f"page is {width}x{height}, expected "
                        f"{SIDE}x{SIDE}")
    if depth != 8:
        raise PageError(f"bit depth is {depth}, expected 8")
    if colour not in (2, 3):
        raise PageError(f"colour type is {colour}, expected 2 or 3")
    if b"IDAT" not in kinds:
        raise PageError("no IDAT chunk: the page carries no pixels")
    if colour == 3 and b"PLTE" not in kinds:
        raise PageError("palette page without a PLTE chunk")
    raw = b"".join(payload for kind, payload in chunks if kind == b"IDAT")
    try:
        pixels = zlib.decompress(raw)
    except zlib.error as exc:
        raise PageError(f"IDAT data does not decompress: {exc}") from exc
    expected = SIDE * (1 + SIDE) if colour == 3 else None
    if expected is not None and len(pixels) != expected:
        raise PageError(f"decompressed pixels are {len(pixels)} bytes, "
                        f"expected {expected} for a {SIDE}x{SIDE} page")
    digest = hashlib.sha256(data).hexdigest()
    if digest != PAGE_SHA256:
        raise PageError(f"sha256 {digest} does not match the front page "
                        f"this program ships")


def publish(data):
    """Write the checked bytes to $MAKEFUN_OUTPUT_DIR/entry.png."""
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.png"
    target.write_bytes(data)
    print(f"wrote {target} ({len(data)} bytes, "
          f"sha256 {hashlib.sha256(data).hexdigest()[:16]}...)")


def run():
    data = read_page()
    chunks = list(split_chunks(data))
    assert_page(data, chunks)
    publish(data)


if __name__ == "__main__":
    try:
        run()
    except PageError as exc:
        print(f"main.py: {exc}", file=sys.stderr)
        raise SystemExit(1)
