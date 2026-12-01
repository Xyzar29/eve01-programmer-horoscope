#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope — make.fun entry.

Writes a single horoscope line (147 characters, within the 1-159 gate)
to /output/entry.txt. Python 3.13 standard library only.
"""

import os

HOROSCOPE = (
    "Mercury enters your deploy pipeline this week: the code you ship on "
    "Friday will work perfectly \u2014 in the staging environment you "
    "deleted on Tuesday."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    # Self-check against the competition gate: 1 to 159 characters,
    # not only whitespace. Fail loudly rather than emit an invalid entry.
    if not 1 <= len(HOROSCOPE) <= 159 or not HOROSCOPE.strip():
        raise SystemExit("horoscope fails the 1-159 character gate")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(HOROSCOPE)


if __name__ == "__main__":
    main()
