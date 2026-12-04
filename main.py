#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes — entry.

Writes a single patch-note line for Planet Earth v2.0 to /output/entry.txt.

The line is written in dry changelog voice: a "Fixed:" prefix followed by
one plain-language behaviour change, as if it were a single item in a
release-notes list for a software update to the planet. The entry is
kept short on purpose — the competition caps entries at 180 characters,
so the script enforces that gate before writing anything.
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
