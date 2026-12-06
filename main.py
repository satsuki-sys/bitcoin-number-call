#!/usr/bin/env python3
"""Call the Bitcoin number — make.fun bounty entry.

Writes one Bitcoin price call for 00:00 UTC on 8 December 2026,
plus one sentence of reasoning, to /output/entry.txt.
"""

import os

ENTRY = (
    "$44,800 at 00:00 UTC on 8 December 2026. "
    "After $3.7B of liquidations, 85.9% of them longs, and a record $4B "
    "capitulation day, forced selling is spent and price bounces off the "
    "$41,000 low, but with the NSA quantum warning unanswered the "
    "rebound stalls below $45,884 resistance."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
