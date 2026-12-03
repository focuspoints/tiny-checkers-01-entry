# Tiny Checkers Engine (4 KB Python)

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![Rank](https://make.fun/badge/tiny-checkers-01-run-20261201/focuspoints/tiny-checkers-01-entry/rank.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![Reward](https://make.fun/badge/tiny-checkers-01-run-20261201/focuspoints/tiny-checkers-01-entry/reward.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)

A deterministic 8x8 English draughts engine in a single pure Python 3.13 file (`main.py`, <= 4,096 bytes, standard library only) for [make.fun tiny-checkers-01-run-20261201](https://make.fun/c/tiny-checkers-01-run-20261201).

## Approach

- **32-bit Bitboard**: represents Black, White, and King pieces as 32-bit integers with bitwise capture detection, mobility, and full multi-jump generation (compulsory captures, crowning ends move).
- **Deterministic Search**: iterative-deepening negamax with PVS, LMR, reverse futility pruning, forced-capture quiescence, transposition table, and a fixed node budget scaled solely by board features (piece count and no-capture plies, never wall clocks), with `MAKEFUN_TRIAL_SEED`-seeded tie-breaking.
- **Evaluation**: material (man 100, king 142), rank advancement, center control, king edge penalty, back-rank guard, bitwise mobility, and endgame trade-down bonus.
