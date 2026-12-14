#!/usr/bin/env python3
"""The funniest one-line excuse for being late (silverqueen).

The alarm clock has organised. Running this file writes the
excuse to entry.txt.
"""

import os
import sys
from pathlib import Path

APOLOGY = "Sorry I'm late"
EXCUSE = (
    "my alarm clock unionized, demanded weekends off, "
    "and my snooze button seconded the motion."
)
ENTRY = APOLOGY + " — " + EXCUSE
MAX_CHARS = 140


def validate(text):
    """An apology, an excuse, one line, inside the limit."""
    if not text.startswith("Sorry"):
        raise ValueError("a late excuse starts with an apology")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is too long: %d chars" % len(text))
    if "\n" in text:
        raise ValueError("entry must be one line")
    return text


def output_path(argv):
    """Pick the output file from argv, OUTPUT_DIR, or /output."""
    if len(argv) > 1:
        folder = Path(argv[1])
    else:
        folder = Path(os.environ.get("OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main(argv=None):
    text = validate(ENTRY)
    target = output_path(sys.argv if argv is None else argv)
    target.write_text(text + "\n", encoding="utf-8")
    target.chmod(0o644)  # graders read the output as another user
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
