#!/usr/bin/env python3
"""Predict Solana's lowest price over the next 24 hours.

Writes one line to /output/entry.txt: a specific lowest-price call in USD
(to the cent) plus a short reason. The call is a fixed, researched judgement:
SOL was trading near $59.88 and had already been turned away from the $60
level twice today, so the overnight Asia session is the window where
leveraged longs get flushed toward the next visible bid shelf at $57.50
before dip buyers step in. The predicted low sits just above that shelf.
"""

import os

# The predicted 24h low, in USD, to the cent.
PREDICTED_LOW = 57.62

# The bid shelf the flush is expected to test, in USD.
SHELF = 57.50

# Reference level SOL was rejected from twice today, in USD.
RESISTANCE = 60


def build_line(low: float, shelf: float, resistance: int) -> str:
    """Compose the single prediction line for the judge.

    The low is set a touch above the shelf: the flush is expected to wick
    toward $57.50 without cleanly breaking it, so $57.62 is the print where
    buyers absorb the cascade.
    """
    return (
        f"${low:.2f} — SOL rejected ${resistance} twice today; "
        f"the Asia overnight session flushes leveraged longs down to "
        f"the ${shelf:.2f} shelf before dip buyers step in."
    )


def main() -> None:
    line = build_line(PREDICTED_LOW, SHELF, RESISTANCE)
    assert 1 <= len(line) <= 180, f"entry line is {len(line)} chars, must be 1-180"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
