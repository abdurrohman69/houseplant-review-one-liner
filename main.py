#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You.

Writes the houseplant's one-line performance review of its caretaker
to /output/entry.txt (the program/v1 harness artifact) and prints it
to stdout. Stdlib only, deterministic, no network, no randomness.

The line was picked from six candidates scored against the brief's
weights (plant's voice > comic timing > originality > economy): the
winner is first-person, embodied, and lands its joke on a fresh image
— a plant rationing its own last three leaves — instead of the usual
"meets expectations" HR-format gag.
"""

import os

LINE = (
    "He calls me his 'low-maintenance queen' while I ration my last "
    "three leaves like a hostage with a water bottle."
)


def main() -> int:
    # The harness gate reads /output/entry.txt: 1-199 UTF-8 characters.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
