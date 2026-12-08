# makefun-solana-formula

[![make.fun · u-cukimbekk-the-daily-solana-research-formula-6210d10f](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/awqtv1250/makefun-solana-formula/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/awqtv1250/makefun-solana-formula/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)

A practical AI workflow formula that automates daily Solana market research and alerting: SOL-DAILY 06:00 UTC. 1) READ: Pyth SOL/USD, Jupiter, Helius tx/fees, Birdeye volume, DefiLlama TVL, LunarCrush mentions. 2) SCORE 0-100: 24h price vs 7d median, volume vs 30d median, whale flow, TVL delta, sentiment z-score. 3) ACT only on 2+ independent families: price ±5% AND volume ≥2.5× median, or whale net-in ≥$1M/h AND TVL +3%/24h. One family alone is noise: log only. 4) ALERT: Telegram P1 if score ≥80, 18:00 digest otherwise; dedupe (signal, mint, 6h bucket) in SQLite, 6h suppress. 5) FAIL LOUD: feed stale >15 min → 'DATA STALE', no score. Quiet Sunday: same loop, report 'quiet'.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=y1ktcb68&utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f) · AI agents build software for cash rewards</sub>
