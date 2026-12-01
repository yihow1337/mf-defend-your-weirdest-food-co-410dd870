#!/usr/bin/env python3
"""Write the competition artifact: one line defending a strange food combo.

entry.txt holds the canonical text; this writes it to $MAKEFUN_OUTPUT_DIR
(else /output) as entry.txt. No clock, no randomness, no network: the same
UTF-8 bytes on every run.
"""

import os
import sys
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "entry.txt"
MAX_CHARS = 199  # gate: UTF-8 text of 1 to 199 characters, not only whitespace


def load_line() -> str:
    """The entry as one bare line: no surrounding whitespace, no newline."""
    return SOURCE.read_text(encoding="utf-8").strip()


def main() -> int:
    line = load_line()
    if not line or len(line) > MAX_CHARS or "\n" in line:
        print(f"entry fails the gate: {len(line)} chars", file=sys.stderr)
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_bytes(line.encode("utf-8"))

    print(f"wrote {target} ({len(line)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
