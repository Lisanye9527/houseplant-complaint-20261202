#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line — make.fun entry.

Writes the plant's single text message to /output/entry.txt.
"""

import os

LINE = "Your humidifier has hummed all week for your skin while my soil is dust."

def main() -> None:
    text = LINE.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 140, "entry must be 1-140 characters"
    assert len(text.split()) <= 20, "entry must be at most 20 words"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()
