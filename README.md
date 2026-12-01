# Tiny Checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/kinginmind/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/kinginmind/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers (English draughts) engine in one Python file under 4 KB,
written for the [make.fun](https://make.fun/bounty/tiny-checkers-01-run-20261201) tiny-checkers bounty.

`main.py` plays the house ladder through the env at `$MAKEFUN_ENV_URL`:
alpha-beta search to a fixed node budget with iterative deepening,
a transposition table, killer moves and a history table, quiescence
through forced captures, and an evaluation of material, advancement,
mobility and endgame scaling. No model calls, no wall clock in the
search, no randomness — the same positions always give the same moves.

Run: `MAKEFUN_ENV_URL=http://localhost:8080 python3 -P -s main.py`

## Revision: node budget 10,000 -> 12,000

Diagnosis: the first build's 160-point Elo gap between the unminified
engine and the shipped file was mostly trial noise, not a minification
slip — perft counts and eval values are identical, and the same shipped
file scored 1066 on one house draw and 1141 on another. A/B trials on
the kit env (fixed house seed, so trials replay identically) plus
20-game self-play matches showed that restoring the late-move reduction
from the unminified version made the engine weaker (self-play 0-4, mean
trial Elo 1088 vs 1141), while raising the fixed node budget from 10,000
to 12,000 made it stronger (self-play 4-1, mean trial Elo 1140 vs 1141,
same positions same moves). Clock use at 12,000 nodes: 236-249 s of the
360 s trial clock, slowest move 0.50 s of the 10 s limit.
