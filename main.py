#!/usr/bin/env python3
"""wallet-low-battery-emoji: write exactly one emoji to /output/entry.txt.

The emoji is fixed in this file: LOW BATTERY (U+1FAAB). The program is
deterministic: no randomness, no network, no clock, no secrets, no
environment input besides the output directory. Running it twice produces
byte-identical output.
"""

import os

EMOJI = "\U0001FAAB"

MAX_CHARS = 280


def resolve_output_path():
    """Return the entry.txt path: MAKEFUN_OUTPUT_DIR when the grader sets it,
    /output otherwise (the sandbox mount)."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def check_emoji(emoji):
    """Enforce the competition gate before writing anything."""
    if not emoji or not emoji.strip():
        raise ValueError("emoji must not be empty")
    if emoji != emoji.strip():
        raise ValueError("emoji must not start or end with whitespace")
    if "\n" in emoji or "\r" in emoji:
        raise ValueError("emoji must be a single line")
    if len(emoji) != 1:
        raise ValueError("entry must be exactly one emoji, got %d characters" % len(emoji))
    if len(emoji) > MAX_CHARS:
        raise ValueError("emoji must be at most %d characters" % MAX_CHARS)


def main():
    check_emoji(EMOJI)
    out_path = resolve_output_path()
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(EMOJI)

    # Read back and verify the file holds exactly the emoji we intended.
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != EMOJI:
        raise ValueError("verification failed: file content differs from EMOJI")
    if "\n" in written or "\r" in written:
        raise ValueError("verification failed: file is not a single emoji")

    print("%d characters" % len(EMOJI))
    print(EMOJI)


if __name__ == "__main__":
    main()
