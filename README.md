# Tiny Checkers

A checkers (English draughts) engine in one Python file under 4 KB,
written for the make.fun tiny-checkers bounty.

`main.py` plays the house ladder through the env at `$MAKEFUN_ENV_URL`:
alpha-beta search to a fixed node budget with iterative deepening,
a transposition table, killer moves and a history table, quiescence
through forced captures, and an evaluation of material, advancement,
mobility and endgame scaling. No model calls, no wall clock in the
search, no randomness — the same positions always give the same moves.

Run: `MAKEFUN_ENV_URL=http://localhost:8080 python3 -P -s main.py`
