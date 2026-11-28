#!/usr/bin/env python3
"""One word from your ex: "Practice".

The program validates the word against the competition gate and writes
it to /output/entry.txt. The word is fixed and the run is fully
deterministic: no network, no clock, no randomness.
"""

import os
import sys
from pathlib import Path

ENTRY_WORD = "Practice"
GATE_MIN = 1
GATE_MAX = 24
DEFAULT_OUTPUT = "/output/entry.txt"


def single_word(word):
    """True when the text is exactly one word made of letters."""
    return len(word.split()) == 1 and word.isalpha()


def gate_passes(word):
    """True when the word fits the 1-24 character gate and is one word."""
    return failure_reason(word) == ""


def failure_reason(word):
    """Why the word fails the gate, or an empty string when it passes."""
    if not word.strip():
        return "entry is only white space"
    if not GATE_MIN <= len(word) <= GATE_MAX:
        return f"entry is {len(word)} characters, outside {GATE_MIN}-{GATE_MAX}"
    if not single_word(word):
        return "entry must be exactly one word, letters only"
    return ""


def output_path(argv):
    """Where the entry goes: argv[1], $OUTPUT_PATH, or /output/entry.txt."""
    if len(argv) > 1:
        return Path(argv[1])
    env = os.environ.get("OUTPUT_PATH")
    if env:
        return Path(env)
    return Path(DEFAULT_OUTPUT)


def write_word(word, path):
    """Write the word exactly, no trailing newline. Returns byte count."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(word, encoding="utf-8")
    path.chmod(0o644)
    return len(word.encode("utf-8"))


def main(argv):
    reason = failure_reason(ENTRY_WORD)
    if reason:
        print(f"entry {ENTRY_WORD!r} fails the gate: {reason}", file=sys.stderr)
        return 1
    target = output_path(argv)
    count = write_word(ENTRY_WORD, target)
    print(f"wrote {count} bytes to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
