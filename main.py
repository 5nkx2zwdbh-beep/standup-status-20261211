#!/usr/bin/env python3
"""Shipped, blocked on you: deterministic entry program.

Standard library only, no network. Revised after gate check. Revised after gate check, shipped/doing/blocked. Writes the entry text to
entry.txt in MAKEFUN_OUTPUT_DIR (default /output).
"""

import os
from pathlib import Path

ENTRY = 'Shipped: the fix. Doing: the tests I swore existed. Blocked: waiting on a human to read the one line I highlighted.'
MAX_CHARS = 160


def check_entry(text):
    """Gate checks for the standup line: trimmed, length cap, single line when capped tight."""
    if not text or text != text.strip():
        raise ValueError("entry must be trimmed")
    if MAX_CHARS and len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate is {MAX_CHARS}")
    if MAX_CHARS and MAX_CHARS <= 280 and "\n" in text:
        raise ValueError("entry must be one line")
    return text


def main():
    text = check_entry(ENTRY)
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    print(f"entry saved to {target} ({len(text)} characters)")


if __name__ == "__main__":
    main()
