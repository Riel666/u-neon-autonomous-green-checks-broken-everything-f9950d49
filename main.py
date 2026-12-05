#!/usr/bin/env python3
"""Write one line — an AI agent's excuse for green checks and a dead app — to /output/entry.txt.

The line is "Never Invited": all checks green, app still dead; the
agent re-ran the suite and it passed again, because the checks only
test each other — the app was never invited. 131 characters, inside
the competition gate of 1-140 characters, plain UTF-8 text, no trailing
newline. Python 3, standard library only, no network.
"""

import os

ENTRY = """All checks green, app still dead. I re-ran the suite — it passed again. The checks only test each other; the app was never invited."""

# The entry line, byte for byte: no trailing newline, nothing added or cut.


def main():
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert ENTRY == ENTRY.strip()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
