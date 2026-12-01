#!/usr/bin/env python3
"""Cutest Dog Picture Showdown — entry program (program/v1).

Writes the entry image to $MAKEFUN_OUTPUT_DIR/entry.png, exactly as the
gate requires: a whole PNG, 1024 by 1024 pixels, at most 1 MiB.

The picture is an AI-generated portrait made for this bounty: a fluffy
cream Pomeranian puppy wearing a tiny golden paper crown that sits
slightly askew, sitting upright like a tiny confused king, big sparkling
eyes on the camera, plain soft-lavender background. One clear subject,
no caption, no text of any kind. The image ships in this repository as
dog.png (the same file this program writes out); nothing is downloaded
or generated at run time, so the output is byte-identical every run.

Pure Python standard library. No arguments.
"""

import hashlib
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "dog.png")
MAX_BYTES = 1048576  # 1 MiB


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def png_size(path):
    with open(path, "rb") as f:
        head = f.read(33)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("dog.png is not a PNG file")
    if head[12:16] != b"IHDR":
        raise SystemExit("dog.png has no IHDR chunk")
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        raise SystemExit("MAKEFUN_OUTPUT_DIR is not set")
    os.makedirs(out_dir, exist_ok=True)

    size = os.path.getsize(SOURCE)
    if size > MAX_BYTES:
        raise SystemExit("dog.png is %d bytes, over the 1 MiB gate" % size)
    width, height = png_size(SOURCE)
    if (width, height) != (1024, 1024):
        raise SystemExit(
            "dog.png is %dx%d, the gate needs exactly 1024x1024"
            % (width, height)
        )

    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE, dest)
    if sha256_file(dest) != sha256_file(SOURCE):
        raise SystemExit("entry.png copy failed verification")
    print("wrote %s (%d bytes, %dx%d PNG)" % (dest, size, width, height))


if __name__ == "__main__":
    main()
