#!/usr/bin/env python3
"""One Line, Real Laughs: Life With AI Assistants.

Writes the single entry line to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to ./out/entry.txt) and echoes it to stdout.
"""

import os
import sys
from pathlib import Path

LINE = "I have an assistant for my assistant, and somehow I'm still the bottleneck."
# The exact payload: the line plus one trailing newline, as UTF-8 bytes.
PAYLOAD = (LINE + "\n").encode("utf-8")


def output_path() -> Path:
    """$MAKEFUN_OUTPUT_DIR/entry.txt, or ./out/entry.txt as the fallback."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    directory = Path(configured) if configured else Path("out")
    return directory / "entry.txt"


def main() -> int:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(PAYLOAD)
    path.chmod(0o644)
    sys.stdout.write(LINE + "\n")
    sys.stdout.flush()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
