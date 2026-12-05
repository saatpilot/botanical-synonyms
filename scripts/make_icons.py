#!/usr/bin/env python3
"""Draw a simple green botanical placeholder icon at 16, 32, 48 and 128 px."""

import math
import struct
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "extension" / "icons"
GREEN = (31, 107, 69, 255)
DEEP = (20, 61, 43, 255)
CREAM = (244, 251, 246, 255)
SEED = (230, 192, 123, 255)


def write_png(path: Path, width: int, height: int, rgba: bytes) -> None:
    def chunk(tag: bytes, data: bytes) -> bytes:
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    raw = b"".join(b"\x00" + rgba[y * width * 4 : (y + 1) * width * 4] for y in range(height))
    ihdr = struct.pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0)
    png = b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b"")
    path.write_bytes(png)


def rounded(x: float, y: float, size: float, radius: float) -> bool:
    inset = radius
    if inset <= x <= size - inset and 0 <= y <= size:
        return True
    if 0 <= y <= size - inset and 0 <= x <= size:
        return True
    corners = (
        (inset, inset),
        (size - inset, inset),
        (inset, size - inset),
        (size - inset, size - inset),
    )
    return any((x - cx) ** 2 + (y - cy) ** 2 <= radius**2 for cx, cy in corners)


def leaf(x: float, y: float, size: float) -> bool:
    cx, cy = size * 0.54, size * 0.50
    dx, dy = x - cx, y - cy
    angle = -0.85
    cos, sin = math.cos(angle), math.sin(angle)
    rx = dx * cos - dy * sin
    ry = dx * sin + dy * cos
    return (rx / (size * 0.20)) ** 2 + (ry / (size * 0.36)) ** 2 <= 1


def render(size: int) -> bytes:
    pixels = bytearray(size * size * 4)
    radius = size * 0.22
    for y in range(size):
        for x in range(size):
            if not rounded(x + 0.5, y + 0.5, size, radius):
                continue
            color = GREEN
            if leaf(x + 0.5, y + 0.5, size):
                color = CREAM
                # Midrib: a thin darker line through the leaf.
                cx, cy = size * 0.54, size * 0.50
                dx, dy = (x + 0.5) - cx, (y + 0.5) - cy
                angle = -0.85
                cos, sin = math.cos(angle), math.sin(angle)
                rx = dx * cos - dy * sin
                if abs(rx) <= max(0.7, size * 0.025) and abs(dx * sin + dy * cos) < size * 0.32:
                    color = DEEP
            # A seed near the lower right of the tile.
            sx, sy = size * 0.72, size * 0.74
            if (x + 0.5 - sx) ** 2 + (y + 0.5 - sy) ** 2 <= (size * 0.055) ** 2:
                color = SEED
            offset = (y * size + x) * 4
            pixels[offset : offset + 4] = bytes(color)
    return bytes(pixels)


def downsample(src: bytes, src_size: int, dst_size: int) -> bytes:
    scale = src_size // dst_size
    out = bytearray(dst_size * dst_size * 4)
    for y in range(dst_size):
        for x in range(dst_size):
            bins = [0, 0, 0, 0]
            count = 0
            for yy in range(y * scale, (y + 1) * scale):
                for xx in range(x * scale, (x + 1) * scale):
                    offset = (yy * src_size + xx) * 4
                    for channel in range(4):
                        bins[channel] += src[offset + channel]
                    count += 1
            offset = (y * dst_size + x) * 4
            out[offset : offset + 4] = bytes(value // count for value in bins)
    return bytes(out)


def main() -> None:
    ROOT.mkdir(parents=True, exist_ok=True)
    master = render(128)
    write_png(ROOT / "icon128.png", 128, 128, master)
    for size in (48, 32, 16):
        write_png(ROOT / f"icon{size}.png", size, size, downsample(master, 128, size))


if __name__ == "__main__":
    main()
