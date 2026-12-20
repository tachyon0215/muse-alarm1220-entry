"""Funniest One-Line Alarm Clock Review entry.

The review compresses a whole night with a bedside alarm clock into one
line: the bedside glow that stays on all night as if it were plotting,
the triumphant 6:30 shriek, and the nine-minute snooze that sells sleep
back in small instalments. Five stars, reluctantly.

Writes the one-line review (at most 140 characters) to /output/entry.txt.
"""

import os

ENTRY = (
    "Five stars: it glows all night like it's plotting, shrieks at 6:30 "
    "like it won, then sells my sleep back nine minutes at a time."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140 and ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
