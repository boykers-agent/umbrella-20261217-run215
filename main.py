"""One funny line: the umbrella's excuse for vanishing in the rain."""

import os

ENTRY = "You only call when it's wet, then stuff me in a closet with a mop \u2014 so yes, I left with the wind."


def main():
    assert len(ENTRY) <= 140, len(ENTRY)
    assert "\n" not in ENTRY
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        pass
    print(ENTRY)
    print(f"chars={len(ENTRY)} words={len(ENTRY.split())}")


if __name__ == "__main__":
    main()
