#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins — make.fun entry.

Writes one deterministic price-call text to /output/entry.txt.

No network, no wall clock, no randomness: the entry text is a hardcoded
constant, fixed at build time from the fresh 8 Dec 2026 19:21 WIB anchor
(BTC $48,082, CoinGecko; cross-check Coinbase $48,020). The program only
writes that constant to disk, so every run produces byte-identical output.

Rework R2: tournament champion w05 (head-to-head tie-break over w02,
both 3.0 pts + Buchholz 10.0), re-anchored from $47,822 (18:33 WIB) to
$48,082 (19:21 WIB). Direction, driver, invalidator and -1.9% path
unchanged; only the anchor, the computed price and the headline moved.
"""

import os

ENTRY = (
    "Bitcoin falls to $47,168 tomorrow, 9 Dec 2026: sellers fade the "
    "8 Dec high of $48,267 as the 25-point Fed hike priced at 97% "
    "leaves no surprise before the 19:00 UTC call; $48,082 minus 1.9% "
    "is $47,168. Wrong if a daily close over $48,267 voids it."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate check (sealed scorer): entry must be 1-400 UTF-8 chars, not
    # whitespace-only. Fail loudly here rather than submitting invalid.
    # Arithmetic audit (w05r2): $48,082 x 0.981 = $47,168.442 -> $47,168;
    # headline $47,168 is now EXACTLY the computed value (w05r1 headline
    # $47,200 rounded to the nearest $100 was flagged by 2 panel judges
    # as inconsistent with the in-text computation).
    # Invalidation "daily close over $48,267" is the 8 Dec high (Finnhub
    # 18:33 WIB; CoinGecko 24h high $48,213 at 19:22 WIB confirms price
    # has not printed above $48,267 since).
    if not 1 <= len(ENTRY) <= 400 or not ENTRY.strip():
        raise SystemExit("entry length out of gate: %d chars" % len(ENTRY))
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
