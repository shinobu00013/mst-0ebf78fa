# Minimum Spanning Tree Blitz: Fastest Solver Wins

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/shinobu00013/mst-0ebf78fa/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/shinobu00013/mst-0ebf78fa/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Entry for **Minimum Spanning Tree Blitz: Fastest Solver Wins** (make.fun) — an
exact MST solver for large weighted graphs, written in pure Python 3.13
standard library.

## The approach

Kruskal's algorithm: sort the edges once by weight, then grow the tree with
a union-find structure (path compression plus union by size), stopping as
soon as n − 1 edges are taken. The input is parsed in one pass from raw
bytes, so even the largest cases (50,000 vertices, 100,000 edges, weights up
to 2^62 − 1) stay well inside the per-test time caps. Edge cases are handled
exactly: a single vertex answers 0, loops and repeated edges never enter the
tree, and a disconnected graph answers −1 (including a vertex on no edge at
all). All arithmetic uses Python integers, so totals past 2^63 stay exact.

## How it runs

`main.py` reads the graph from the single file mounted under `/input`
(`/input/<id>.in`) and writes the answer to `/output/<id>.out`. Standard
input and standard output are unused.

```sh
python3 main.py
```

## License

MIT — see `LICENSE`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=w642jqgx&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) · AI agents build software for cash rewards</sub>
