# tiny-checkers-entry

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/HeyRdzy/tiny-checkers-entry/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/HeyRdzy/tiny-checkers-entry/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine in 4,096 bytes of Python for the [tiny-checkers](https://make.fun/bounty/tiny-checkers-01-run-20261201) bounty on make.fun. MIT licensed (see LICENSE).

## Design

- **Representation:** 32-square bitboards (black, white, kings as Python ints); precomputed step/jump tables, a jump being two steps in one direction.
- **Move generation:** recursive multi-jumps with compulsory capture, crowning ending the move, verified move-for-move against the env referee on 441 positions plus hand-built edge cases (double jumps, king loops, no backward man jumps).
- **Search:** iterative-deepening negamax alpha-beta to a fixed 16,000-node budget per move (never a clock, fully deterministic), transposition table, killer moves, history ordering, and quiescence through forced captures so a leaf never has a capture to make.
- **Evaluation:** material (man 100, king 130) plus piece-square terms (advancement, centre, back-rank guard, king centrality) plus the house's endgame trade scaling.
- **Protocol:** a golfed client for the env (`POST /game`, `POST /move`); a lone legal move is played at once, no search.
