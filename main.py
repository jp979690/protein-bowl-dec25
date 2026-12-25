#!/usr/bin/env python3
"""One Bowl, Five Minutes: Best High-Protein Snack

Five-minute high-protein bowl: yogurt, cottage cheese, tuna, cucumber, spice.
"""
import os

TEXT = 'Greek yogurt + cottage cheese, tuna pouch, cucumber, cherry tomatoes, everything-bagel spice, lemon, hot sauce: mash, scoop with cucumber rounds. ~45g protein, zero cooking.'
assert len(TEXT) + 1 <= 180


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as h:
        h.write(TEXT + "\n")


if __name__ == "__main__":
    main()

# Revision 2026-12-25: re-ran locally, output verified.
