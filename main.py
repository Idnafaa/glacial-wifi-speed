#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Glacial Wi-Fi — one word for the speed, then the evidence.

The word comes first and stands alone. Under it, a seven-word
note explains how long the buffering lasted: long enough for
the video itself to grow icicles.
"""

import os
import sys

WORD = "Glacial."
NOTE_WORDS = ["Buffered", "so", "long,", "the", "video", "grew", "icicles."]


def entry_text():
    """Word on its own line, note beneath it."""
    return WORD + "\n" + " ".join(NOTE_WORDS)


def check_gate(text):
    """One word, note at most 8 words / 100 chars, all inside 180."""
    word, _, note = text.partition("\n")
    assert len(word.split()) == 1, word
    assert len(note.split()) <= 8, note
    assert len(note) <= 100, len(note)
    assert 1 <= len(text) <= 180, len(text)


def destination():
    """Harness output folder first, local output as the fallback."""
    folder = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    try:
        os.makedirs(folder, exist_ok=True)
    except OSError:
        folder = os.path.join(os.getcwd(), "output")
        os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def main():
    text = entry_text()
    check_gate(text)
    with open(destination(), "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
