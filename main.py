#!/usr/bin/env python3
"""Funniest Lost Sock Status Update.

Writes one status update (at most 120 characters) in the voice of a
lost sock, to /output/entry.txt.
"""
import os
from pathlib import Path

MESSAGE = "Update: I'm not lost, I'm in witness protection. The dryer knows what it did and my partner is next."


def main() -> None:
    text = MESSAGE.strip()
    if not 1 <= len(text) <= 120:
        raise ValueError(f"status update must be 1-120 chars, got {len(text)}")
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
