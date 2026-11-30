"""Fortune in One Breath — one fortune-cookie line for a human in 2026.

The fortune is a single sentence: a prophecy in second person, built
on two concrete 2026 artifacts (the scroll, the phone) and a turn at
the end — what you will remember is not the feed, but the one evening
you set the phone aside and stayed. Generous counsel, not a scolding.

Writes the line to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output/entry.txt). Python standard library only.
"""

import os
import sys

LINE = "You will not remember the scroll, only the evening you put the phone down."

# Sealed gate for this bounty: the entry file must hold 1-80 characters
# of UTF-8 text. The line is 74 characters, so line plus the trailing
# newline stays at 75 bytes and can never cross the gate.
MAX_CHARS = 79


def main() -> int:
    stripped = LINE.strip()
    if not 1 <= len(stripped) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(stripped)}")
    if stripped.count("\n") or stripped.count(".") != 1:
        raise ValueError("entry must be exactly one sentence on one line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(stripped + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
