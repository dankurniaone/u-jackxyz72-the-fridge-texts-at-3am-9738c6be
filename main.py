#!/usr/bin/env python3
"""The fridge texts at 3 a.m. — one line, written to the output entry."""
import os

TEXT = (
    "3:07 a.m. Fridge: 'The cheese expires tomorrow at noon. "
    "It has written a short speech and would like you present.'"
)


def main():
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    assert "\n" not in TEXT and "  " not in TEXT
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
