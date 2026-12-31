# SPDX-License-Identifier: MIT
"""Read the text certificates without importing the constructor or either linear solver."""
from collections import Counter
from itertools import combinations, product
from pathlib import Path
import argparse

ROOT = Path(__file__).resolve().parent
if not __debug__:
    raise RuntimeError("Run without -O or -OO.")


def read():
    side, *rows = (ROOT / "Witness120.txt").read_text(encoding="ascii").splitlines()
    p = list(map(int, side))
    assert len(p) == 120 and set(p) == {0, 1} and sum(p) == 59
    edges = {}
    sums = [0] * len(p)
    adj = [set() for _ in p]
    for row in rows:
        u, v, w = map(int, row.split())
        assert 0 <= u < v < len(p) and (u, v) not in edges and w in (0, 1)
        edges[u, v] = w
        sums[u] += w
        sums[v] += w
        adj[u].add(v)
        adj[v].add(u)
    assert len(edges) == 180 and all(len(A) == 3 for A in adj)
    assert all(not (adj[u] & adj[v]) for u, v in edges)
    assert all(sums[u] != sums[v] for u, v in edges)
    M = {(u, v) for u, v in edges if p[u] == p[v]}
    T = {v for e in M for v in e}
    bad = {v for v, x in enumerate(sums) if x % 2 != p[v]}
    assert bad == {58, 61, 68} and bad <= T
    assert len(M) == 11 and len(T) == 22
    assert all(len(adj[v] & T) == 1 for v in T)
    assert all(len(A & T) <= 1 for A in adj)

    def parts(V, skip=None):
        remaining = set(V)
        while remaining:
            start = remaining.pop()
            reached = {start}
            stack = [start]
            while stack:
                x = stack.pop()
                for y in adj[x] & remaining:
                    if {x, y} == skip:
                        continue
                    reached.add(y)
                    remaining.remove(y)
                    stack.append(y)
            yield reached

    V = set(range(len(p)))
    H = sorted(parts(V - T), key=min)
    assert list(map(len, H)) == [6, 6, 57, 12, 12, 5]
    for S in [V] + H:
        assert len(list(parts(S))) == 1
        for u, v in edges:
            if {u, v} <= S:
                assert len(list(parts(S, {u, v}))) == 1
    images = {(0,) * 6}
    for u, v in M:
        col = tuple(len((adj[u] | adj[v]) & K) % 2 for K in H)
        images |= {tuple(a ^ b for a, b in zip(z, col)) for z in images}
    assert len(images) == 16 and all(z[0] == z[1] and sum(z) % 2 == 0 for z in images)
    print("Independent read: cubic, simple, triangle-free, bridgeless. Six components, rank 4.")
    print("All 180 sum comparisons pass. Exceptions at terminals", *sorted(bad))
    load = Counter()
    total = 0
    cycles = (ROOT / "Packing120.txt").read_text(encoding="ascii").splitlines()
    assert len(cycles) == 32
    for row in cycles:
        numerator, *cycle = map(int, row.split())
        assert numerator > 0 and len(set(cycle)) == len(cycle) >= 3 and len(cycle) % 2
        hits = 0
        for i, x in enumerate(cycle):
            e = tuple(sorted((cycle[i-1], x)))
            assert e in edges
            hits += int(e in M)
            load[e] += numerator
        assert hits == 1
        total += numerator
    assert len(load) == 124 and max(load.values()) == 4 and total == 4 * len(M)
    assert all(load[e] == 4 for e in M)
    print("Independent packing check: 32 odd cycles, weight 44/4. Maximum cut size", len(edges)-len(M))
    return p, list(edges)


def sat(p, E):
    from pysat.solvers import Solver
    from pysat.card import CardEnc

    inc = [[] for _ in p]
    for j, (u, v) in enumerate(E, 1):
        inc[u].append(j)
        inc[v].append(j)
    n, m = len(p), len(E)
    answer = {True: "SAT", False: "UNSAT"}
    for bound in (10, 11):
        with Solver(name="g4") as solver:
            solver.add_clause([1])  # interchange the shores if necessary
            for j, (u, v) in enumerate(E, 1):
                solver.add_clause([u+1, v+1, n+j])
                solver.add_clause([-u-1, -v-1, n+j])
            solver.append_formula(CardEnc.atmost(range(n+1, n+m+1), bound=bound).clauses)
            ok = solver.solve()
            assert ok == (bound == 11)
            print("At most", bound, "uncut edges:", answer[ok])

    def color(j, t):
        return 3*j - t  # for t in 0,1,2

    with Solver(name="g4") as solver:
        for j in range(1, m+1):
            solver.add_clause([color(j, t) for t in range(3)])
        for I in inc:
            for a, b in combinations(I, 2):
                for t in range(3):
                    solver.add_clause([-color(a, t), -color(b, t)])
        for t, j in enumerate(inc[0]):
            solver.add_clause([color(j, t)])  # colors may be permuted
        ok = solver.solve()
        assert not ok
        print("Proper three-edge-coloring:", answer[ok])

    def block(flat, bits):
        return [(-j if b else j) for j, b in zip(flat, bits)]

    for bound in (2, 3):
        with Solver(name="g4") as solver:
            for j, (u, v) in enumerate(E, 1):
                other = [a for a in inc[u] + inc[v] if a != j]
                assert len(set(other)) == 4
                for bits in product((0, 1), repeat=4):
                    if bits[0]+bits[1] == bits[2]+bits[3]:
                        solver.add_clause(block(other, bits))
            for v, I in enumerate(inc):
                for bits in product((0, 1), repeat=3):
                    if sum(bits) % 2 != p[v]:
                        solver.add_clause(block(I, bits) + [m+1+v])
            solver.append_formula(CardEnc.atmost(range(m+1, m+n+1), bound=bound).clauses)
            ok = solver.solve()
            assert ok == (bound == 3)
            if ok:
                positive = set(solver.get_model())
                sums = [sum(j in positive for j in I) for I in inc]
                assert all(sums[u] != sums[v] for u, v in E)
                assert sum(x % 2 != b for x, b in zip(sums, p)) == 3
            print("Distinguishing weighting with at most", bound, "exceptions:", answer[ok])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sat", action="store_true", help="also run independent CNF checks using python-sat")
    args = parser.parse_args()
    p, E = read()
    if args.sat:
        sat(p, E)

