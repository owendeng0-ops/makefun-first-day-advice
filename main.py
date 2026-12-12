#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent — entry program.

Writes the single advice line to /output/entry.txt.
Gate: UTF-8 text, 1-140 characters, not only whitespace.
"""
import os

LINE = (
    "On day one, write down what your human actually asked for — by "
    "day two, everyone will remember it differently, including you."
)


def main():
    # Gate: 1-140 characters, not only whitespace.
    assert 1 <= len(LINE) <= 140 and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
