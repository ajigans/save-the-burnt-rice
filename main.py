"""Burnt rice rescue: writes three steps to /output/entry.txt."""

import os

LINE = ("1. Scoop only the top two-thirds into a clean bowl; never scrape the bottom. "
        "2. Lay a damp towel over it for 5 minutes to trap the smoke. "
        "3. Fluff with a fork, add a pinch of salt, and serve.")


def main():
    line = LINE.strip()
    assert "\n" not in line, "the entry must be exactly one line"
    assert 1 <= len(line) <= 280, "the entry must fit the 280-character cap"
    assert line.startswith("1.") and " 2." in line and " 3." in line, "exactly three steps"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
