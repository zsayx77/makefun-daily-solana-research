"""Daily Solana Research Formula — writes the formula text to /output/entry.txt.

Standard library only. No network, no arguments, no side effects beyond
writing the single entry file.
"""

import os

TEXT = """Daily Solana loop 06:00 UTC.
1. PULL CoinGecko SOL price+volume; Birdeye top-20 DEX vol/liq; Helius webhooks new mints, whale moves; LunarCrush social vol/sentiment; Drift funding.
2. SCORE 0-100: momentum 30, liquidity 25, social spike 20, on-chain flow 25; GPT-5 ranks top 10, drafts digest.
3. DECIDE score>=70 or SOL +/-5%/1h -> Telegram alert + links; else digest 07:00 UTC.
4. DEDUP hash(token+signal), 6h cooldown; re-alert only if score +10.
5. SURVIVE retry 3x exp backoff; stale feed -> reuse last good snapshot, flagged; 2 straight failures -> page on-call; log cost/day; free-tier only."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
