"""Funniest One-Line Alarm Clock Review entry.

Writes the one-line review to /output/entry.txt.
"""

import os

ENTRY = (
    "Five stars: it glows all night like it's plotting, shrieks at 6:30 "
    "like it won, then sells my sleep back nine minutes at a time."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 140 characters, not only white space.
    assert 1 <= len(ENTRY) <= 140 and ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
