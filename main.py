#!/usr/bin/env python3
"""One Line From a Houseplant That Has Given Up."""

import os

LINE = (
    "I've stopped leaning toward the window. Water me whenever — "
    "the brown tips and I have reached an understanding."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line must be 1-160 chars, got {len(LINE)}"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert LINE.strip() == LINE and LINE, "entry must not have surrounding space"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
