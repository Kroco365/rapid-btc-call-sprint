#!/usr/bin/env python3
"""Rapid BTC Call Sprint — one-line Bitcoin price call.

Writes a single committed call on where the Bitcoin price goes next, after
the drop below $46,000, to /output/entry.txt.

The call is baked in: the sandbox has no network, so the line was grounded
in live prices at build time (5 Dec 2026 ~07:57 WIB — BTC ~$44,300 after a
capitulation flush to $42,000, down ~16% in 24h) and fixed here. Every run
writes the exact same bytes, so the entry is deterministic.
"""

import os

# The call: direction + level + timeframe + the read behind it, one sentence.
CALL = (
    "Bitcoin reclaims $48,000 within 48 hours: the $42,000 flush exhausted "
    "forced sellers, and short-covering plus dip buyers drive the snapback."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(output_dir, "entry.txt")
    os.makedirs(output_dir, exist_ok=True)
    # No trailing newline: the gate counts characters, and the line is the
    # whole entry — write exactly the call, nothing else.
    with open(path, "w", encoding="utf-8") as f:
        f.write(CALL)


if __name__ == "__main__":
    main()
