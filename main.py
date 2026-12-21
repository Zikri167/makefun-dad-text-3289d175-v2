#!/usr/bin/env python3
"""Write one dad-text reply to /output/entry.txt (fallback: ./entry.txt)."""
import os

ENTRY = "Password is your birthday backwards. Yes I know. No, I'm not changing it."


def main():
    # Guard the competition limit so a future edit can never ship an
    # over-long or multi-line entry by accident.
    assert 1 <= len(ENTRY) <= 160 and "\n" not in ENTRY
    try:
        os.makedirs("/output", exist_ok=True)
        out_dir = "/output"
    except OSError:
        out_dir = "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
