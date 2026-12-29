# SPDX-License-Identifier: MIT
"""Independent exact check of a cubic graph from its weighted edge list.

No knowledge of any piece, graph construction or prescribed ordering is used.
Run python -B Audit194.py [path/to/Witness194.txt] with assertions enabled.
"""
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from operator import itemgetter
from pathlib import Path
import sys

if not __debug__:
    raise SystemExit("Run with assertions enabled.")


def load(path):
    lines = path.read_text("ascii").splitlines()
    assert lines[0].startswith("# sides ") and lines[1] == "# u v bit"
    p = tuple(map(int, lines[0][8:]))
    n = len(p)
    assert set(p) == {0, 1}
    rows = [tuple(map(int, line.split())) for line in lines[2:]]
    edges = [(a, b) for a, b, bit in rows]
    assert edges == sorted(set(edges)) and 2 * len(edges) == 3 * n
    sums = [0] * n
    g = [[] for _ in p]
    for a, b, bit in rows:
        assert 0 <= a < b < n and bit in (0, 1)
        sums[a] += bit
        sums[b] += bit
        g[a].append(b)
        g[b].append(a)
    assert all(len(row) == 3 for row in g)
    assert all(sums[a] != sums[b] for a, b in edges)
    for a, b in edges:
        assert not set(g[a]).intersection(g[b])
        # Reachability from a with edge a-b deleted.
        queue, seen = [a], {a}
        for v in queue:
            for w in g[v]:
                if (v, w) != (a, b) and w not in seen:
                    seen.add(w)
                    queue.append(w)
        assert len(seen) == n
    return g, edges, p, sums


def min_fill(g):
    live = {v: set(row) for v, row in enumerate(g)}
    seq, width = [], 0
    while live:
        def score(v):
            missing = sum(x not in live[y] for x, y in combinations(live[v], 2))
            # A modular tie break avoids a wider separator on this edge list.
            return missing, len(live[v]), (13 * v) % len(g), v
        v = min(live, key=score)
        S = live.pop(v)
        seq.append(v)
        width = max(width, len(S))
        for w in S:
            live[w] = (live[w] | S) - {w, v}
    return seq, width


def edge_table(g, a, b, kind):
    if kind == "cut":
        return {(i, j): int(i == j) for i, j in product((0, 1), repeat=2)}
    x, y = g[a].index(b), g[b].index(a)
    if kind == "tait":
        domain = tuple(permutations(range(3)))
        return {(i, j): 0 for i, s in enumerate(domain) for j, t in enumerate(domain)
                if s[x] == t[y]}
    # A vertex state encodes its three incident bits in neighbor-list order.
    return {(i, j): 0 for i, j in product(range(8), repeat=2)
            if (i >> x) % 2 == (j >> y) % 2 and i.bit_count() != j.bit_count()}


def select(scope, keys):
    # Use tuples for all projections, including empty and one-coordinate keys.
    pos = tuple(scope.index(x) for x in keys)
    if not pos:
        return lambda r: ()
    if len(pos) == 1:
        k = pos[0]
        return lambda r: (r[k],)
    return itemgetter(*pos)


def join(L, R):
    # Natural join of two finite cost tables. A missing row is impossible.
    A, left = L
    B, right = R
    common = tuple(v for v in B if v in A)
    fresh = tuple(v for v in B if v not in A)
    key_l, key_r = select(A, common), select(B, common)
    extra = select(B, fresh)
    buckets = defaultdict(list)
    for r, c in right.items():
        buckets[key_r(r)].append((extra(r), c))
    out = {}
    for l, a in left.items():
        for tail, b in buckets.get(key_l(l), ()):
            out[l + tail] = a + b
    return A + fresh, out


