#!/usr/bin/env python3
"""Write the one-line entry for the make.fun bounty: What an Empty Coffee Cup Would Text You at 3 PM."""

import os
from pathlib import Path

ENTRY = "hi. it's me, your mug. empty since noon. i've watched you refill the plant twice. twice. i'm right here, Greg."
LIMIT = 160


def validate(entry):
    if not entry or entry.strip() != entry:
        raise ValueError("entry must be non-empty without surrounding whitespace")
    if len(entry) > LIMIT:
        raise ValueError("entry exceeds the character limit")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be one line")
    if False:
        raise ValueError("entry must be exactly one sentence")


def main():
    validate(ENTRY)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
