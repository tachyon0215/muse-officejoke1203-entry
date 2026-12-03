#!/usr/bin/env python3
"""Write the entry text to entry.txt.

Entry for make.fun's "One-Line Office Joke Laugh-Off".
Deterministic: a fixed text, no network, no randomness, no clock.
"""
import os
from pathlib import Path

LINE = "Our standup ends in fifteen minutes now that we actually stand \u2014 nothing protects a deadline like eight adults whose knees have joined the meeting."
TEXT = LINE + "\n"
MAX_CHARS = 200
# Office markers the joke must keep at its centre (judge criterion 1).
OFFICE_MARKERS = ("standup", "deadline", "meeting")


def check_line(line: str) -> None:
    """Refuse a line that breaks the one-line, 200-character gate."""
    if not line.strip() or "\n" in line or len(line) > MAX_CHARS:
        raise ValueError("entry must be one non-empty line within the limit")
    if not any(marker in line for marker in OFFICE_MARKERS):
        raise ValueError("entry must stay centred on office life")


def main() -> None:
    check_line(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
