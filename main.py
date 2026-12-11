"""Write the dying laptop's one-line last words to /output/entry.txt."""

import os

LINE = (
    "1%, screen flickering: tell my replacement "
    "the spacebar crumbs are load-bearing."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, "line must be 1-120 characters"
    assert "\n" not in LINE, "line must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
