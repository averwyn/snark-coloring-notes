# SPDX-License-Identifier: MIT
"""Exact two-terminal table of the 32-vertex piece with and without prescribed parity."""
from itertools import product
from functools import lru_cache
from ObstructionCheck import Graph, SLOTS, four

if not __debug__:
    raise SystemExit("Run with assertions enabled.")


def r32():
    g = Graph()
    assert four(g, opened=True) == (8, 10)
    assert {i for i, row in enumerate(g.adj) if len(row) == 2} == {8, 10}
    return g


def check_cuts(g):
    cuts = g.cuts(5)
    edges = g.edges()
    values = [6, 6]
    best = []
    for p in cuts:
        k = int(p[8] == p[10])
        d = sum(p[u] == p[v] for u, v in edges)
        values[k] = min(values[k], d)
        if d == 4:
            best.append(p)
    assert values == [4, 5] and best == [tuple(g.p)]
    return values


def terminals():
    out = []
    for m, a, b, c, d in product((0, 1), repeat=5):
        u = m + a + b
        v = m + c + d
        if u != v:
            out.append((m, ((a, u), (b, u), (c, v), (d, v))))
    assert len(out) == 20
    return out


@lru_cache(None)
def square(rows, prescribed=False):
    for a, b, c, d in product((0, 1), repeat=4):
        s = [x + z[0] for x, z in zip((a + b, c + d, a + c, b + d), rows)]
        if prescribed and any(x % 2 != int(j < 2) for j, x in enumerate(s)):
            continue
        if (all(x != z[1] for x, z in zip(s, rows))
                and not set(s[:2]) & set(s[2:])):
            return a, b, c, d
    return None


def cubetable(g, prescribed=False):
    # Cube vertices 24...31. The external edges are 1-24 and 8-25.
    edges = [(u, v) for u, v in g.edges() if u >= 24]
    assert len(edges) == 11
    table = {}
    for bits in product((0, 1), repeat=13):
        s = [0] * 32
        for (u, v), b in zip(edges, bits[2:]):
            s[u] += b
            s[v] += b
        s[24] += bits[0]
        s[25] += bits[1]
        if prescribed and any(s[v] % 2 != g.p[v] for v in range(24, 32)):
            continue
        if all(s[u] != s[v] for u, v in edges):
            table[(bits[0], bits[1], s[24], s[25])] = bits
    return table, edges


def open_options(cubes, prescribed=False):
    @lru_cache(None)
    def possible(rows):
        out = {}
        for (u, v, su, sv), bits in cubes.items():
            if rows[0][0] != u or rows[0][1] == su:
                continue
            # a and b are external bits on 8 and 10.
            for a, b, x, y, z in product((0, 1), repeat=5):
                s = (a + x + v, y + z + rows[1][0],
                     b + y + rows[2][0], x + z + rows[3][0])
                if prescribed and any(t % 2 != int(j < 2) for j, t in enumerate(s)):
                    continue
                if s[0] == sv or any(s[i] == rows[i][1] for i in range(1, 4)):
                    continue
                if s[0] == s[3] or s[1] in s[2:]:
                    continue
                out[(a, b, s[0], s[2])] = (bits, (x, y, z))
        return out
    return possible


def check(g, key, w, prescribed=False):
    a, b, x, y = key
    assert set(w) == set(g.edges()) and set(w.values()) <= {0, 1}
    s = [0] * 32
    s[8], s[10] = a, b
    for (i, j), bit in w.items():
        s[i] += bit
        s[j] += bit
    assert s[8] == x and s[10] == y
    if prescribed:
        assert all(s[v] % 2 == g.p[v] for v in range(8, 32))
    assert all(s[i] != s[j] for i, j in g.edges())


def enumerate_ports(g, prescribed=False):
    cubes, E = cubetable(g, prescribed)
    possible = open_options(cubes, prescribed)
    out = {}
    for t in product(terminals(), repeat=4):
        legs = sum((x[1] for x in t), ())
        def rows(i):
            return tuple(legs[j] for j in SLOTS[i])
        if any(square(rows(i), prescribed) is None for i in (1, 2, 3)):
            continue
        for key, (bits, xyz) in possible(rows(0)).items():
            if key in out:
                continue
            w = {(2*i, 2*i+1): x[0] for i, x in enumerate(t)}
            for i, slots in enumerate(SLOTS):
                v = 8 + 4 * i
                for j, slot in enumerate(slots):
                    if i or j:
                        w[slot // 2, v + j] = legs[slot][0]
                if i:
                    w.update(zip(product((v, v + 1), (v + 2, v + 3)), square(rows(i), prescribed)))
            w.update(zip(((8, 11), (9, 10), (9, 11)), xyz))
            w.update(zip([(1, 24), (8, 25)] + E, bits))
            check(g, key, w, prescribed)
            out[key] = ''.join(str(w[e]) for e in g.edges())
    return out


if __name__ == "__main__":
    g = r32()
    print("Opposite and equal port deficits", check_cuts(g))
    table = enumerate_ports(g)
    print("Unrestricted states", len(table))
    for a, b in product((0, 1), repeat=2):
        print(a, b, sorted((x, y) for u, v, x, y in table if u == a and v == b))
    domain = {(a, b, a + i, b + j) for a, b, i, j in product(
        (0, 1), (0, 1), range(3), range(3))}
    assert set(table) == domain - {(0, 0, 2, 2), (1, 1, 1, 1)}
    print("Missing", sorted(domain - set(table)))
    restricted = enumerate_ports(g, True)
    assert set(restricted) == {(0, 1, 1, 2), (1, 0, 3, 0),
                               (1, 0, 3, 2), (1, 1, 3, 2)}
    print("Prescribed states", len(restricted))
    for key in sorted(restricted):
        print(key, restricted[key])
