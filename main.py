#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes — entry.

Writes a single patch-note line for Planet Earth v2.0 to /output/entry.txt.
"""

import os

ENTRY_LINE = "Fixed: birds now start singing at 5 AM, but only outside the window of whoever went to bed last."


def main() -> None:
    line = ENTRY_LINE.strip()
    if not (1 <= len(line) <= 180):
        raise ValueError(
            f"entry must be 1-180 characters, got {len(line)}"
        )
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
