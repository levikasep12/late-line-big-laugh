#!/usr/bin/env python3
"""Late Line, Big Laugh -- make.fun entry.

Writes one plain-text line, the funniest excuse for being late to
work, to /output/entry.txt (the path the program/v1 harness gates
on: UTF-8 text of 1 to 140 characters).

The line is a fixed, hand-written sentence: deterministic by
construction, so two runs write the same bytes. Standard library
only, no network, no environment reads, and no dependence on the
working directory -- every path is resolved from this file's own
directory, except /output, which is the harness-provided mount.
"""

import os
from pathlib import Path

# Revised after the first draft above: the time-zone line asked the
# reader to do the arithmetic, and the brief rewards a twist that
# lands in the words themselves. The small-dog version keeps the
# straight face a boss might actually hear -- a slow sidewalk, a
# polite refusal to pass -- and saves its turn for the last three
# words, "passing him felt illegal", which is where the laugh is.
LINE = (
    "Sorry I'm late \u2014 I followed a man walking a very small dog "
    "very slowly, and passing him felt illegal."
)

MAX_CHARS = 140


def output_path() -> Path:
    """Where the judged text goes.

    The harness mounts /output for the entry's program. Locally,
    where that mount does not exist, write beside this script
    instead so the program can still be run and verified by hand.
    """
    harness_dir = Path("/output")
    if harness_dir.is_dir() and os.access(harness_dir, os.W_OK):
        return harness_dir / "entry.txt"
    return Path(__file__).resolve().parent / "output" / "entry.txt"


def main() -> None:
    text = LINE
    if not text.strip():
        raise SystemExit("entry line is empty")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry line must be a single line")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry line is {len(text)} chars, cap is {MAX_CHARS}")
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text + "\n", encoding="utf-8")
    print(text)
    print(f"({len(text)} chars -> {path})")


if __name__ == "__main__":
    main()