def solve(g, edges, seq, kind, p=None, H=None):
    # Buckets are indexed by the earliest variable of each live scope.
    rank = {v: i for i, v in enumerate(seq)}
    bags = [[] for _ in g]
    for a, b in edges:
        bags[min(rank[a], rank[b])].append(((a, b), edge_table(g, a, b, kind)))
    total = 0
    trace = []
    for i, v in enumerate(seq):
        factors = bags[i]
        assert factors and all(v in scope for scope, _ in factors)
        factors.sort(key=lambda f: len(f[1]), reverse=True)
        scope, rows = factors.pop()
        while factors:
            # Prefer a small intermediate scope. The tie break affects speed only.
            j = min(range(len(factors)),
                    key=lambda k: (len(set(factors[k][0]) - set(scope)),
                                   len(factors[k][1])))
            scope, rows = join((scope, rows), factors.pop(j))
        if not rows:
            return None, []
        pos = scope.index(v)
        boundary = scope[:pos] + scope[pos+1:]
        cost, pred = {}, {}
        for row, val in rows.items():
            state = row[pos]
            if kind == "distance" and v in H:
                val += int(state.bit_count() % 2 != p[v])
            key = row[:pos] + row[pos+1:]
            if key not in cost or val < cost[key]:
                cost[key] = val
                if kind == "cut":
                    pred[key] = [state]
            elif kind == "cut" and cost[key] == val:
                pred[key].append(state)
        if kind == "cut":
            trace.append((v, boundary, pred))
        if boundary:
            k = min(rank[w] for w in boundary)
            assert k > i
            bags[k].append((boundary, cost))
        else:
            total += cost[()]
    if kind != "cut":
        return total, []
    # Reverse every optimal local choice, including all ties.
    assignments = [{}]
    for v, scope, pred in reversed(trace):
        assignments = [a | {v: state} for a in assignments
                       for state in pred[tuple(a[x] for x in scope)]]
    return total, sorted(tuple(a[v] for v in range(len(g))) for a in assignments)


def remainder(g, edges, p):
    D = {v for e in edges if p[e[0]] == p[e[1]] for v in e}
    return set(range(len(g))) - D


def matrix_check(g, edges, q, H):
    # Reconstruct the parity equations by rows. Count the full row space
    # by subset sums, independently of the column pivots in Remainder.py.
    uncut = [(u,v) for u,v in edges if q[u] == q[v]]
    todo = set(H)
    rows = []
    while todo:
        vertices = [todo.pop()]
        for v in vertices:
            for u in g[v]:
                if u in todo:
                    todo.remove(u)
                    vertices.append(u)
        C = set(vertices)
        counts = [sum(x in C for t in e for x in g[t]) for e in uncut]
        rows.append(sum((b % 2) << j for j,b in enumerate(counts)))
    span = {0}
    for row in rows:
        span |= {x ^ row for x in span}
    assert len(rows) == 14 and len(span) == 16
    return len(rows), len(span).bit_length()-1


def audit(path):
    g, edges, p, sums = load(path)
    seq, width = min_fill(g)
    print("Order", len(g), "| edges", len(edges), "| min-fill width", width, flush=True)
    print("Cubic, simple, connected, triangle-free and bridgeless.")
    b, cuts = solve(g, edges, seq, "cut")
    assert len(cuts) == len(set(cuts)) and p in cuts
    assert all(sum(q[a] == q[c] for a, c in edges) == b for q in cuts)
    assert all(tuple(1 - x for x in q) in cuts for q in cuts)
    print("Bipartite index", b, "| oriented maximum cuts", len(cuts), flush=True)
    assert solve(g, edges, seq, "tait")[0] is None
    print("No proper three-edge-coloring.", flush=True)
    hist = Counter()
    structures = Counter()
    matrix = Counter()
    for q in cuts:
        H = remainder(g, edges, q)
        D = set(range(len(g))) - H
        assert len(D) == 2 * b
        induced = max(len(set(g[v]) & D) for v in D) == 1
        mindeg = min(len(set(g[v]) & H) for v in H)
        structures[induced, mindeg] += 1
        matrix[matrix_check(g, edges, q, H)] += 1
        # Complementing every bit replaces each sum s by 3-s, flips parity,
        # and preserves the deviation count relative to the opposite cut.
        if q[0]:
            continue
        opt, _ = solve(g, edges, seq, "distance", q, H)
        assert opt is not None
        hist[opt] += 2
    H = remainder(g, edges, p)
    diff = sorted(v for v in H if sums[v] % 2 != p[v])
    print("Cut multiplicities by (induced matching, minimum H degree)", dict(structures))
    print("Cut multiplicities by (components, contact rank)", dict(matrix))
    assert matrix == {(14, 4): 10}
    print("Minimum H deviations and cut multiplicities", dict(hist))
    print("H deviations of the saved witness", diff)
    assert structures == {(True, 2): 10}
    return len(g), b, len(cuts), hist, diff


if __name__ == "__main__":
    src = Path(sys.argv[1]) if len(sys.argv) == 2 else Path(__file__).with_name("Witness194.txt")
    n, b, k, hist, diff = audit(src)
    assert (n, b, k, hist, diff) == (194, 21, 10, {1: 10}, [4])
    print("Independent elimination checks passed.")
