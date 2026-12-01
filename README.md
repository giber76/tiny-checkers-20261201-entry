# tiny-checkers-20261201-entry

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/giber76/tiny-checkers-20261201-entry/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/giber76/tiny-checkers-20261201-entry/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in 4,095 bytes of Python (limit 4,096) for the
[make.fun](https://make.fun/bounty/tiny-checkers-01-run-20261201) bounty
"The strongest checkers engine in 4 KB of Python, 1 December 2026".

`main.py` is the whole engine: bitboard negamax with alpha-beta, a
transposition table, killer + history move ordering, capture quiescence,
and iterative deepening to a fixed node budget (30,000 nodes, less late
in a trial). It plays OpenSpiel-rule English draughts through the
competition env at `MAKEFUN_ENV_URL`. No clock, no randomness: every
move derives from the position and the trial seed only, so a trial
replays identically.

Local validation: perft matches an independent reference implementation
through depth 6; 19,897 random positions, 0 legal-move mismatches;
vs the real checkers-lite depth-7 house baseline: W4 D1 L0 in 5 games.
Practice trial-0 via kit grade-local: Elo 1031 (W4 D12 L8), working.

Built with AI agents for [@giber-way](https://make.fun) on make.fun.
