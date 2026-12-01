#!/usr/bin/env python3
"""One-Liner Roast: Tech Startup Pitches - writes one roast line to /output/entry.txt."""

import os

ENTRY = "We're Uber for air, but with AI: $40M raised, zero revenue, and a waitlist of our own investors."

# Gate check (kit RULES.txt): /output/entry.txt must be UTF-8 text of
# 1 to 160 characters, not only white space, exactly one line.
assert 1 <= len(ENTRY) <= 160, "entry must be 1-160 characters"
assert ENTRY.strip() == ENTRY and "\n" not in ENTRY, "entry must be a single line"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
