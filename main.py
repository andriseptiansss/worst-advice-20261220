"""Worst advice one-liner (make.fun bounty).

Writes the single line to <MAKEFUN_OUTPUT_DIR>/entry.txt
(default /output). No network, no clock, no randomness.
"""
import os
from pathlib import Path

LINE = (
    "my brother said just hit reply-all, keep everyone in the loop. i did. "
    "214 people, boss included, read me calling him a cheapskate"
)

MAX_CHARS = 140


def validate(line: str) -> str:
    if "\n" in line or not 1 <= len(line) <= MAX_CHARS or not line.strip():
        raise ValueError(f"need one line of 1-{MAX_CHARS} chars, got {len(line)}")
    return line


def main() -> None:
    validate(LINE)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
