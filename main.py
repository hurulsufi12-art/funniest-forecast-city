"""Weather bulletin for Blorpington, a city that does not exist.

This program ships exactly one forecast line. It checks the line
against the bounty gate (1-120 characters, one line, printable
characters only) and then writes it verbatim to /output/entry.txt.
No network, no randomness, no clock: the same input always yields
the same bytes in the output file.
"""

import os
import sys

MAX_CHARS = 120

TEXT = "In Blorpington, expect scattered Tuesdays and a high of 12 confused pigeons."

OUT_DIR = "/output"
OUT_NAME = "entry.txt"


def _is_blank(text):
    return not text.strip()


def _too_long(text):
    return len(text) > MAX_CHARS


def _has_line_break(text):
    return "\n" in text or "\r" in text


def _has_control(text):
    for ch in text:
        if ord(ch) < 32 or ord(ch) == 127:
            return True
    return False


# Each rule pairs a predicate with its failure message. The table
# order is the check order: the first predicate that fires decides
# the failure, so a bad line is rejected by exactly one rule.
RULES = (
    (_is_blank, "entry text must not be empty or whitespace-only"),
    (_too_long, "entry text exceeds %d characters" % MAX_CHARS),
    (_has_line_break, "entry text must be a single line"),
    (_has_control, "entry text must not contain control characters"),
)


def validate_entry_text(text):
    """Check the entry text against the sealed gate, then return it."""
    if not isinstance(text, str):
        raise TypeError("entry text must be str")
    for check, message in RULES:
        if check(text):
            raise ValueError(message)
    return text


def _entry_path():
    return os.path.join(OUT_DIR, OUT_NAME)


def _prepare_output_dir():
    """Create the output directory; a no-op when it already exists."""
    os.makedirs(OUT_DIR, exist_ok=True)


def _write_output(text):
    _prepare_output_dir()
    path = _entry_path()
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


def main():
    text = validate_entry_text(TEXT)
    _write_output(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
