"""Pitch a Game in One Line — make.fun bounty entry.

Writes the one-line game pitch to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). No network, no secrets, no reads.
"""

import os

ENTRY = (
    "PAPER CUT: you are the cut on a librarian's finger, "
    "surfing page-turns and dodging bandages before the book "
    "slams shut on the last page."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
