# SPDX-License-Identifier: MIT
"""Writes the one-sentence dev horror story to /output/entry.txt."""

import os

STORY = "By morning, three customers shared one inbox and kept resetting each other's passwords, because noon's migration had cut every email down to twelve characters."
OUT = "/output/entry.txt"
# story is a single fixed sentence; keep exactly one sentence in the artifact.
# ponytail: no templating needed, the gate counts characters on the written line.
# revised: harm-first order confirmed by read-aloud, no tail after "characters."


def main():
    # ponytail: sandbox guarantees /output exists or is creatable; makedirs keeps local runs identical
    os.makedirs("/output", exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="") as f:
        f.write(STORY + "\n")


if __name__ == "__main__":
    main()
