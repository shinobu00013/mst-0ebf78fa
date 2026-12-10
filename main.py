"""Minimum spanning tree solver.

Reads the single graph file mounted under /input, computes the exact
total weight of a minimum spanning tree with Kruskal's algorithm, and
writes the answer (or -1 when the graph is disconnected) to the matching
file under /output. Standard input and standard output are unused.
"""

import os

INPUT_DIR = "/input"
OUTPUT_DIR = "/output"


def solve() -> None:
    names = os.listdir(INPUT_DIR)
    in_name = next(name for name in names if name.endswith(".in"))
    in_path = os.path.join(INPUT_DIR, in_name)
    stem = in_name[:-3]
    out_path = os.path.join(OUTPUT_DIR, stem + ".out")

    with open(in_path, "rb") as handle:
        raw = handle.read()

    nums = list(map(int, raw.split()))
    n = nums[0]
    m = nums[1]

    # Triples are (u, v, w); store them as (w, u, v) so a plain sort
    # orders edges by weight first.
    edges = [
        (nums[i + 2], nums[i], nums[i + 1])
        for i in range(2, 3 * m + 2, 3)
    ]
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
        if ru == rv:
            continue
        if size[ru] < size[rv]:
            ru, rv = rv, ru
        parent[rv] = ru
        size[ru] += size[rv]
        total += w
        taken += 1
        if taken == need:
            break

    answer = total if taken == need else -1

    with open(out_path, "w") as handle:
        handle.write(str(answer))
        handle.write("\n")


if __name__ == "__main__":
    solve()
