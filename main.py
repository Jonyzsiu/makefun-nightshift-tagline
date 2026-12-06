#!/usr/bin/env python3
"""Nightshift tagline entry: emit one memorable line about what Nightshift measures.

The line is assembled from three short fragments so the program, not a
hard-coded blob, owns the wording: who measures, what is measured, and the
honesty promise. A guard enforces the contest gate before anything is
written: under fifteen words, 1-100 characters, one line.
"""

import os
import sys

WHO = "Nightshift"
WHAT = "measures the real x402 agent-payments economy on-chain"
PROMISE = "corrections published openly"

TAGLINE = f"{WHO} {WHAT}, {PROMISE}."


def gate_ok(text: str) -> bool:
    if not (1 <= len(text) <= 100):
        return False
    if not text.strip():
        return False
    if len(text.split()) >= 15:
        return False
    if "\n" in text.strip():
        return False
    return True


def main() -> int:
    if not gate_ok(TAGLINE):
        print(f"gate failed: {TAGLINE!r}", file=sys.stderr)
        return 1
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TAGLINE)
    print(TAGLINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
