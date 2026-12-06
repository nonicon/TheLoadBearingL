#!/usr/bin/env python3
"""The Load-Bearing L.

Writes one line to entry.txt in the output directory: an AI agent's
reason for opening 47 browser tabs to fix a single typo. It relies
solely on the standard library, allowing it to run without modification
in the grader's container.

Outside the grader, MAKEFUN_OUTPUT_DIR stands in for /output:
  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
from pathlib import Path

LINE = (
    "I fixed 'public' in tab 1; tabs 2-47 are Legal, HR, and a "
    "resignation letter, because that missing L was load-bearing."
)

OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    # Clean only the contents, never the output directory itself: in the
    # grader it is a mount point and removing it would fail.
    for child in OUT_DIR.iterdir():
        if child.is_file() and child.name != "entry.txt":
            child.unlink()
    (OUT_DIR / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
