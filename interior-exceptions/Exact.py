# SPDX-License-Identifier: MIT
"""Two exact counts for any prescribed sum parities in a simple cubic graph."""
from collections import Counter
from itertools import combinations, product
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def eliminate(n, rows):
    # Bit zero is the constant. Variable i occupies bit i+1.
    basis = {}
    for row in rows:
        while row > 1:
            a = row.bit_length() - 1
            if a not in basis:
                basis[a] = row
                break
            row ^= basis[a]
        if row == 1:
            return 0, None
    vector = 1
    for a, row in sorted(basis.items()):
        if (row & vector).bit_count() % 2:
            vector |= 1 << a
    return 1 << (n - len(basis)), [(vector >> (i+1)) & 1 for i in range(n)]


def sums(n, E, w):
    assert len(E) == len(w) and set(w) <= {0, 1}
    s = [0] * n
    for (u, v), b in zip(E, w):
        s[u] += b
        s[v] += b
    return s


def solve(E, r):
    """Return (number, one solution in input edge order), or (0, None)."""
    assert set(r) <= {0, 1}
    inc = [[] for _ in r]
    for j, (a, b) in enumerate(E):
        assert 0 <= a < b < len(r)
        inc[a].append(2 << j)
        inc[b].append(2 << j)
    assert len(set(E)) == len(E) and all(len(z) == 3 for z in inc)
    eq = [sum(z)+b for z, b in zip(inc, r)]
    for j, (a, b) in enumerate(E):
        if r[a] == r[b]:
            k = 2 << j
            eq.append(k + r[a])
            eq.append(1 + sum(next(t for t in inc[v] if t != k) for v in (a,b)))
    count, word = eliminate(len(E), eq)
    if count:
        s = sums(len(r), E, word)
        assert all(x % 2 == b for x, b in zip(s, r))
        assert all(s[a] != s[b] for a, b in E)
    return count, word


def marked_count(E, r):
    g = [set() for _ in r]
    for a, b in E:
        g[a].add(b)
        g[b].add(a)
    f = [sum(r[u] == r[v] for u in g[v]) for v in range(len(r))]
    B = {v for v, deg in enumerate(f) if deg}
    expr = {}
    free = 0
    for root in sorted(B):
        if root in expr:
            continue
        Q = [root]
        sign = {root: 0}
        for v in Q:
            for u in g[v] & B:
                if u not in sign:
                    sign[u] = sign[v] ^ 1
                    Q.append(u)
                elif sign[u] == sign[v]:
                    return 0
        forced = {sign[v] ^ 1 for v in Q if f[v] > 1}
        if len(forced) > 1:
            return 0
        if forced:
            value = forced.pop()
        else:
            value = 2 << free
            free += 1
        for v in Q:
            expr[v] = sign[v] ^ value
    todo = set(range(len(r))) - B
    eq = []
    beta = 0
    while todo:
        Q = [todo.pop()]
        inner = row = 0
        for v in Q:
            for u in g[v]:
                if u in B:
                    row ^= expr[u]
                else:
                    inner += 1
                    if u in todo:
                        todo.remove(u)
                        Q.append(u)
        eq.append(row ^ ((inner // 2) % 2))
        beta += inner // 2 - len(Q) + 1
    return eliminate(free, eq)[0] << beta


def graphs(n):
    # Fix the three neighbors of vertex zero. No other symmetry pruning.
    g = [set() for _ in range(n)]
    def rec(v):
        if v == n:
            seen = {0}
            Q = [0]
            for i in Q:
                for j in g[i] - seen:
                    Q.append(j)
                    seen.add(j)
            if len(seen) == n:
                yield [(i,j) for i in range(n) for j in sorted(g[i]) if i < j]
            return
        candidates = [u for u in range(v+1,n) if len(g[u])<3]
        for z in combinations(candidates, 3-len(g[v])):
            if v == 0 and z != (1,2,3):
                continue
            for a in z:
                g[v].add(a)
                g[a].add(v)
            yield from rec(v+1)
            for a in z:
                g[v].remove(a)
                g[a].remove(v)
    yield from rec(0)


def small():
    for n, expected in [(4,1), (6,7), (8,552)]:
        k = 0
        for E in graphs(n):
            k += 1
            counts = Counter()
            for w in product(range(2), repeat=len(E)):
                s = [0]*n
                for (a,b), bit in zip(E,w):
                    s[a] += bit
                    s[b] += bit
                if all(s[a] != s[b] for a,b in E):
                    counts[tuple(b%2 for b in s)] += 1
            for r in product(range(2), repeat=n):
                assert counts[r] == solve(E,r)[0] == marked_count(E,r), (E,r)
        assert k == expected
        print("order", n, "labelled graphs with fixed first neighborhood", k,
              "target tests", k*(1<<n), "weightings", k*(1<<(3*n//2)))


def read(name):
    rows = Path(__file__).with_name(name).read_text(encoding="ascii").splitlines()
    assert rows[0].startswith("# sides ") and rows[1] == "# u v bit"
    p = list(map(int, rows[0].split()[-1]))
    E, w = [], []
    for line in rows[2:]:
        a,b,c = map(int,line.split())
        E.append((a,b))
        w.append(c)
    return p,E,w


def examples():
    for name in ["Cube36", "Five54", "Five108", "Ring162", "Five166", "Witness194", "Twisted290"]:
        p,E,w = read(name+".txt")
        s = sums(len(p), E, w)
        assert all(s[u] != s[v] for u,v in E)
        r = [x%2 for x in s]
        D = {v for a,b in E if p[a]==p[b] for v in (a,b)}
        H = set(range(len(p))) - D
        contacts = {v for a,b in E if a in D or b in D for v in (a,b)} & H
        Z = {i for i in range(len(p)) if p[i] != r[i]}
        for target in [p, r]:
            assert solve(E,target)[0] == marked_count(E,target)
        count = solve(E,r)[0]
        assert count > 0
        print(name, "deviations (terminal, contact, interior)",
              (len(Z&D),len(Z&contacts),len((Z&H)-contacts)), "solutions for witness parity",count)
        if name in ("Five108", "Five166", "Twisted290", "Witness194", "Cube36"):
            assert solve(E,p)[0] == 0


if __name__ == "__main__":
    examples()
    small()
