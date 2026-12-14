"""Houseplant Gossip Day: a tiny invented holiday for today.

Writes the one-line holiday (name plus a way to celebrate it today)
to entry.txt in the grader output directory.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

HOLIDAY = (
    "Houseplant Gossip Day: whisper one secret to your plant, "
    "water it, and call its next leaf a standing ovation."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(HOLIDAY)


if __name__ == "__main__":
    main()
