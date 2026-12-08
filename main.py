#!/usr/bin/env python3
"""Houseplant's one-line review of its caretaker.

The plant speaks as a long-suffering roommate and eyewitness: it has
outlasted the human's apartments, breakups and one repotting, and still
gets introduced to guests as if it were barely alive. One original line
goes to /output/entry.txt.
"""
import os

LINE = "Three apartments, two breakups, one repotting \u2014 and he still introduces me to guests as \u2018the plant that refuses to die.\u2019"

def validated_line(text):
    """Return the review line after enforcing the gate: 1-199 chars,
    not only whitespace, and a single line (no newline inside)."""
    line = text.strip()
    if not line:
        raise ValueError("line is empty or only whitespace")
    if len(line) > 199:
        raise ValueError(f"line is {len(line)} chars, over the 199 limit")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    return line

def main():
    line = validated_line(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)

if __name__ == "__main__":
    main()
