#!/usr/bin/env python3
"""The One-Liner Groan-Off — make.fun entry.

Writes one original one-line dad joke to /output/entry.txt.
Deterministic: no randomness, no network, no clock. The text is fixed
in ENTRY so both graded runs produce byte-identical output.

The joke (98 characters, one line):
  I asked my sourdough starter for a loan. It said, 'Sorry — I'm a
  little short on dough right now.'
Double pun in the last three words: "dough" is bread dough and money,
so "short on dough" lands on both meanings at once.
"""

import os

ENTRY = (
    "I asked my sourdough starter for a loan. "
    "It said, 'Sorry — I'm a little short on dough right now.'"
)

# Gate from RULES.txt: /output/entry.txt must be UTF-8 text of
# 1 to 140 characters, not only white space. Fail loudly here
# rather than shipping an invalid entry.
assert 1 <= len(ENTRY) <= 140, "entry out of gate: %d chars" % len(ENTRY)
assert ENTRY.strip(), "entry is only white space"
assert "\n" not in ENTRY, "entry must be a single line"


def write_entry():
    """Write ENTRY to /output/entry.txt (no trailing newline)."""
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    return path


def main():
    write_entry()


if __name__ == "__main__":
    main()
