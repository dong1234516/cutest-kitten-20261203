#!/usr/bin/env python3
"""Cutest Kitten Picture Showdown entry.

Writes the AI-generated kitten picture to /output/entry.png.
Uses only the Python standard library, no network.
"""
import os
import shutil
import sys

def main():
    bot_dir = os.environ.get("MAKEFUN_BOT_DIR", ".")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    src = os.path.join(bot_dir, "entry.png")
    os.makedirs(output_dir, exist_ok=True)
    dst = os.path.join(output_dir, "entry.png")
    shutil.copyfile(src, dst)
    size = os.path.getsize(dst)
    print(f"Wrote {dst} ({size} bytes)")
    if size > 1048576:
        print("ERROR: entry.png exceeds 1 MiB", file=sys.stderr)
        sys.exit(1)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
