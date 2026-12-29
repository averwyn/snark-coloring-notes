# SPDX-License-Identifier: MIT
"""Exhaustive check of two-contact bipartite pieces with no vertex at distance three."""
from itertools import combinations
from collections import Counter

if not __debug__:
    raise SystemExit("Assertions are required.")


def matrices(n):
    # The two contacts are row 0 and column 0. The other rows and columns
    # may be permuted independently. A lexicographically largest row-major
    # matrix in each orbit has descending noncontact rows and columns.
    rows = []
    left = [2] + [3]*(n-1)
    def rec():
        i = len(rows)
        if i == n:
            assert not any(left)
            yield tuple(rows)
            return
        # Within each equal-prefix class of noncontact columns the ones
        # must precede the zeros. No column permutations move column 0.
        ties = [j for j in range(2, n)
                if all((j-1 in row) == (j in row) for row in rows)]
        active = [j for j in range(n) if left[j]]
        mandatory = {j for j in active if left[j] == n-i}
        for r in combinations(active, 2 if i == 0 else 3):
            # For equal row weights the order of the sets of one positions
            # is the reverse of the order of the binary row strings.
            if i >= 2 and r < rows[-1]:
                continue
            if not mandatory.issubset(r):
                continue
            if any(j in r and j-1 not in r for j in ties):
                continue
            rows.append(r)
            for j in r:
                left[j] -= 1
            yield from rec()
            for j in r:
                left[j] += 1
            rows.pop()
    yield from rec()


def adjacency(matrix):
    n = len(matrix)
    g = [set() for _ in range(n*2)]
    for x, row in enumerate(matrix):
        for j in row:
            g[x].add(n+j)
            g[n+j].add(x)
    assert [len(r) for r in g] == ([2]+[3]*(n-1))*2
    return g


def components(g, allowed):
    rest = set(allowed)
    while rest:
        q = [rest.pop()]
        for x in q:
            for y in g[x] & rest:
                q.append(y)
                rest.remove(y)
        yield set(q)


def bridgeless(g):
    # In a connected subcubic graph of minimum degree 2 a cut vertex
    # exists exactly when a bridge exists.
    V = set(range(len(g)))
    return (len(list(components(g, V))) == 1
            and all(len(list(components(g, V-{v}))) == 1 for v in V))


def shallow(g, n):
    close = {0, n}
    for _ in range(2):
        close |= set().union(*(g[x] for x in close))
    return len(close) == len(g)


def witness(g, n, a, b, z):
    # X = 0,...,n-1 and Y = n,...,2n-1. Contacts receive a and b.
    # The sole changed vertex z is saturated. Its neighbors have their
    # other two bits fixed, including a boundary bit when appropriate.
    ext = {0: a, n: b}
    fixed = {}
    def edge(x, y):
        return (min(x, y), max(x, y))
    c = int(z >= n)
    for u in g[z]:
        if u in ext and ext[u] != c:
            return None
        fixed[edge(u, z)] = 1-c
        for v in g[u]-{z}:
            fixed[edge(u, v)] = c
    # Solve the remaining parity equations by an explicit rooted forest.
    V = set(range(2*n)) - g[z] - {z}
    for part in components(g, V):
        r = min(part)
        order = [r]
        parent = {r: -1}
        for u in order:
            for v in g[u] & part:
                if v not in parent:
                    parent[v] = u
                    order.append(v)
        for u in reversed(order):
            bit = int(u >= n) ^ ext.get(u, 0)
            for v in g[u]:
                bit ^= fixed.get(edge(u, v), 0)
            if u != r:
                fixed[edge(u, parent[u])] = bit
            elif bit:
                return None
    ans = {(i, j): fixed.get((i, j), 0) for i in range(n) for j in g[i]}
    s = [ext.get(i, 0) for i in range(2*n)]
    for (i, j), bit in ans.items():
        s[i] += bit
        s[j] += bit
    assert all(s[x] != s[y] for x, y in ans)
    assert {v for v in range(2*n) if s[v] % 2 != int(v >= n)} == {z}
    return ans


def audit():
    print("side matrices shallow bridgeless_shallow boundary_tests failures")
    all_rows = []
    for n in range(3, 8):
        c = Counter()
        for M in matrices(n):
            c['all'] += 1
            g = adjacency(M)
            if not shallow(g, n):
                continue
            c['shallow'] += 1
            if not bridgeless(g):
                continue
            c['eligible'] += 1
            for a in (0, 1):
                b = a ^ 1 ^ (n % 2)
                c['tested'] += 1
                if not any(witness(g, n, a, b, z) is not None
                           for z in range(2*n) if z not in (0, n)):
                    print("NO WITNESS", n, a, b, M)
                    c['failed'] += 1
        row = tuple(c[k] for k in ('all', 'shallow', 'eligible', 'tested', 'failed'))
        all_rows.append(row)
        print(n, *row)
    return all_rows


if __name__ == '__main__':
    assert audit() == [
        (1, 1, 1, 2, 0), (2, 2, 2, 4, 0), (7, 5, 5, 10, 0),
        (32, 7, 7, 14, 0), (193, 12, 12, 24, 0)]
