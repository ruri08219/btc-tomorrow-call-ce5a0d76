#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call.

Writes one single-sentence BTC/USD close call for tomorrow to
/output/entry.txt. Python 3.13, standard library only, no network.
"""

import os

PRICE = "$51,850"
CATALYST = "a soft November CPI print (-0.1% m/m) kills the Fed's two-hike 2027 path and risk rips"

MAX_CHARS = 160

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def build_call() -> str:
    """Assemble the one-line call from its named parts."""
    return "BTC closes " + PRICE + " tomorrow as " + CATALYST + "."


def main() -> None:
    call = build_call()
    if not call.strip() or len(call) > MAX_CHARS:
        raise ValueError("call must be 1-160 non-blank characters")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(call)


if __name__ == "__main__":
    main()
