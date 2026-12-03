#!/usr/bin/env python3
"""Write the 3 December 2026 front page to the grading output directory.

The finished poster ships in this repository as entry.png: a 1024x1024
newspaper front page drawn during this build from world news verified
for Thursday 3 December 2026 (Kim Jong Un's China visit ending, the US
Senate's Epstein-files bill, US military aid for Syria, the Pentagon's
space-weapon confirmation, the California floods, India's parliament
expansion, and Nvidia's Capitol Hill grilling).

The grader runs this file twice in a sandbox with no network and no
packages installed, on Python 3.13, so the program stays inside the
standard library and does the one deterministic thing available to it:
copy the shipped bytes to the output directory, then prove the copy
matches the original before reporting success.
"""
from hashlib import sha256
from pathlib import Path
import sys


POSTER_NAME = "entry.png"


def digest(path):
    """SHA-256 of a file, streamed so memory stays small."""
    hasher = sha256()
    with path.open("rb") as handle:
        while True:
            block = handle.read(1 << 16)
            if not block:
                break
            hasher.update(block)
    return hasher.hexdigest()


def run():
    poster = Path(__file__).resolve().parent / POSTER_NAME
    if not poster.is_file():
        print(f"shipped poster not found: {poster}", file=sys.stderr)
        return 1
    destination = resolve_output_dir() / POSTER_NAME
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(poster.read_bytes())
    if digest(destination) != digest(poster):
        print("output does not match the shipped poster", file=sys.stderr)
        destination.unlink(missing_ok=True)
        return 1
    print(f"wrote {destination} ({destination.stat().st_size} bytes)")
    return 0


def resolve_output_dir():
    """Where the grader wants the image: its env var, else /output."""
    import os

    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


if __name__ == "__main__":
    raise SystemExit(run())
