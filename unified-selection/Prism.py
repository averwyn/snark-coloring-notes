"""Exhaustive check for the pentagonal prism example in Crossing.md.

Uses only Python's standard library.  This check is independent of the hand
proof and is not needed by either positive theorem.
"""
from itertools import product

n = 5
top = tuple(range(n))
bottom = tuple(range(n, 2 * n))
vertices = top + bottom
edges = [(row[i], row[(i + 1) % n]) for row in (top, bottom) for i in top]
edges += list(zip(top, bottom))
adj = {v: set() for v in vertices}
for a, b in edges:
    adj[a].add(b)
    adj[b].add(a)
assert all(len(adj[v]) == 3 for v in vertices)
assert all(not adj[a] & adj[b] for a, b in edges)


def connected(nodes, omitted=None):
    unseen = set(nodes)
    stack = [unseen.pop()]
    while stack:
        a = stack.pop()
        for b in adj[a] & unseen:
            if {a, b} != omitted:
                stack.append(b)
                unseen.remove(b)
    return not unseen


def uncut(p):
    return [(a, b) for a, b in edges if p[a] == p[b]]


def valid(bits):
    sums = [0] * len(vertices)
    for (a, b), bit in zip(edges, bits):
        sums[a] += bit
        sums[b] += bit
    return all(sums[a] != sums[b] for a, b in edges)


def check():
    assert connected(vertices)
    assert all(connected(vertices, set(e)) for e in edges)
    p = tuple(map(int, "0010111010"))
    matching = uncut(p)
    assert len(matching) == min(len(uncut(q)) for q in product(range(2), repeat=10)) == 2
    terminals = {v for e in matching for v in e}
    assert len(terminals) == 4
    cross = [(a, b) for a, b in edges if {a, b} <= terminals and p[a] != p[b]]
    assert len(cross) == 2 and len({v for e in cross for v in e}) == 4
    h = set(vertices) - terminals
    assert connected(h) and min(len(adj[v] & h) for v in h) == 2
    assert all(connected(h, set(e)) for e in edges if set(e) <= h)
    cycle = top + bottom[::-1]
    cycle_edges = {frozenset((cycle[i - 1], cycle[i])): i % 2 for i in vertices}
    colors = [cycle_edges.get(frozenset(e), 2) for e in edges]
    for v in vertices:
        assert {c for e, c in zip(edges, colors) if v in e} == {0, 1, 2}
    count = sum(valid(bits) for bits in product(range(2), repeat=len(edges)))
    assert count == 0
    print("Cuts checked: 1024. Minimum uncut edges: 2. Terminal crossings: 2.")
    print("Triangle-free and bridgeless. Connected bridgeless remainder, minimum degree 2.")
    print("Proper 3-edge-coloring verified. Valid binary weightings: 0 of 32768.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to enable checks.")
    check()

