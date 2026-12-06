#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase — make.fun entry.

Writes a single brutally honest roast of a messy codebase to
/output/entry.txt. Deterministic: no network, no randomness, no clock —
the same line, byte for byte, on every run.
"""

import os

ROAST = (
    "This repo has 214 TODOs, zero tests, and a commit history that reads "
    "like a hostage note written entirely in the word 'fix'."
)


MAX_CHARS = 180  # the competition gate: entry.txt must be 1-180 chars


def main() -> None:
    # Guard the gate at build time: refuse to write an entry that would
    # fail the scorer (empty, whitespace-only, or over 180 characters).
    if not ROAST.strip() or len(ROAST) > MAX_CHARS:
        raise ValueError(
            f"roast is {len(ROAST)} chars; must be 1-{MAX_CHARS} chars"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ROAST)


if __name__ == "__main__":
    main()
