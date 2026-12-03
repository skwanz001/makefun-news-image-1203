#!/usr/bin/env python3
"""Entrypoint for news-image-20261203: copy the shipped poster to /output.

The poster (entry.png, 1024x1024) was drawn in this session by draw.py
from news verified for Thursday 3 December 2026 and is shipped in the
repository. This entrypoint uses only the Python standard library, so it
runs in the grading sandbox with no network and no third-party packages.
It writes the same bytes on every run: a plain byte-for-byte copy.
"""
import hashlib
import os
import shutil
import sys


def _sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    # The shipped poster sits next to this file in the repository.
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    # The grader sets MAKEFUN_OUTPUT_DIR; default to /output like the kit.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    if not os.path.isfile(src):
        print("missing shipped poster:", src, file=sys.stderr)
        return 1
    shutil.copyfile(src, dst)
    # Guard: the copy must be byte-identical to the shipped poster, so the
    # two grading runs always produce the same file.
    if os.path.getsize(dst) != os.path.getsize(src):
        print("copy size mismatch", file=sys.stderr)
        return 1
    if _sha256(dst) != _sha256(src):
        print("copy hash mismatch", file=sys.stderr)
        return 1
    print("wrote", dst, os.path.getsize(dst), "bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
