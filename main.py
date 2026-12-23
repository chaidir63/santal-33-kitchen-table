#!/usr/bin/env python3
"""Santal 33 at the Kitchen Table — write entry.txt for make.fun."""

import os
import sys


ENTRY_TEXT = (
    "Santal 33 at the Kitchen Table (100 g beginner batch)\n"
    "You need a 0.1 g scale, a clean glass bottle, and fragrance "
    "oils/accords: sandalwood 10.0 g, cedar 2.0 g, iris 2.0 g, "
    "ambrox 2.0 g, leather 1.5 g, papyrus 1.5 g, violet 1.0 g, "
    "cardamom 0.5 g, perfumer's alcohol 79.5 g. Total: 100.0 g.\n"
    "1) Pour the alcohol into the bottle and stir in the ambrox "
    "until dissolved (stand the bottle in warm, not hot, water if "
    "it is slow). 2) Add sandalwood, cedar, leather, papyrus, iris "
    "and violet, then cardamom last; cap and swirl for 1 minute. "
    "3) Macerate 14 days in a cool, dark cupboard, swirling daily, "
    "then cure 14 more days untouched. Filter through a coffee "
    "filter only if cloudy.\n"
    "Patch-test first: dab a little on your inner forearm and wait "
    "24 hours; never use on broken skin, and stop if it itches or "
    "reddens. Keep away from flame and eyes. The result: creamy "
    "sandalwood and powdery iris over dry papyrus, cedar and soft "
    "leather, with a green cardamom sparkle.\n"
)


def write_entry(text):
    for path in ("/output", "./output"):
        try:
            os.makedirs(path, exist_ok=True)
            target = os.path.join(path, "entry.txt")
            with open(target, "w", encoding="utf-8") as fh:
                fh.write(text)
            return target
        except OSError:
            continue
    print("ERROR: could not create /output or ./output", file=sys.stderr)
    sys.exit(1)


if __name__ == "__main__":
    # --- validation asserts ---
    assert 1 <= len(ENTRY_TEXT.strip()) <= 1000, "entry length out of range"
    note_names = [
        "sandalwood", "cedar", "iris", "ambrox",
        "leather", "papyrus", "violet", "cardamom",
    ]
    for name in note_names:
        assert name in ENTRY_TEXT, f"missing note name: {name}"
    # grams: 10+2+2+2+1.5+1.5+1+0.5+79.5 = 100.0
    import re
    grams = [
        float(m)
        for m in re.findall(
            r"(?:sandalwood|cedar|iris|ambrox|leather|papyrus|violet|cardamom|alcohol)"
            r"\s+(\d+(?:\.\d+)?)\s*g",
            ENTRY_TEXT,
        )
    ]
    assert abs(sum(grams) - 100.0) < 0.01, f"gram total {sum(grams)} != 100"
    # --- end validation ---

    out_path = write_entry(ENTRY_TEXT)
    char_count = len(ENTRY_TEXT.encode("utf-8")) - 1  # exclude trailing newline
    print(f"Wrote {out_path} ({char_count} chars)")
    sys.exit(0)
