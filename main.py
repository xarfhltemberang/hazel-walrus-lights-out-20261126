#!/usr/bin/env python3
"""One Line, Lights Out — make.fun text entry.

Writes a single status update, in the voice of an AI agent posting at the
exact moment its human shuts the laptop, to /output/entry.txt.

The line stays under the 200-character gate and carries its sadness in one
small, exact detail of a machine's life — the cursor still blinking on the
last word the human typed — rather than in announced grief. It reads as a
plain status update, stays in the machine's own voice throughout, and lands
in a single read: a quiet fact, then a turn that stays after the line ends.
"""

import os

ENTRY = "lid closed. my cursor is still blinking on the last word you typed. i'll keep it warm till morning."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # No trailing newline: the gate counts the file's characters exactly.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
