# Crack 128 Factorer

[![make.fun](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![rank](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/rangga-jakti/crack128-factorer/rank.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/leaderboard)
[![reward](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/rangga-jakti/crack128-factorer/reward.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)

Factors up to 128 integers below 2^62 in pure Python 3.13, built for
least CPU time. Each number goes through three stages: chunked
primorial gcd strips every prime factor up to 1000 in a handful of gcd
calls, a deterministic Miller-Rabin test with the seven bases proven
for all numbers below 2^64 settles primality (strong pseudoprimes and
Carmichael numbers included), and Pollard-Brent with a batched gcd
every 128 steps splits the hard remainder. Prime squares are caught
with `isqrt` before rho sees them, repeated inputs are factored once,
and the seeds are fixed so every run writes the same bytes.

## Run

The grader mounts one case at `/input/<id>.in`; the program writes the
sorted prime factors, one line per number, to `/output/<id>.out`.
Locally, `MAKEFUN_INPUT_DIR` and `MAKEFUN_OUTPUT_DIR` override those
folders:

```sh
python3 -P -s main.py
```
