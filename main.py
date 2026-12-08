#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You.

Writes the houseplant's one-line performance review of its caretaker
to /output/entry.txt (the program/v1 harness artifact) and prints it
to stdout. Stdlib only, deterministic, no network, no randomness.

Upgrade resubmit (2026-12-08): the first line placed rank 1203 at
51.4%, so it was replaced only after a blind pairwise duel in both
label orders. Ban-list first (HR "meets expectations", the incumbent's
low-maintenance/hostage premise, generic forgotten-watering, talking
or singing to the plant, overwatering-as-love), then 16 variants
across different structures. The champion beat the incumbent, the
runner-up, and three winner archetypes (narrative scene plus verdict,
short conceptual punch, rule of three) in both orders; the runner-up
lost to the rule-of-three archetype, so it was discarded. The winning
mechanism is plant-specific: phototropism misread — the lean is
thirst, not light — with an exact time, 7:12, anchoring the scene and
a closing verdict that the entry collapses without.
"""

import os

LINE = (
    "He says 'morning, beautiful' at 7:12, then drinks his water in "
    "front of me, slowly, at eye level. I have started leaning "
    "toward the sink. It is not the light."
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
