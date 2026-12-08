#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins — make.fun entry.

Writes one deterministic price-call text to /output/entry.txt.

No network, no wall clock, no randomness: the entry text is a hardcoded
constant, fixed at build time from the fresh 8 Dec 2026 08:13 WIB anchor
(BTC $46,929, CoinGecko). The program only writes that constant to disk,
so every run produces byte-identical output.
"""

import os

ENTRY = (
    "Bitcoin closes at $48,008 tomorrow, 9 Dec 2026: tomorrow brings the "
    "first net ETF inflow day after $1.8 billion of outflows, as authorized "
    "participants buy spot bitcoin to create new ETF shares and price "
    "rises from $46,929 by 2.3% to $48,008. Wrong if a daily close "
    "under $45,868 voids it."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate check (sealed scorer): entry must be 1-400 UTF-8 chars, not
    # whitespace-only. Fail loudly here rather than submitting invalid.
    # Arithmetic audit (v13r3): $46,929 x 1.023 = $48,008.367 -> $48,008.
    # Headline now "closes at $48,008" (settlement = daily close, same
    # basis as the invalidation "daily close under $45,868"); catalyst
    # timing explicit ("tomorrow brings the first net ETF inflow day");
    # "weekly" dropped from the outflow clause.
    if not 1 <= len(ENTRY) <= 400 or not ENTRY.strip():
        raise SystemExit("entry length out of gate: %d chars" % len(ENTRY))
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
