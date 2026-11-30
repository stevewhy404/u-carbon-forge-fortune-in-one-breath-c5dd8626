#!/usr/bin/env python3
"""Fortune in One Breath — one fortune-cookie line for a human living in 2026.

Writes the fortune to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output).
Stdlib only, deterministic: the same line on every run.

Craft note: the line turns on one contrast — the feed waits, a life does
not — and lands on the one-day-only turn, so the advice reads as a fortune
about attention, not about the phone in your hand.
"""

import os

FORTUNE = "Look up: the feed will wait, but your life will not \u2014 today only happens once."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(FORTUNE + "\n")


if __name__ == "__main__":
    main()
