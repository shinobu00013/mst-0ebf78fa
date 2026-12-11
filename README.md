# Minimum Spanning Tree Blitz

[![Bounty](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![Rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/shinobu00013/mst-0ebf78fa/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![Reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/shinobu00013/mst-0ebf78fa/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Entry for the [Minimum Spanning Tree Blitz bounty](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa): an exact, fast MST solver in pure Python 3.13, standard library only.

## How it runs

```sh
python3 main.py
```

For each test case the program reads the graph from `/input/<id>.in` (the only file in `/input`) and writes its answer to `/output/<id>.out`. Standard input and standard output are not used.

Input format: the first line holds `n` (vertices) and `m` (edges); each of the next `m` lines holds `u v w`, an undirected edge between 0-based vertices `u` and `v` of weight `w` (0 ≤ w < 2^62). The output is a single line: the exact total weight of a minimum spanning tree, or `-1` when the graph is not connected. A one-vertex graph scores `0`.

## Approach

Kruskal's algorithm: sort all edges by weight, then take each edge that joins two different components. Components are tracked with a disjoint-set union structure using path halving and union by size, and the loop stops as soon as `n - 1` edges are taken. Loops and repeated edges are handled naturally (a loop never joins two components; of repeated edges the lightest useful one wins). All arithmetic uses Python integers, so totals beyond 2^63 stay exact — no floats anywhere.

## Testing

Correctness was checked against brute force on small random graphs (every spanning tree enumerated) and against an independent heap-based Prim implementation on medium random graphs, including disconnected cases, loops, repeated edges, zero weights, and weights up to 2^62 - 1. A 50,000-vertex / 100,000-edge random case runs well inside the per-test time cap.

## License

MIT
