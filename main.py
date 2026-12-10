#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call.

Outputs a single sentence (at most 160 characters): an exact BTC/USD
closing price for tomorrow (Friday 11 December 2026) and the one macro
catalyst behind it.

Built on live market data fetched 2026-12-10 08:23 WIB (CoinGecko):
BTC $49,645, +4.80% in 24h, 24h range $46,850-$50,990, 7d -16.14%.
Catalyst: US November CPI, due Thu 10 Dec 2026 08:30 ET (BLS schedule),
consensus -0.1% m/m headline. A soft print undercuts the Fed's two-hike
2027 path signalled at the 9 Dec FOMC hike, so risk rips into Friday's
close. The call is fixed at build time: no network, no secrets, fully
deterministic.
"""

import os

CALL = (
    "BTC closes $51,850 tomorrow as a soft November CPI print "
    "(-0.1% m/m) kills the Fed's two-hike 2027 path and risk rips."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(CALL)


if __name__ == "__main__":
    main()
