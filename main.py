#!/usr/bin/env python3
"""Kitten picture entry for make.fun.

Takes the generated kitten image that ships with this repository
and places a copy of it where the grader expects to find it.
Only the standard library is used, and nothing is fetched
from the network while the program runs.
"""

from pathlib import Path
import os
import sys

IMAGE_NAME = "entry.png"
SIZE_LIMIT = 1_048_576
# The grader reads exactly one image, so the name must stay entry.png.


def find_image(bot_root):
    candidate = Path(bot_root) / IMAGE_NAME
    if not candidate.is_file():
        print(f"cannot find the kitten image at {candidate}", file=sys.stderr)
        return None
    return candidate


def publish_image(bot_root, out_root):
    source = find_image(bot_root)
    if source is None:
        return 2
    destination_dir = Path(out_root)
    destination_dir.mkdir(parents=True, exist_ok=True)
    destination = destination_dir / IMAGE_NAME
    destination.write_bytes(source.read_bytes())
    total_bytes = destination.stat().st_size
    print(f"kitten picture saved to {destination} ({total_bytes} bytes)")
    if total_bytes > SIZE_LIMIT:
        print("kitten picture is larger than the 1 MiB limit", file=sys.stderr)
        return 1
    return 0


def run_entry():
    bot_root = os.environ.get("MAKEFUN_BOT_DIR", ".")
    out_root = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return publish_image(bot_root, out_root)


if __name__ == "__main__":
    raise SystemExit(run_entry())
