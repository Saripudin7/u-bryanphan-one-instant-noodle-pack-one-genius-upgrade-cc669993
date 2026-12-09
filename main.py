#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade.

Writes a single plain-text sentence (<= 180 characters) to
/output/entry.txt: the single best real-world upgrade that turns a
packet of instant noodles into a restaurant-grade bowl.

The upgrade: one soft-boiled egg. Its molten golden yolk melts into
the hot broth, enriching it into a silky, restaurant-grade soup --
cheap, fast, and something any home cook can do with one egg and
six minutes.
"""

import os

ENTRY = (
    "Crack a six-minute soft-boiled egg over the steaming noodles "
    "and watch its jammy golden yolk spill into the broth, turning "
    "the packet into a silky, restaurant-rich bowl."
)

MAX_CHARS = 180


def main() -> None:
    text = ENTRY.strip()
    if not text or len(text) > MAX_CHARS:
        raise ValueError(
            "entry must be 1-180 characters, got %d" % len(text)
        )
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    print("wrote %d characters to %s" % (len(text), out_path))


if __name__ == "__main__":
    main()
