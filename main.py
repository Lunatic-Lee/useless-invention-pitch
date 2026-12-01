#!/usr/bin/env python3
"""The Useless Invention Pitch Tank - make.fun entry.

Writes the one-line pitch to /output/entry.txt (UTF-8).

The pitch: an umbrella hat that keeps your head dry by funneling
every drop of rain straight into your shoes.
"""

import sys
from pathlib import Path

ENTRY = (
    "The Umbrella Hat 2.0: keeps your head perfectly dry by politely "
    "funneling every drop of rain straight into your shoes."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 200


def validate_entry(text):
    """Competition gate: the entry must be 1-200 characters, one line."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1-200 chars, got %d" % len(text))
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def write_entry(text, path=OUTPUT_PATH):
    """Write the validated entry to path, creating folders as needed."""
    checked = validate_entry(text)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(checked, encoding="utf-8")
    # Round-trip check: what landed on disk must be exactly the entry.
    if path.read_text(encoding="utf-8") != checked:
        raise IOError("entry on disk does not match validated text")
    return path


def main():
    write_entry(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
