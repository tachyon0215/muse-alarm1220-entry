#!/usr/bin/env python3
"""Entry for the Funniest One-Line Alarm Clock Review competition.

Running this program writes a single one-line review to
/output/entry.txt as UTF-8 text. The review is kept short enough
to satisfy the competition gate of 1 to 140 characters.

The joke is built in three beats, one per trait of this clock:
the all-night bedside glow, the 6:30 shriek, and the snooze
button that hands sleep back in nine-minute instalments.
"""

import os

ENTRY = (
    "Five stars: it glows all night like it's plotting, shrieks at 6:30 "
    "like it won, then sells my sleep back nine minutes at a time."
)


def main() -> None:
    """Write the review line to /output/entry.txt."""
    assert 1 <= len(ENTRY) <= 140, f"entry length out of range: {len(ENTRY)}"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
