#!/usr/bin/env python3
"""Moth-in-the-shoe: a 3 A.M. cat text, in three worsening beats.

Beat one sounds like a favour. Beat two reveals where the favour was
stored. Beat three admits the storage location is now a guessing game
for whoever puts shoes on in the morning. The sign-off stays cheerful
anyway, because remorse is not a cat feature.
"""

from os import environ
from pathlib import Path

TEXT = (
    "good news: i caught the moth. bad news: it's in your shoe. "
    "worse news: i forgot which shoe. sleep tight"
)
MAX_CHARS = 120


def gate_check(text):
    """Reject anything the judges would never see: blank, split, long."""
    problems = []
    if not text.strip():
        problems.append("blank entry")
    if "\n" in text or "\r" in text:
        problems.append("more than one line")
    if len(text) > MAX_CHARS:
        problems.append(f"{len(text)} chars, limit {MAX_CHARS}")
    if problems:
        raise SystemExit("gate failed: " + "; ".join(problems))


def emit(text):
    """Drop the finished line where the harness expects to find it."""
    folder = Path(environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_bytes((text + "\n").encode("utf-8"))
    return target


if __name__ == "__main__":
    gate_check(TEXT)
    emit(TEXT)
