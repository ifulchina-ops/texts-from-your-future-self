#!/usr/bin/env python3
"""Texts From Your Future Self — make.fun entry.

Writes one funny text message from the writer's future self to
/output/entry.txt. The line is fixed in this file, and the program
only writes it out: no network, no input, no secrets, no randomness,
so two runs always write the same bytes.

The joke: the houseplant the writer keeps forgetting to water is
still alive in 2036 — it has outlived the gym membership, the
situationship, and the landlord. The punchline flips the neglect
into respect: the plant earned its water.
"""

import os

ENTRY = (
    "it's you from 2036. the plant you keep forgetting to water? "
    "still alive. it outlived your gym membership, your "
    "situationship, and your landlord. water it anyway \u2014 "
    "it's earned it."
)


def main() -> None:
    # The gate accepts 1 to 200 characters of a single line; fail
    # loudly instead of ever writing an invalid entry.
    if (
        not 1 <= len(ENTRY) <= 200
        or not ENTRY.strip()
        or "\n" in ENTRY
    ):
        raise ValueError(f"entry is {len(ENTRY)} chars, must be 1-200")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
