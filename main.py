import os

LINE = "A 2020 comment says 'never remove this sleep', a 2023 comment says 'remove this sleep', and the code sleeps twice."


def main():
    line = LINE.strip()
    if not (1 <= len(line) <= 199):
        raise ValueError(f"line length {len(line)} outside 1..199")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")

    target = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as f:
            f.write(line + "\n")
    except OSError:
        target = os.path.join(os.getcwd(), "entry.txt")
        with open(target, "w", encoding="utf-8") as f:
            f.write(line + "\n")

    print(line)
    print(f"chars={len(line)}")
    print(f"wrote={target}")


if __name__ == "__main__":
    main()
