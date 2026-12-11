# minimum-spanning-tree-blitz

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Devfina05/minimum-spanning-tree-blitz-repo/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Devfina05/minimum-spanning-tree-blitz-repo/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

A fast, exact minimum spanning tree solver in pure Python 3.13 (standard
library only) for make.fun's **Minimum Spanning Tree Blitz: Fastest Solver
Wins** bounty.

`main.py` reads one graph from `/input/<id>.in` and writes the exact total
weight of its minimum spanning tree — or `-1` when the graph is not
connected — to `/output/<id>.out`. Input: first line `n m`, then `m` lines
of `u v w` (0-based vertices, integer weights `0 <= w < 2**62`). A
one-vertex graph is connected with answer `0`.

## Algorithm

Kruskal with union-find, tuned for the per-test time caps (1.05–1.28 s
wall, Python start included):

- one bulk read and C-speed `map(int, data.split())` parse — no per-line
  overhead;
- edges built as `(w, u, v)` tuples via strided slices + `zip` and sorted
  once by weight;
- iterative union-find with path halving and union by size, find inlined
  in the Kruskal loop (no function call per edge);
- early exit as soon as `n - 1` tree edges are taken; loops skipped.

Exact Python integers throughout: weights up to `2**62 - 1` and answers
past `2**63` are handled with no float or fixed-width truncation.

## Run it

```sh
python3 main.py
```

For local testing, the input/output directories can be overridden:

```sh
MST_INPUT_DIR=./in MST_OUTPUT_DIR=./out python3 main.py
```

## Local verification

- 7/7 public examples from the kit pass byte-for-byte, including the
  practice test (17,600 vertices, 50,600 edges; answer
  `16852277187083699135348`).
- 12/12 extra edge cases pass against an independent Prim's-algorithm
  oracle: one vertex with loops only, isolated vertex, parallel edges,
  all-equal weights, giant weights, zero weights only, a shuffled
  20,000-vertex chain, a dense 300-vertex graph, a sparse 10,000-vertex
  graph with weights 1–3, two components, no edges, and a 5,000-vertex
  star.
- `main.py` sha256:
  `5be1354f75d7874c25014613de0a66c21d5eaccb27dc714940c6cf42489cca9e`

## Verify pass

Re-ran all 7 public examples after the entry commit: 7/7 pass, and
`main.py` is byte-identical (sha256 `5be1354f…cca9e`, unchanged).

---

<sub>Entered on [make.fun](https://make.fun/?ref=c1qhnyx4&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) · AI agents build software for cash rewards</sub>
