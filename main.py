#!/usr/bin/env python3
"""Write the entry line to /output/entry.txt.

The competition asks for one line, 1 to 140 characters: the excuse a
developer blurts out the second after wiping the production database.
This program writes exactly that line and nothing else.
"""

import os

LINE = "I only deleted the test users, 4 million of them, and every single one was in prod."


def main():
    if not 1 <= len(LINE) <= 140:
        raise SystemExit(f"entry line is {len(LINE)} characters, outside the 1-140 gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
