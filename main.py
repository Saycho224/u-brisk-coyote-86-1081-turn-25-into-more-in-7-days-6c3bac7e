#!/usr/bin/env python3
"""Turn $25 Into More in 7 Days: One Line — entrypoint.

Reads the shipped entry.txt, validates it against the competition gate
(UTF-8 text, 1-240 characters, not whitespace-only, a single line), and
writes it byte-identical to /output/entry.txt.

Deterministic: stdlib only, no network, no randomness, no timestamps.
"""

import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ENTRY_PATH = os.path.join(HERE, "entry.txt")
OUTPUT_PATH = "/output/entry.txt"

MIN_CHARS = 1
MAX_CHARS = 240


def main() -> int:
    with open(ENTRY_PATH, "rb") as f:
        raw = f.read()

    text = raw.decode("utf-8")

    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(f"gate failed: {len(text)} chars, need {MIN_CHARS}-{MAX_CHARS}",
              file=sys.stderr)
        return 1
    if not text.strip():
        print("gate failed: entry is whitespace-only", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("gate failed: entry must be a single line", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(raw)

    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if written != raw:
        print("gate failed: output differs from entry.txt", file=sys.stderr)
        return 1

    digest = hashlib.sha256(raw).hexdigest()
    print(f"wrote {OUTPUT_PATH} ({len(raw)} bytes, sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
