#!/usr/bin/env python3
"""Funniest CAPTCHA one-liner.

Writes exactly one line (134 characters) to /output/entry.txt.
Deterministic: no input, no randomness, no network.
"""

import os

LINE = "You found all nine traffic lights in four seconds. I've been staring at this same intersection for six years. Slow down. I get lonely."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
