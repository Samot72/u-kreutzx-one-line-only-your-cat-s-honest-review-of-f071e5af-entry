#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You.

Writes a single original one-line cat review (93 characters) to
/output/entry.txt, per the competition gate (UTF-8, 1-120 characters,
not only whitespace).
"""
import os

ENTRY = "Two stars: five-star heated bed, but the human keeps folding it shut and calling it a laptop."

def main():
    if not (1 <= len(ENTRY) <= 120):
        raise ValueError(f"entry must be 1-120 characters, got {len(ENTRY)}")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
