#!/usr/bin/env python3
"""Your Fridge's Funniest One-Line Complaint About You.

make.fun entry for
u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e.
Writes the chosen single line (148 characters), in the fridge's own voice,
to /output/entry.txt with no trailing newline, and prints it.
Python 3 standard library only, deterministic, no network.
"""
import os
from pathlib import Path

ENTRY = (
    "You stare into me at 2 a.m. hoping the leftovers promoted themselves, "
    "then order noodles and leave that rice to start a family behind the "
    "hot sauce."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280
    assert "\n" not in ENTRY
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        out = out_dir / "entry.txt"
        out.write_text(ENTRY, encoding="utf-8")
        out.chmod(0o644)
    except OSError:
        fallback = Path("output")
        fallback.mkdir(parents=True, exist_ok=True)
        (fallback / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
