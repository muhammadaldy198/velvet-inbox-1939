# SPDX-License-Identifier: MIT
"""Self-check for the dev horror story gate and semantics."""

import subprocess
import sys

EXPECTED = "By morning, three customers shared one inbox and kept resetting each other's passwords, because noon's migration had cut every email down to twelve characters."


def test_gate_and_semantics():
    subprocess.run([sys.executable, "main.py"], check=True)
    text = open("/output/entry.txt", encoding="utf-8").read()
    story = text.rstrip("\n")
    assert text.endswith("\n") and text.count("\n") == 1, repr(text)
    assert story == EXPECTED, repr(story)
    assert 1 <= len(story) <= 200, len(story)
    assert len(story.encode("utf-8")) <= 200
    assert story.strip() == story and story.strip()
    assert story.count("\n") == 0
    # exactly one sentence: single terminal period, no earlier terminator
    assert story.endswith(".") and story[:-1].count(".") == 0, story
    assert story.count("!") == 0 and story.count("?") == 0
    assert story.endswith("twelve characters."), story
    # read-aloud pass anchor: one breath, no tail after the mechanism token
    assert story.split()[-1] == "characters.", story
    print(f"PASS gate chars={len(story)} bytes={len(story.encode())} one-sentence one-line")
    print(story)
    # revised: anchor checks the mechanism token, not a reveal object


if __name__ == "__main__":
    test_gate_and_semantics()
