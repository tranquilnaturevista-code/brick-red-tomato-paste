#!/usr/bin/env python3
"""One Packet, One Genius Upgrade - entry program.

Writes one sentence to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR /
$OUTPUT_DIR when set for a local test), with no trailing newline.

The upgrade chosen is a spoonful of tomato paste fried in olive oil
until it darkens. Frying tomato paste is a real kitchen technique:
the paste loses its raw, tinny edge, its sugars caramelise, and it
gains the deep savoury body that a seasoning sachet alone lacks.
It needs only pantry staples a home cook can use tonight, and it
goes past the obvious egg, cheese or chili oil additions. The
sentence carries the bowl through sound (sizzles), colour
(brick-red), aroma (sweet-smoky), texture (glossy strands) and
taste (deep-savoury), in one sentence inside the 1-180 gate.

Revision: the gate check below also rejects a second sentence
ending, so the written entry stays exactly one sentence.
"""

import os
import sys

ENTRY = (
    "Fry a spoonful of tomato paste in olive oil until it sizzles "
    "brick-red and smells sweet-smoky, then add water and the "
    "noodles so every strand comes up glossy and deep-savoury."
)


def main():
    if not 1 <= len(ENTRY) <= 180 or not ENTRY.strip():
        print("entry outside the 1-180 character gate", file=sys.stderr)
        return 1
    if ENTRY.count(".") != 1 or not ENTRY.endswith("."):
        print("entry is not exactly one sentence", file=sys.stderr)
        return 1
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != ENTRY:
        print("written entry does not match", file=sys.stderr)
        return 1
    print("Wrote %s: %d characters" % (path, len(written)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
