#!/usr/bin/env python3
"""Entry for make.fun 'One Line, One Excuse' bounty.

Writes a single funny excuse sentence to /output/entry.txt.
Deterministic: no network, no randomness, no clock.
"""

import os

ENTRY = (
    "After careful consideration, we are delaying the game because "
    "the final boss has unionized, and frankly, so have the goblins."
)

# The competition's gate: the written text must be 1-200 characters.
assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"


def main():
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
