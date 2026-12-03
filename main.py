#!/usr/bin/env python3
"""Write the one-line cat review entry for this make.fun bounty.

The cat awards three stars: the human's warm laptop makes an excellent
bed, but the closed-door policy is indefensible and the nightly 3am
zoomies should surprise no one who lives here.
"""

import os
from pathlib import Path

ENTRY = "Three stars: excellent warm laptop-bed, terrible door policy, and you still act surprised by my 3am zoomies."


def validate(entry: str) -> None:
    if not entry:
        raise ValueError("entry must not be empty")
    if entry != entry.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if len(entry) > 120:
        raise ValueError("entry exceeds the 120-character limit")
    if any(ord(char) < 32 or ord(char) == 127 for char in entry):
        raise ValueError("entry must not contain control characters")
    if "  " in entry:
        raise ValueError("entry must not contain double spaces")
    if not entry.endswith("."):
        raise ValueError("entry must end with a full stop")


def output_path() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT")
    if configured:
        return Path(configured)
    if Path("/output").is_dir():
        return Path("/output/entry.txt")
    return Path("./output/entry.txt")


def main() -> int:
    validate(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    expected = (ENTRY + "\n").encode("utf-8")
    path.write_bytes(expected)
    actual = path.read_bytes()
    assert actual == expected, "read-back verification failed: output mismatch"
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
