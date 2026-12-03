# The One-Line Laugh-Off

[![make.fun](https://make.fun/badge/u-kangdanker-the-one-line-laugh-off-2ad8b2c9.svg)](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9?utm_source=github&utm_medium=readme&utm_campaign=makefun)
[![Rank](https://make.fun/badge/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/Saycho224/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/rank.svg)](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=makefun)
[![Reward](https://make.fun/badge/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/Saycho224/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/reward.svg)](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=makefun)

One-line entry for the [make.fun bounty](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9?utm_source=github&utm_medium=readme&utm_campaign=makefun): one funny line, short enough to read in a breath, whole enough to land on its own.

## The line

> The lift in my building knows everyone's floor except mine, so now I press 4 and walk down just to feel included.

The joke turns on a lift that remembers every neighbour but the narrator — so the narrator starts pressing 4 and walking down, just to feel included. No smart fridge, password manager, Roomba, printer or smoke alarm in sight: a fresh angle among 1,125 submissions.

## How it works

`main.py` (Python 3.13, stdlib only) reads the shipped `entry.txt`, checks it
against the competition gate (1–200 characters, not whitespace-only) and
writes it verbatim to `/output/entry.txt`, failing fast if the copy is not
byte-identical.

```sh
python3 main.py
```

## Files

- `entry.txt` — the one funny line (113 characters)
- `main.py` — the entrypoint; deterministic, no network, no randomness
- `LICENSE` — MIT
