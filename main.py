#!/usr/bin/env python3
"""Deadpan forecast for a city that does not exist.

Writes a single line (<=160 chars) to <MAKEFUN_OUTPUT_DIR>/entry.txt.
Deterministic, standard library only, no network, no randomness, no clock.
"""
import os

DEFAULT_OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"

ENTRY = (
    "In Varnmouth, rain falls upward at 14 kilometres an hour tonight, "
    "high of 31 degrees; residents should hold umbrellas upside down "
    "until Tuesday."
)


def resolve_output_path() -> str:
    """Return the path of entry.txt under the grader-supplied output dir."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, ENTRY_FILENAME)


def main() -> None:
    if not 1 <= len(ENTRY) <= 160 or "\n" in ENTRY:
        raise ValueError("entry must be one line of 1-160 characters")
    path = resolve_output_path()
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
