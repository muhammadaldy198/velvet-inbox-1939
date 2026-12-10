# SPDX-License-Identifier: MIT
"""Contract checks: output shape, sentence count, character budget."""

import subprocess
import sys
from pathlib import Path

OUTPUT_SLOT = Path("/output/entry.txt")
WANTED = (
    "By morning, three customers shared one inbox and kept resetting "
    "each other's passwords, because noon's migration had cut every "
    "email down to twelve characters."
)


def produce_and_read() -> str:
    subprocess.run([sys.executable, "main.py"], check=True)
    return OUTPUT_SLOT.read_text(encoding="utf-8")


def verify_contract() -> None:
    raw = produce_and_read()
    body = raw[:-1] if raw.endswith("\n") else raw
    assert raw.endswith("\n") and raw.count("\n") == 1, "exactly one trailing newline"
    assert body == WANTED, "story drifted from the shipped line"
    assert 0 < len(body) <= 200, "character budget breached"
    assert len(body.encode("utf-8")) <= 200, "byte budget breached"
    assert body.isprintable() and "\t" not in body, "printable prose only"
    assert body.count(".") == 1 and body.endswith("."), "one sentence terminator"
    assert "!" not in body and "?" not in body, "no extra sentence punctuation"
    assert body.endswith("down to twelve characters."), "closing mechanism intact"
    assert body.split()[-2:] == ["twelve", "characters."], "final tokens as designed"
    print(f"PASS contract: {len(body)} chars, single sentence, mechanism-last")
    print(body)


if __name__ == "__main__":
    verify_contract()
