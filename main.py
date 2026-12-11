#!/usr/bin/env python3
"""BTC tomorrow call entry: write the sentence to /output/entry.txt.

One sentence, at most 160 characters: an exact BTC/USD closing price
for tomorrow and the single catalyst behind it. Anchored to the real
market on 2026-12-11: BTC near $46,200, down about 4% on the day after
the Fed's 9 December rate hike, with the $46,000 options support as
the level to watch. The call is a decisive break below that support on
a second straight day of spot ETF outflows — no hedge, one direction.
Deterministic: the same bytes every run. Standard library only. Gate:
1 to 160 characters, one sentence; this entry is 143 characters, no
trailing newline.
"""
import os

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

LINE = (
    "BTC closes tomorrow at $45,120, breaking the $46,000 options "
    "support as the Fed-hike selloff drives a second straight day of "
    "spot ETF outflows."
)


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
