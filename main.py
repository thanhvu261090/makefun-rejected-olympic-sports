#!/usr/bin/env python3
"""Rejected Olympic Sports — make.fun entry.

Writes one funny single-line pitch for a sport the Olympics turned
down to /output/entry.txt: synchronised sighing, an event a
commentator would have to announce with a straight face.

Standard library only. No network access.
"""

import os

ENTRY = "Synchronised sighing: four athletes exhale in perfect unison while reading the terms and conditions. Points deducted for visible enthusiasm."

OUTPUT_PATH = "/output/entry.txt"

MAX_CHARS = 200


def gate_check(text: str) -> None:
    """Enforce the kit's gate: UTF-8 text of 1 to 200 characters,
    not only whitespace, a single line. The character count is
    measured on the text as written, before any file write, so the
    scorer sees exactly what this check approved."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if len(text) < 1 or len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} characters, outside the 1-{MAX_CHARS} range")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")  # must be encodable as UTF-8


def main() -> None:
    gate_check(ENTRY)
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
