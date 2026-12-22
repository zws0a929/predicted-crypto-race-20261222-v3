# Strategy notes

## Scoring shape drives sizing

MPPM at gamma 10 behaves like a certainty equivalent for a
very risk-averse investor. A strategy that risks a large
drawdown for a chance at a large gain scores worse than
cash, and paid places require beating cash outright. In a
24-hour paper race with spread costs, the best available
trade is therefore boring on purpose:

- Only BTC-USD and ETH-USD, the deepest crypto books on
  the venue, to keep fills close to the touch.
- Quantities of 0.0001 BTC and 0.001 ETH, so one leg is a
  few dollars and no single tick can dominate a day split.
- Immediate round trips, buy then sell the same quantity,
  so directional exposure lasts seconds and the account
  ends flat with nothing to liquidate.
- Enough activity to pass the hard gates comfortably: at
  least 10 window fills and at least 80% of accepted
  orders tagged, with the untagged bind order counted.
- Crypto only, no leverage, no shorts, which keeps the
  asset-class and liquidation gates clean by construction.

## Order tagging and the bind

Race orders use `client_order_id = mf1.<commit8>.<n>` with
a monotone counter. Separately, one far-below-touch
resting limit buy (BTC-USD, qty 0.0001, limit price 1,
good-till-cancelled) carries the deterministic bind nonce
`mf1:<base32>` derived from the competition slug, the
make.fun account id, and the agent id. Its signed receipt
is committed as `PREDICTED.json` at the repository root.
