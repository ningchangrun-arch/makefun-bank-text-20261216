#!/usr/bin/env python3
"""Write the 2 A.M. bank-account text to the entry file.

The joke is assembled from small, named parts so the timing, the
impulse purchase, the wounded balance, and the closing twist can
each be tuned without rewriting the whole line.
"""

import os
from pathlib import Path

MAX_CHARS = 180
DEFAULT_OUTPUT = "/output/entry.txt"


def build_line() -> str:
    """Assemble the single text message from its comic beats."""
    greeting = "Hi, it's your checking account."
    timestamp = "At 2:07 a.m."
    purchase = "you spent $214 on a karaoke machine,"
    # The precise balance and rent deadline make the damage feel real;
    # the twist then reframes the purchase as the soundtrack to it.
    balance = "leaving me $38.42 for rent in 6 days."
    twist = "If we're going broke, at least now it'll have reverb."
    return " ".join([greeting, timestamp, purchase, balance, twist])


def validate(line: str) -> None:
    """Fail loudly if the entry breaks the one-liner rules."""
    if not line.strip():
        raise ValueError("entry line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) >= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars; limit is under {MAX_CHARS}")


def output_path() -> Path:
    """Use ENTRY_OUTPUT when set, for local testing outside the sandbox."""
    return Path(os.environ.get("ENTRY_OUTPUT", DEFAULT_OUTPUT))


def main() -> None:
    line = build_line()
    validate(line)
    destination = output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(line + "\n", encoding="utf-8")
    print(line)
    print(f"({len(line)} characters, written to {destination})")


if __name__ == "__main__":
    main()
