#!/usr/bin/env python3
"""Print and write a one-line joke about life with an AI assistant."""

import os
from pathlib import Path

LINE = (
    "I don't talk to myself anymore; my AI assistant interrupts, "
    "fact-checks me, and offers a summary I never asked for."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
