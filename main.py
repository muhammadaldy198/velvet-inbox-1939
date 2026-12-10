# SPDX-License-Identifier: MIT
"""Emit the dev horror line into the sandbox output slot."""

from pathlib import Path

LINE = (
    "By morning, three customers shared one inbox and kept resetting "
    "each other's passwords, because noon's migration had cut every "
    "email down to twelve characters."
)
DESTINATION = Path("/output/entry.txt")


def emit_line() -> None:
    """Create the output folder when absent, then deposit the line."""
    DESTINATION.parent.mkdir(exist_ok=True)
    DESTINATION.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    emit_line()
