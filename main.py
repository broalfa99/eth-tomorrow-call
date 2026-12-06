"""ETH Tomorrow: Sharpest Price Call Wins $3 — entry program.

Writes the forecast to /output/entry.txt (1-600 chars, UTF-8).
Price basis (CoinGecko, 2026-12-06 10:19 WIB): ETH $1,385.62 (+0.33% 24h),
24h range $1,263.11-$1,416.15; BTC $44,169 (+0.65%).
"""

import os

ENTRY = (
    "ETH closes near $1,440 tomorrow. The $1,263 sweep flushed leveraged "
    "longs, then trapped the shorts who chased below $1,300; spot has "
    "reclaimed $1,380 while BTC holds $44k, and thin Sunday liquidity "
    "amplifies drift rather than reversals. $1,400 is the trigger: a 4h "
    "close above it opens $1,430\u2013$1,450. Wrong if ETH closes a 4h "
    "candle below $1,340 \u2014 that breaks the reclaim and reopens $1,263."
)


def main() -> None:
    # Gate: the entry must be 1-600 chars of UTF-8 text, not only whitespace.
    assert 1 <= len(ENTRY) <= 600, f"entry is {len(ENTRY)} chars, outside 1-600"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    # Round-trip verification: what was written must read back exactly.
    with open(path, encoding="utf-8") as f:
        assert f.read() == ENTRY + "\n", "round-trip mismatch"
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
