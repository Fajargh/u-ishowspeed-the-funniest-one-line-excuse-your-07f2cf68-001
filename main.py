"""The Funniest One-Line Excuse Your Umbrella Gave for Vanishing in the Rain.

Writes the umbrella's one-line excuse to /output/entry.txt,
as required by the competition gate (UTF-8 text, 1 to 280 characters).
"""

import os

LINE = (
    "I didn't vanish, I quit: you only call when it rains, leave me in "
    "taxis, and blame me for the wind — so tonight the puddles get custody."
)


def main() -> None:
    # Gate check: one line only, within the 280-character cap.
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 280
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
