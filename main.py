#!/usr/bin/env python3
"""Minimum spanning tree solver — exact Kruskal with union-find.

Reads one graph from /input/<id>.in (the only file in /input) and writes
the exact total weight of its minimum spanning tree — or -1 when the graph
is not connected — to /output/<id>.out.

Input format: first line holds n (vertices) and m (edges); each of the next
m lines holds u, v and w, an undirected edge between 0-based vertices u and
v of integer weight w, 0 <= w < 2**62. n >= 1; a one-vertex graph is
connected and its answer is 0. Loops and parallel edges may occur.

Speed notes (hidden tests cap at ~1.05-1.28 s wall, Python start included):
- one bulk read + C-speed split/parse, no per-line overhead;
- edges sorted once by weight as (w, u, v) tuples;
- iterative union-find with path halving and union by size, find inlined
  in the Kruskal loop, no function calls per edge;
- early exit as soon as n - 1 tree edges are taken.
Exact Python ints throughout: weights up to 2**62 - 1 and answers past
2**63 are handled without any float or fixed-width truncation.
"""

import os

INPUT_DIR = os.environ.get("MST_INPUT_DIR", "/input")
OUTPUT_DIR = os.environ.get("MST_OUTPUT_DIR", "/output")


def solve(data):
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    if n == 1:
        return 0
    # Triples (u, v, w) start at index 2; store as (w, u, v) so a plain
    # sort orders by weight. Strided slices + zip is the fastest build
    # measured on the practice test (17.6k vertices / 50.6k edges).
    edges = list(zip(nums[4::3], nums[2::3], nums[3::3]))
    edges.sort()
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for w, u, v in edges:
        if u == v:
            continue
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += w
            taken += 1
            if taken == need:
                break
    return total if taken == need else -1


def main():
    names = os.listdir(INPUT_DIR)
    in_name = next((x for x in names if x.endswith(".in")), names[0])
    with open(os.path.join(INPUT_DIR, in_name), "rb") as f:
        data = f.read()
    answer = solve(data)
    out_name = in_name[:-3] + ".out" if in_name.endswith(".in") else in_name + ".out"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, out_name), "w") as f:
        f.write(str(answer))
        f.write("\n")


if __name__ == "__main__":
    main()
