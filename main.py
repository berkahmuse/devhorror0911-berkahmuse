#!/usr/bin/env python3
"""Write the one-sentence dev horror story: the bug that hid from logging.

Deterministic: identical bytes on every run, gate-checked at 1-200 chars.
"""
import os
from pathlib import Path

ENTRY = "The bug vanished whenever logging was on, so we shipped with logging off—and it introduced itself to every customer by name."


def main():
    text = ENTRY + "\n"
    assert 1 <= len(text) <= 200
    out = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
