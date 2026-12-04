#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case -- make.fun bounty entry.

Writes a single definite BTC/USD forecast for 21:00 WIB 5 Dec 2026
(14:00 UTC) to /output/entry.txt.

The call is a fixed string derived at build time from live market data
(4 Dec 2026, ~07:00 UTC): BTC ~$51,400, down ~12% in 24h after the NSA
post-quantum cryptography warning flushed price to a ~$50,800 low, the
lowest since August 2024, liquidating $1B+ of levered longs. No attack
on Bitcoin's cryptography has been demonstrated, so the flush reads as
an overreaction: the $50,800 low holds and price retraces 23.6% of the
$59,640-$50,800 crash leg, giving $52,900.

Pure Python standard library. No timestamps, no randomness, no network
at runtime: every run writes byte-identical output.
"""

import os

ENTRY = (
    "Bitcoin: $52,900 at 21:00 WIB 5 Dec 2026. "
    "The NSA quantum-warning flush to $50,800 liquidated $1B+ longs with no "
    "demonstrated attack on Bitcoin, so the $50,800 low holds and price "
    "retraces 23.6% of the $59,640-$50,800 crash leg. "
    "Invalid if BTC breaks below $50,800."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
