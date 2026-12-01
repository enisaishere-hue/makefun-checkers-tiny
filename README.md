# makefun-checkers-tiny

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/enisaishere-hue/makefun-checkers-tiny/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/enisaishere-hue/makefun-checkers-tiny/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in a single 4 KB Python file, built for make.fun's "The strongest checkers engine in 4 KB of Python" bounty. It plays English draughts against the house ladder through the trial env: alpha-beta search with iterative deepening to a fixed node budget, a transposition table, history move ordering, capture quiescence, and an evaluation of material, advancement, back-rank guards and king centralisation. Deterministic: no clock, no unseeded randomness, so a replay plays the same moves.

## Run it

```sh
MAKEFUN_ENV_URL=http://localhost:8080 python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=aqist&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
