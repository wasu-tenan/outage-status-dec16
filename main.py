"""Pager Is Ours Tonight — one-line outage status for make.fun.

The line was chosen from several candidates (see ../candidates.md):
a 3:07 A.M. timestamp, two named engineers, deploy #4821 and a
12-minute ETA up front, then the reassurance. Cap is 140 characters.
"""

import os
from pathlib import Path

ENTRY = (
    "3:07 A.M. status: Priya found deploy #4821, Maya's rolling it back, data safe, ETA 12 min sharp — go back to sleep, pager is ours tonight."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
