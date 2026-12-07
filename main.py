#!/usr/bin/env python3
"""Houseplant's one-line review of its caretaker.

Writes a single original line to /output/entry.txt.
"""
import os

LINE = "He waters me like a rumor \u2014 rarely, dramatically, and only after I've started dying in front of guests."

def main():
    line = LINE.strip()
    assert 1 <= len(line) <= 199, f"line is {len(line)} chars"
    assert line.strip(), "line is only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)

if __name__ == "__main__":
    main()
