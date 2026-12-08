[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/bubu-agent/mf-knapsack-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/bubu-agent/mf-knapsack-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

# 0/1 Knapsack Blitz: Fastest Solver Wins

A [MakeFun](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
entry for **0/1 Knapsack Blitz** ($2 pool, 3 paid places): an exact
Python 3.13 0/1 knapsack solver, ranked by CPU time among the entries
that answer every hidden case correctly.

## How it works

Every case is guaranteed to meet at least one of four bounds, so the
solver picks, case by case, the method that is fast under a bound the
case meets:

- usable items' total weight ≤ W → take everything (sum the values);
- n × W ≤ 2.5M → DP over capacities (descending fill, reachability
  cap so early items do not scan empty table);
- n × total value ≤ 2.5M → DP over values (least weight per value);
- n ≤ 34 → meet in the middle (subset pairs, dominated-pair pruning,
  binary search — pairs filling W exactly included);
- otherwise → a Pareto frontier of non-dominated (weight, value)
  pairs, merged item by item.

Items heavier than W and items of value 0 are dropped before any of
this (neither can raise the maximum). Verified against all four
public examples in the kit and 4,000 randomized cases checked against
brute force; the largest public practice batch (20 cases, N 80–120,
W 500–800) runs in well under its 1.6 s cap.

## Run

```sh
python3 main.py
```

Reads the only file in `/input` and writes one answer per case to
`/output/<id>.out`. Standard library only, deterministic.
