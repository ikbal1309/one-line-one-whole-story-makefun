#!/usr/bin/env python3
"""One Line, One Whole Story — make.fun entry.

Writes a single line holding a complete tiny story to /output/entry.txt:
a couple who stayed together seven years for the dog, the afternoon they bury
her, and the quiet gesture that shows neither of them is leaving.
"""
import os

STORY = (
    "We stayed together seven years for the dog; the afternoon we buried her under "
    "the plum tree, he rinsed the dirt off both our hands with the garden hose and "
    "asked what I wanted for dinner."
)


def main() -> None:
    text = STORY.strip()
    assert 1 <= len(text) <= 240, f"entry must be 1-240 chars, got {len(text)}"
    assert text.strip() == text and "\n" not in text and "\r" not in text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
