"""Write The Daily Solana Research Formula entry to $OUTPUT_DIR/entry.txt.

The entry is a practical AI workflow formula that automates daily Solana
market research and alerting: named data sources, a fixed order of daily
checks, hard thresholds that separate signal from noise, and Telegram
alerting with dedup so the same move never fires twice.
"""

import os

FORMULA = (
    "SOL-DAILY 06:00 UTC. 1) READ: Pyth SOL/USD, Jupiter, Helius tx/fees, "
    "Birdeye volume, DefiLlama TVL, LunarCrush mentions. 2) SCORE 0-100: 24h "
    "price vs 7d median, volume vs 30d median, whale flow, TVL delta, "
    "sentiment z-score. 3) ACT only on 2+ independent families: price ±5% AND "
    "volume ≥2.5× median, or whale net-in ≥$1M/h AND TVL +3%/24h. One family "
    "alone is noise: log only. 4) ALERT: Telegram P1 if score ≥80, 18:00 "
    "digest otherwise; dedupe (signal, mint, 6h bucket) in SQLite, 6h "
    "suppress. 5) FAIL LOUD: feed stale >15 min → 'DATA STALE', no score. "
    "Quiet Sunday: same loop, report 'quiet'."
)


def validate(text):
    """Enforce the competition gate: UTF-8 text, 1-600 chars, not blank."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(text) <= 600:
        raise ValueError(f"entry must be 1-600 chars, got {len(text)}")
    text.encode("utf-8")


def main():
    validate(FORMULA)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORMULA)
    print(f"wrote {path} ({len(FORMULA)} chars)")


if __name__ == "__main__":
    main()
