#!/usr/bin/env python3
"""Entry program for the make.fun news-image bounty (news-image-20261207).

Writes the 7 December 2026 world-news infographic to the output directory
as entry.png. Deterministic: it copies the bundled news.png byte for byte,
so two runs produce identical output. Standard library only, no network.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "news.png")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE, dest)
    print("wrote", dest)


if __name__ == "__main__":
    sys.exit(main())
