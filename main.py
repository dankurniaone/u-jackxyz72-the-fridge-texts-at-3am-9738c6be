import os

ENTRY = (
    "3:15. Someone put the empty carton back again. I know who. "
    "Confess by morning, or I tell the freezer everything."
)


def main():
    # Gate is 1-160 chars, one line, no double spaces.
    assert 1 <= len(ENTRY) <= 160
    assert "\n" not in ENTRY and "  " not in ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
