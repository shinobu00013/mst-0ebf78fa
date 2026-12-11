"""Minimum spanning tree solver.

Reads one weighted undirected graph and writes the weight of its
minimum spanning tree, or -1 when the graph is disconnected.

File contract (per the competition rules): the single case file lives
in /input as <id>.in; the answer goes to /output/<id>.out as one
line holding the exact integer total. Standard input and standard
output are not used.

Method: Kruskal's algorithm. Edges are ordered by weight and taken
in that order whenever they join two different components, tracked
by a disjoint-set union structure with path halving and union by
size. All arithmetic uses Python integers, so totals larger than
2**63 stay exact.
"""

import os

INPUT_DIR = "/input"
OUTPUT_DIR = "/output"


def find_case_file():
    """Return the name of the one .in file inside the input folder."""
    for name in os.listdir(INPUT_DIR):
        if name.endswith(".in"):
            return name
    raise FileNotFoundError("no .in case file in " + INPUT_DIR)


def solve(data):
    """Return the MST total weight for the graph encoded in data.

    data holds ASCII integers: n and m first, then m triples
    (u, v, w). Vertices are numbered from 0. Returns -1 when the
    vertices cannot all be joined.
    """
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    if len(nums) < 2 + 3 * m:
        raise ValueError("case file ends before all edges are given")
    if n <= 1:
        return 0
    if m == 0:
        return -1

    us = nums[2::3]
    vs = nums[3::3]
    ws = nums[4::3]
    edges = sorted(zip(ws, us, vs))

    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1

    for w, u, v in edges:
        # find the root of u, halving the path on the way up
        while parent[u] != u:
            parent[u] = parent[parent[u]]
            u = parent[u]
        ru = u
        # find the root of v the same way
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        rv = v
        if ru == rv:
            continue
        # attach the smaller tree under the larger one
        if size[ru] < size[rv]:
            ru, rv = rv, ru
        parent[rv] = ru
        size[ru] += size[rv]
        total += w
        taken += 1
        if taken == need:
            break

    if taken != need:
        return -1
    return total


def main():
    case_name = find_case_file()
    case_id = case_name[:-3]
    with open(os.path.join(INPUT_DIR, case_name), "rb") as handle:
        data = handle.read()
    answer = solve(data)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    out_path = os.path.join(OUTPUT_DIR, case_id + ".out")
    with open(out_path, "w") as handle:
        handle.write(str(answer) + "\n")


if __name__ == "__main__":
    main()
