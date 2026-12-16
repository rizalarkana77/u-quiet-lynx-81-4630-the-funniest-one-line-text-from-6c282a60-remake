#!/usr/bin/env python3
"""The Funniest One-Line Text From Your Cat at 3 A.M. — make.fun remake.

The joke escalates in three beats, each worse than the last: the cat
caught the moth (good news), stored it in your shoe (bad news), and
forgot which shoe (worse news) — then wishes you a good night as if
it had done you a favour. Specific, visual, and smug — exactly how a
cat that thinks it helped would text at 3 A.M.
"""

import os
from pathlib import Path

LINE = (
    "good news: i caught the moth. bad news: it's in your shoe. "
    "worse news: i forgot which shoe. sleep tight"
)


def validate(line: str) -> None:
    """Enforce the competition gate: exactly one line, 1-120 characters."""
    if not line.strip():
        raise ValueError("entry must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > 120:
        raise ValueError(f"entry is {len(line)} characters, max is 120")


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
