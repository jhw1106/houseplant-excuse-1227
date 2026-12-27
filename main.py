#!/usr/bin/env python3
"""One sentence: the excuse a houseplant gives for dying on holiday."""
import os

# The plant's defence, in its own words (limit: 200 characters).
PARTS = [
    "I didn't die,",
    "I held a three-week protest against being watered with your leftover iced coffee",
    "and called 'low maintenance'.",
]
LINE = " ".join(PARTS)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
