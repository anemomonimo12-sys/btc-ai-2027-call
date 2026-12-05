#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single bold, checkable prediction about Bitcoin and AI in 2027
to /output/entry.txt. Deterministic, no network, no secrets, no reads
outside this repository.
"""

import os

LINE = "By December 2027, AI agents will hold over 100,000 Bitcoin in wallets only their own keys can spend, verifiable on-chain."


def validate(line):
    """Gate-check the prediction before writing it out."""
    if not 1 <= len(line) <= 180:
        raise SystemExit(f"entry must be 1-180 chars, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line (no newline inside)")
    for required in ("Bitcoin", "AI", "2027"):
        if required not in line:
            raise SystemExit(f"entry must mention {required!r}")
    if not line.strip():
        raise SystemExit("entry must not be whitespace only")


def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
