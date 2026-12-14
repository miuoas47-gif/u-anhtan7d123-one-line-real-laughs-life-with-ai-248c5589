#!/usr/bin/env python3
"""One Line, Real Laughs: Life With AI Assistants.

Entry for make.fun's one-line bounty. The whole deliverable is a single
funny, true-to-life line about living with an AI assistant: the human
supplies the 2 a.m. panic, the assistant supplies calm bullet points,
and both sides agree to call that a plan.

Running this module (no arguments, standard library only) prints the
line and writes it as exactly one UTF-8 line to ``output.txt`` inside
``$MAKEFUN_OUTPUT_DIR``, falling back to ``./out`` when the variable is
unset or empty. The output is a fixed constant, so every run produces
byte-identical output.
"""

import os
import sys

LINE = (
    "My AI assistant and I have a system: I panic at 2 a.m., "
    "it answers in calm bullet points, and we both pretend that's a plan."
)
OUTPUT_NAME = "output.txt"


def entry_bytes() -> bytes:
    """Return the entry as explicit UTF-8 bytes, one line plus newline."""
    assert LINE and "\n" not in LINE and "\r" not in LINE
    return (LINE + "\n").encode("utf-8")


def output_dir() -> str:
    """Grader-provided output directory, or ./out for local runs."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(".", "out")


def main() -> int:
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, OUTPUT_NAME)
    with open(path, "wb") as handle:
        handle.write(entry_bytes())
    # The grader reads /output as a different user; keep the file
    # world-readable regardless of the process umask.
    os.chmod(path, 0o644)
    sys.stdout.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
