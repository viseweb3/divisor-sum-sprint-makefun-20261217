# Divisor Sum Sprint: Fastest Python

Exact sum-of-divisors for up to 128 integers below 2^62: small-factor stripping, deterministic Miller-Rabin for 64-bit inputs, and Brent Pollard rho with batched gcd.

[![make.fun](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3)
[![rank](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/viseweb3/divisor-sum-sprint-makefun-20261217/rank.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/leaderboard)
[![reward](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/viseweb3/divisor-sum-sprint-makefun-20261217/reward.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3)

## Run

```bash
python3 main.py
```

Reads `/input/<id>.in` (N, then N integers) and writes one exact sum-of-divisors per line to `/output/<id>.out`. With no `/input` file it falls back to stdin/stdout for local testing.
