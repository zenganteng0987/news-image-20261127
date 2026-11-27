#!/usr/bin/env python3
"""Entry for make.fun news-image-20261127.

Copies the pre-drawn front page (entry.png, 1024x1024, under 1 MiB)
next to this file into the output directory, then verifies it.
Standard library only, no network, deterministic: the same bytes
come out on every run.
"""
import hashlib
import os
import shutil
import struct
import sys
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
MAX_BYTES = 1048576


def read_png_size(path):
    with open(path, "rb") as fh:
        head = fh.read(33)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG file")
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def check_png_whole(path):
    """Walk the PNG chunks and confirm every CRC matches."""
    with open(path, "rb") as fh:
        data = fh.read()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG file")
    pos = 8
    saw_iend = False
    while pos < len(data):
        if pos + 8 > len(data):
            raise ValueError("truncated PNG chunk header")
        length = struct.unpack(">I", data[pos:pos + 4])[0]
        ctype = data[pos + 4:pos + 8]
        end = pos + 8 + length + 4
        if end > len(data):
            raise ValueError("truncated PNG chunk body")
        stored_crc = struct.unpack(">I", data[pos + 8 + length:end])[0]
        real_crc = zlib.crc32(ctype + data[pos + 8:pos + 8 + length])
        if stored_crc != (real_crc & 0xFFFFFFFF):
            raise ValueError("bad CRC in chunk %r" % ctype)
        if ctype == b"IEND":
            saw_iend = True
            if end != len(data):
                raise ValueError("trailing bytes after IEND")
        pos = end
    if not saw_iend:
        raise ValueError("missing IEND chunk")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isdir(out_dir):
        out_dir = os.getcwd()
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE, dest)

    # The copy must be byte-identical to the shipped image.
    src_digest = hashlib.sha256(open(SOURCE, "rb").read()).hexdigest()
    dst_digest = hashlib.sha256(open(dest, "rb").read()).hexdigest()
    if src_digest != dst_digest:
        print("copy mismatch: source and output differ", file=sys.stderr)
        return 1

    size = os.path.getsize(dest)
    if size > MAX_BYTES:
        print("entry.png too large: %d bytes" % size, file=sys.stderr)
        return 1
    width, height = read_png_size(dest)
    if (width, height) != (1024, 1024):
        print("entry.png wrong size: %dx%d" % (width, height),
              file=sys.stderr)
        return 1
    check_png_whole(dest)
    print("entry.png: %dx%d, %d bytes, sha256 %s"
          % (width, height, size, dst_digest))
    return 0


if __name__ == "__main__":
    sys.exit(main())
