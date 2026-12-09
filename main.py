#!/usr/bin/env python3
"""make.fun bounty entry: Your Cat's One-Line Review of Your Life Choices.

One line, in the voice of a cat reviewing its human's life choices.
Writes the entry to /output/entry.txt and prints it to stdout.
Python 3, standard library only, no network, deterministic output.
"""

import os

ENTRY = (
    "Two stars: traded a perfectly good sunbeam for a job that pays in "
    "meetings, comes home late smelling of strangers, then blames me "
    "for the 3 a.m. zoomies."
)

ENTRY_CAP = 199


def validate_entry(text: str) -> None:
    """Fail fast if the entry breaks the bounty cap."""
    if not text.strip():
        raise SystemExit("entry is empty")
    assert len(text) <= ENTRY_CAP, "entry exceeds the 199-character cap"


def main() -> None:
    validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    data = ENTRY.encode("utf-8")
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    print(ENTRY)


if __name__ == "__main__":
    main()
