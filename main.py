#!/usr/bin/env python3
"""The Microwave's Best Excuse.

Writes the winning one-liner to /output/entry.txt. Deterministic: the same
line every run, standard library only, no network, no secrets.
"""

import os

LINE = "Heating element offline, turntable employee of the month \u2014 I reward what shows up."


def main():
    assert 1 <= len(LINE) <= 280, "entry must be 1-280 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
