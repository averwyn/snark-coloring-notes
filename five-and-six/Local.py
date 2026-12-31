# SPDX-License-Identifier: MIT
"""Small component tests. Counts are ordered representatives, not isomorphism counts."""
import argparse
from itertools import combinations, product
from collections import Counter
from Affine import eliminate


def matrices(n, m, a, b):
    # Vertex classes of sizes n,m with a,b contacts first. Within equal degrees
    # sort the lists of neighbors lexicographically on both shores.
    capacity = [2]*a + [3]*(n-a)
    sizes = [2]*b + [3]*(m-b)
    columns = []

    def extend(j, tied):
        if j == m:
            if not any(capacity):
                yield tuple(columns)
            return
        must = {i for i, t in enumerate(capacity) if t == m-j}
        if len(must) > sizes[j]:
            return
        optional = [i for i, t in enumerate(capacity) if t and i not in must]
        for add in combinations(optional, sizes[j]-len(must)):
            col = tuple(sorted(must.union(add)))
            if j and sizes[j] == sizes[j-1] and col < columns[-1]:
                continue
            if any(i in tied and i-1 not in col for i in col):
                continue
            for i in col:
                capacity[i] -= 1
            columns.append(col)
            yield from extend(j+1, {i for i in tied if (i in col) == (i-1 in col)})
            columns.pop()
            for i in col:
                capacity[i] += 1

    yield from extend(0, set(range(1, n))-{a})


def simple_test(g):
    # In this subcubic setting a bridge is equivalent to a cut vertex.
    V = set(range(len(g)))
    for v in V:
        unseen = V-{v}
        stack = [unseen.pop()]
        while stack:
            x = stack.pop()
            for y in g[x] & unseen:
                unseen.remove(y)
                stack.append(y)
        if unseen:
            return False
    return True


def partitions(S):
    # All ways to group four contacts per label and two per terminal.
    # The residual set (zero to three sites) consists of the external contacts.
    if not S:
        yield (), ()
        return
    v, *rest = S
    if len(S) % 4:
        for L, ext in partitions(rest):
            yield L, (v,)+ext
    if len(S) >= 4:
        for u in rest:
            rest1 = [x for x in rest if x != u]
            for y, z in combinations(rest1, 2):
                for L, ext in partitions([x for x in rest1 if x not in (y, z)]):
                    yield (((v, u), (y, z)),)+L, ext


def solve_piece(n, m, edges, labels, ext, inside):
    N = n+m
    p = [0]*n + [1]*m
    E = list(edges)
    for (u, v), (x, y) in labels:
        a = len(p)
        assert p[u] == p[v] == p[x] == p[y]
        p.extend([1-p[u]]*2)
        E.extend([(a, a+1), (a, u), (a, v), (a+1, x), (a+1, y)])
    inc = [[] for _ in p]
    incoming = [0]*len(p)
    for j, (x, y) in enumerate(E):
        inc[x].append(2 << j)
        inc[y].append(2 << j)
    for v in ext:
        incoming[v] = p[v]
        inc[v].append(p[v])  # an already prescribed bit
    assert all(len(I) == 3 for I in inc)
    assert (sum(p)+sum(incoming)) % 2
    rows = [sum(z) ^ b for z, b in zip(inc, p)]
    for z in list(range(N, len(p))) + inside:
        r = p.copy()
        r[z] ^= 1
        eq = rows.copy()
        eq[z] ^= 1
        for j, (x, y) in enumerate(E):
            if r[x] == r[y]:
                # The shared bit equals the parity, the two other pairs
                # are constant and have opposite values at the two ends.
                k = 2 << j
                eq.append(k ^ r[x])
                eq.append(1 ^ next(a for a in inc[x] if a != k) ^
                          next(a for a in inc[y] if a != k))
        count, w = eliminate(len(E), eq)
        if count:
            sums = incoming.copy()
            for (x, y), bit in zip(E, w):
                sums[x] += bit
                sums[y] += bit
            assert [s % 2 for s in sums] == r and all(sums[x] != sums[y] for x, y in E)
            return "terminal" if z >= N else "interior"
    raise AssertionError((n, m, edges, labels, ext))


def scan(limit):
    count = Counter()
    found = Counter()
    for total in range(4, limit+1):
        for n in range(2, total//2+1):
            m = total-n
            for a in range(n+1):
                b = a + 3*(m-n)
                if b > m or (n-a) % 2 == 0 or a % 4 + b % 4 > 3:
                    continue
                # The difference between the numbers of interior vertices on
                # the two sides is even. Interchanging the shores is harmless.
                inside = list(range(a, n)) + list(range(n+b, total))
                L = list(partitions(list(range(a))))
                R = list(partitions(list(range(n, n+b))))
                for cols in matrices(n, m, a, b):
                    edges = [(x, n+j) for j, col in enumerate(cols) for x in col]
                    g = [set() for _ in range(total)]
                    for x, y in edges:
                        g[x].add(y)
                        g[y].add(x)
                    if not simple_test(g):
                        continue
                    for (P, s), (Q, t) in product(L, R):
                        answer = solve_piece(n, m, edges, P+Q, s+t, inside)
                        count[len(P+Q), len(s+t)] += 1
                        found[answer] += 1
    print("Local checks through order", limit, "before adding local terminals")
    for (l, e), k in sorted(count.items()):
        print("local labels", l, "external contacts", e, "cases", k)
    print("total", sum(count.values()), "terminal first", found["terminal"],
          "interior first", found["interior"])
    return count


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--order", type=int, default=14)
    args = parser.parse_args()
    scan(args.order)

