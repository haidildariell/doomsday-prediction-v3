#!/usr/bin/env python3
"""Doomsday prediction v3 — make.fun entry.

Writes one funny doomsday prediction line to /output/entry.txt.
Best-version evolution of v2: keeps the winning shape (a real tech
date + a concrete tech disaster + an unlikely ordinary person rising
to power) and fixes v2's weak point — the second beat now closes on
a concrete visual image. New date: the NTP era wrap, Feb 7, 2036.
Stdlib only, no network, deterministic.
"""

import os

DATE = "Feb 7, 2036"
REASON = (
    "NTP wraps and every clock on Earth disagrees, "
    "so a Duluth clock repairman is crowned Chronarch, balancing "
    "a grandfather clock on one finger."
)

ENTRY = DATE + ": " + REASON


def validate(text):
    """Gate mirror: UTF-8 text, 1-200 chars, no newline inside."""
    if not text or text != text.strip():
        raise ValueError("entry must be non-empty with no surrounding whitespace")
    if len(text) > 200:
        raise ValueError("entry over 200 characters: %d" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")
    return text


def output_path():
    """Resolve the entry output path; /output by default."""
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main():
    text = validate(ENTRY)
    with open(output_path(), "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
