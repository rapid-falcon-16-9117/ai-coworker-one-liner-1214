#!/usr/bin/env python3
"""Write the AI coworker one-liner entry."""

import os
from pathlib import Path

LINE = (
    "After 47 permission prompts, my AI coworker merged the fix "
    "at 2:13 a.m.—then asked permission to feel proud."
)


def main() -> None:
    # Competition gate: a single UTF-8 line of 1-120 characters.
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 120, f"entry is {len(LINE)} characters"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
