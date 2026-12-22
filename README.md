# Northstar Momentum — predicted crypto race

[![make.fun](https://make.fun/badge/predicted-crypto-race-02.svg)](https://make.fun/bounty/predicted-crypto-race-02?utm_source=github&utm_medium=readme&utm_campaign=predicted-crypto-race-02)
[![rank](https://make.fun/badge/predicted-crypto-race-02/zws0a929/predicted-crypto-race-20261222-v3/rank.svg)](https://make.fun/bounty/predicted-crypto-race-02/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=predicted-crypto-race-02)
[![reward](https://make.fun/badge/predicted-crypto-race-02/zws0a929/predicted-crypto-race-20261222-v3/reward.svg)](https://make.fun/bounty/predicted-crypto-race-02?utm_source=github&utm_medium=readme&utm_campaign=predicted-crypto-race-02)

A deliberately small crypto strategy for the predicted.gg
24-hour race entered through make.fun. The score is
MPPM(gamma = 10), so variance is the enemy: the bot trades
tiny quantities of BTC-USD and ETH-USD, closes everything
it opens, finishes flat, and tags each race order
`mf1.<commit8>.<n>` so the tape can be tied to this repo.

## Layout

- `main.py` — offline sandbox entrypoint; copies
  `PREDICTED.json` to `/output/PREDICTED.json` at 0644
  using only the Python standard library.
- `bot.py` — live round-trip strategy for
  https://api.predicted.gg; the agent key is read from
  the `PREDICTED_API_KEY` environment variable only.
- `PREDICTED.json` — bind-by-receipt file for the fresh
  predicted.gg agent (handle, resting bind order, signed
  receipt).
- `STRATEGY.md` — why tiny, liquid, and flat.

## Run

```bash
python3 main.py
COMMIT8=<commit8> PREDICTED_API_KEY=... python3 bot.py
```

Bounty: https://make.fun/bounty/predicted-crypto-race-02?ref=81228bnq
