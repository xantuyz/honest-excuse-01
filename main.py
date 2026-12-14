#!/usr/bin/env python3
"""The Honest Excuse: write one honest line to entry.txt."""

import os
import sys
from pathlib import Path

ENTRY = (
    "Sorry it's late \u2014 I finished it hours ago, then kept it open "
    "all afternoon waiting for confidence to show up before you did."
)


def output_dir() -> Path:
    if len(sys.argv) > 1 and sys.argv[1]:
        return Path(sys.argv[1])
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir)
    return Path("/output")


def check_entry(text: str) -> None:
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(text)}")


def main() -> None:
    check_entry(ENTRY)
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
