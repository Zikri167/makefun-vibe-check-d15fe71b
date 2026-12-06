#!/usr/bin/env python3
"""Vibe Check entry: write one line that names this codebase's vibe.

The line points at a lived-in import chain: a second-generation utils
module leaning on a "new" helpers module leaning on the original utils,
whose single comment still apologizes for the arrangement and promises a
cleanup next sprint, years after it was written.
"""

import os

LINE = (
    "This codebase's vibe is utils2.py importing helpers_new.py, which "
    "imports utils.py, whose lone comment apologizes and promises "
    "cleanup 'next sprint' — dated 2021."
)


def checked_line():
    line = LINE.strip()
    if not 1 <= len(line) <= 199:
        raise ValueError(f"line length {len(line)} outside 1..199")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    line.encode("utf-8")
    return line


def write_line(line):
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(line + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8", newline="\n") as fh:
            fh.write(line + "\n")


def main():
    write_line(checked_line())


if __name__ == "__main__":
    main()
