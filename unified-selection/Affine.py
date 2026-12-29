# SPDX-License-Identifier: MIT
"""Two exact counts for any prescribed sum parities in a simple cubic graph."""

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
