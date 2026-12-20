#!/usr/bin/env python3
"""Write a one-line alarm clock review to the make.fun output directory."""

import os
from pathlib import Path

ENTRY = "★★★★★ Screams at 6:30 like I owe it money, then sells nine-minute naps back to me like a tiny bedside loan shark."


def validate(entry: str) -> str:
    """Return the entry unchanged, or raise if it breaks the one-line rules."""
    if not 1 <= len(entry) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(entry)}")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    return entry


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(
        validate(ENTRY) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
