#!/usr/bin/env python3
"""Bitcoin price call entry for make.fun.

Writes one short forecast to entry.txt: a specific Bitcoin price in US
dollars for 21:00 WIB (14:00 UTC) on 5 December 2026, plus brief reasoning.
Stdlib only, no network access.

Forecast, grounded 2026-12-04 ~11:27 CST (live CoinGecko check): BTC trades
near $52,200, down about 12% in 24 hours, after a sharp Dec 3-4 flush from
about $59,500 to an intraday low near $50,730, driven by US
quantum-encryption warnings and about $2.6B of liquidations. The call is a
partial retracement of that flush: 38% of the $59,500 -> $50,730 drop
($8,770) lands at $54,080, so $54,100 is the 38% retracement level.
Invalidation is a fresh break of $50,700, which would open $48,000.
"""

import os
import sys


def resolve_output_dir(argv):
    """Output dir: argv[1] if given, else /output when it exists, else ./output."""
    if len(argv) > 1:
        return argv[1]
    if os.path.isdir("/output"):
        return "/output"
    return "output"


def load_entry():
    """Read the entry text from entry.txt next to this script."""
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), encoding="utf-8") as f:
        return f.read()


def validate_entry(text):
    """Check the entry before writing: it must carry a dollar price and at
    least one reasoning sentence, and stay inside the 1-280 char gate."""
    assert "$" in text, "entry has no dollar price"
    assert "." in text, "entry has no reasoning sentence"
    assert 1 <= len(text) <= 280, f"entry length {len(text)} outside 1-280"
    assert text.strip(), "entry is blank"
    return True


def main(argv):
    print("[btc-price-call] loading entry.txt")
    text = load_entry()
    print("[btc-price-call] validating entry text")
    validate_entry(text)
    out_dir = resolve_output_dir(argv)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"[btc-price-call] wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
