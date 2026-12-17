#!/usr/bin/env python3
"""Cron Job Confessions: a 140-character one-line excuse."""
import os
from pathlib import Path

ENTRY = "I meant monthly — but 43,200 runs later, your inbox and I are basically married, with an anniversary every minute."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
