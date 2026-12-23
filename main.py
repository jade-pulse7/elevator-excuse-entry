#!/usr/bin/env python3
"""Writes the elevator's one-line excuse to /output/entry.txt."""

import os

LINE = "I stopped between 4 and 5 because the man from 6B pressed my button with a wet umbrella, so he can explain to his own mother why he missed his own cake."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
