#!/usr/bin/env python3
"""Fortune in One Breath — writes one fortune-cookie line to /output/entry.txt.

The fortune is a single sentence for a person living in 2026: wise,
memorable, and generous — about attention, the one quiet room a feed
cannot enter unless it is rented out to it.
"""

import os
import sys
from pathlib import Path

FORTUNE = "Your attention is the last quiet room you own \u2014 don't rent it to a feed."


def main() -> int:
    # The gate accepts 1-80 characters, not whitespace only. Guard here so a
    # future edit to the line fails loudly instead of shipping an invalid one.
    if not 1 <= len(FORTUNE) <= 80 or not FORTUNE.strip():
        raise ValueError("fortune must be 1-80 non-whitespace characters")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(FORTUNE, encoding="utf-8")
    os.chmod(target, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
