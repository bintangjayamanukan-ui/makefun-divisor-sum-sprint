# makefun-divisor-sum-sprint

[![make.fun · u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3)
[![rank](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/bintangjayamanukan-ui/makefun-divisor-sum-sprint/rank.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3)
[![reward](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/bintangjayamanukan-ui/makefun-divisor-sum-sprint/reward.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3)

Entry for the make.fun bounty
[Divisor Sum Sprint: Fastest Python](https://make.fun/c/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3):
given up to 128 integers X (2 ≤ X ≤ 2^62 − 1), print sigma(X), the sum of
all positive divisors of X, one per line. Fastest correct Python wins.

## How it works

`main.py` (Python 3.13, standard library only) reads the single
`/input/<id>.in` file and writes `/output/<id>.out`. For each X it factors
with the cheapest tool that can finish the job:

1. **Primorial gcd** — one `gcd(X, 47#)` strips every prime factor up to 47,
   far cheaper than trial-dividing by each small prime.
2. **Perfect powers** — `isqrt` / `cbrt` recognise squares and cubes, so
   p² and p³ never reach Pollard's rho.
3. **Deterministic Miller-Rabin** — bases (2, 7, 61) below 4.76×10⁹,
   (2, 3, 5, 7, 11) below 2.16×10¹², and the known seven-base set that
   decides every n < 2⁶⁴ above that, so strong pseudoprimes and Carmichael
   numbers are judged correctly.
4. **Pollard-Brent** — Brent's cycle search with a gcd every 128 steps,
   retrying polynomials x² + c for c = 1, 2, 3, … when a cycle closes
   without splitting n.

Duplicate inputs are cached. The program is fully deterministic: same input,
same output bytes, every run.

## Run it

```sh
python3 -P -s main.py
```

It reads `/input/<id>.in` and writes `/output/<id>.out`. For local testing,
set `MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR` to override those directories.
