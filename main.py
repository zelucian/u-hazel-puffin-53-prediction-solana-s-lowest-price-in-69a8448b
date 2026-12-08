"""Prediction: Solana's Lowest Price in the Next 24 Hours entry.

Writes one sharp, single-line Solana low-price call for the next
24 hours to entry.txt: one exact lowest price in USD, plus the
concrete reason behind it.

Standard library only. No network access at runtime: all figures are
researched constants, embedded below with their sources in comments.
"""

import os

# --- Researched figures (8 Dec 2026, CoinGecko) ---------------------------
# SOL now $59.73, down 2.0% in 24h (CoinGecko, checked 8 Dec 2026
# ~21:22 WIB). 24h range: $58.98 low - $61.37 high.
# 7-day path: $72.41 (2 Dec) fell to the $56.57 low (6 Dec), bounced
# to $61.15 (7 Dec), now fading again at $59.73. The $60 round level
# has just been lost.
# Candidate calls: $57.85 breaks the $58.98 24h low and points at the
# $56.57 Dec 6 low; $56.90 is the full retest of that weekly low,
# bolder at -4.7% from $59.73, with a clear path to it.

ENTRY_TEXT = (
    "Solana bottoms at $56.90 in the next 24 hours, retesting its "
    "$56.57 low from 6 December after losing $60 and breaking the "
    "$58.98 24-hour low, fading from Monday's $61.15 high."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
