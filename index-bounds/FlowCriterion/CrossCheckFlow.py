# SPDX-License-Identifier: MIT
"""Optional independent stress cases for flow.py. Python 3.10+.

Use 'python -B CrossCheckFlow.py'.
Only the Python standard library is required.
"""
from itertools import combinations
from pathlib import Path
from random import Random
import sys

if not __debug__:
    raise SystemExit("Assertions required")

if len(sys.argv) > 1:
    sys.path.insert(0, str(Path(sys.argv[1]).resolve()))
else:
    sys.path.insert(0, str(Path(__file__).resolve().parent))
from flow import color, flow_test, parts


def positive_networks():
    rng = Random(140)
    count = 0
    for h in (6, 8, 10):
        # Ring plus a perfect matching on it. All edges are marked
        # subdivision points. Some matching edges may parallel ring edges.
        for _ in range(40):
            p = list(range(h))
            rng.shuffle(p)
            edges = [(i, (i+1) % h) for i in range(h)] + list(zip(p[::2], p[1::2]))
            trees = [({i: 0}, []) for i in range(h)]
            marks = set(range(len(edges)))
            for s, (i, j) in enumerate(edges):
                trees[i][1].append((i, s))
                trees[j][1].append((j, s))
            for k in range(1, h+1):
                for subset in combinations(range(h), k):
                    q = sum(i in subset or j in subset for i, j in edges)
                    w = sum((i in subset) != (j in subset) for i, j in edges)
                    assert q + 4*w >= 9
            assert flow_test(trees, marks, marks)
            count += 1
    print("Positive small networks:", count)


def path_example(t, rng):
    """One long odd tree. Its two ends share a single external vertex."""
    assert t >= 3 and t % 2
    g = []
    S, Q = set(), []

    def vertex():
        g.append(set())
        return len(g)-1

    def edge(a, b):
        assert a != b and b not in g[a]
        g[a].add(b)
        g[b].add(a)

    def mark(a, b):
        s = vertex()
        S.add(s)
        Q.append(s)
        edge(a, s)
        edge(b, s)

    path = [vertex() for _ in range(t)]
    for i, j in zip(path, path[1:]):
        edge(i, j)
    parents = []
    for neigh in [[path[0], path[-1]]] + [[i] for i in path]:
        s = vertex()
        S.add(s)
        for i in neigh:
            edge(i, s)
        for _ in range(3-len(neigh)):
            p = vertex()
            parents.append(p)
            edge(p, s)
    assert len(parents) == 2*t+1

    rim = []
    for i in parents:
        for _ in range(2):
            j = vertex()
            mark(i, j)
            rim.append(j)
    rng.shuffle(rim)
    for i, j in zip(rim, rim[1:]+rim[:1]):
        mark(i, j)
    assert len(Q) == 4*len(parents)
    rng.shuffle(Q)
    for i in range(0, len(Q), 4):
        a, b = vertex(), vertex()
        edge(a, b)
        for j, v in enumerate(Q[i:i+4]):
            edge(v, a if j < 2 else b)
    return g, S, set(Q)


def check_paths():
    rng = Random(2026)
    count = 0
    for t in (3, 5, 7, 9, 13, 25, 51):
        for _ in range(6):
            g, S, Q = path_example(t, rng)
            assert all(len(nb) == 3 for nb in g)
            assert all(g[v].isdisjoint(g[u]) for v in range(len(g)) for u in g[v])
            trees, pairs, marks = parts(g, S)
            assert marks == Q and len(pairs) == 2*t+1
            special = [(b, links) for b, links in trees if len(b) > 1]
            assert len(special) == 1 and len(special[0][0]) == t
            links = special[0][1]
            assert len(links) == t+2 and len({s for _, s in links}) == t+1
            weights = color(g, S)
            assert weights is not None
            expected_edges = {(v, u) for v, nb in enumerate(g) for u in nb if u > v}
            assert set(weights) == expected_edges
            d = [0]*len(g)
            for (i, j), w in weights.items():
                assert w in (0, 1)
                d[i] += w
                d[j] += w
            assert all(d[i] != d[j] for i, j in expected_edges)
            assert {v for v, x in enumerate(d) if x in (0, 3)} == S
            count += 1
    print("Odd-path tests with a repeated contact:", count)


if __name__ == "__main__":
    positive_networks()
    check_paths()
