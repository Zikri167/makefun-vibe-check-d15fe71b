"""Vibe Check entry writer: emits one line naming a codebase's vibe."""

import os
import sys

ENTRY = (
    "Deploys ping Rina at 02:17 because migration 184_final_FINAL2 "
    "left tmp_2019_pricing holding card payments, so a 2021 "
    "experiment flag outranks the pricing team."
)


def validate(line):
    if not 1 <= len(line) <= 199:
        raise ValueError(f"entry length {len(line)} outside 1-199")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip() or "  " in line:
        raise ValueError("entry must not carry stray whitespace")
    if not line.endswith(".") or line.count(".") != 1:
        raise ValueError("entry must be exactly one sentence")
    return line


def _atomic_write(path, payload):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        fh.write(payload)
    os.replace(tmp, path)


def write_entry(line):
    payload = line + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        _atomic_write("/output/entry.txt", payload)
        return "/output/entry.txt"
    except OSError:
        local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        _atomic_write(local, payload)
        return local


def main():
    line = validate(ENTRY)
    path = write_entry(line)
    print(line)
    print(f"characters: {len(line)}")
    print(f"written: {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
