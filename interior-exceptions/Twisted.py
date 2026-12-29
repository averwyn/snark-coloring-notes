# SPDX-License-Identifier: MIT
"""Contact parity obstruction with all noncontacts unrestricted.

Place alongside Remainder.py, R32.py and ObstructionCheck.py.
"""
from collections import Counter
from itertools import product
from pathlib import Path
import argparse

if not __debug__:
    raise SystemExit("Run with assertions enabled.")
import Remainder as old

edge = old.edge
BLOCK = ((0, 3), (0, 4), (0, 5), (1, 3), (1, 4), (2, 3), (2, 5))
# The first pair of terminals is on side zero. Their contacts in the
# second block are interchanged. Each terminal meets both blocks.
ATTACH = ((12, 4), (12, 11), (13, 5), (13, 10),
          (14, 1), (14, 7), (15, 2), (15, 8))
TWIST_P = (0, 0, 0, 1, 1, 1)*2 + (0, 0, 1, 1)
# For x_0 port bit t, list block 0 without its central chord,
# full block 1, matching bits, then attachment bits in the above order.
ROWS = (("000100", "0001000", "11", "01111100"),
        ("011101", "0111100", "00", "00110010"))


def twist(t):
    w = {}
    for r in (0, 1):
        for (a, b), c in zip(BLOCK[1-r:], ROWS[t][r]):
            w[a + 6*r, b + 6*r] = int(c)
    w[12, 13], w[14, 15] = map(int, ROWS[t][2])
    for (u, v), b in zip(ATTACH, ROWS[t][3]):
        w[edge(u, v)] = int(b)
    assert len(w) == 23
    s = [0]*16
    s[0], s[3] = t, 1-t
    for (a, b), c in w.items():
        s[a] += c
        s[b] += c
    assert all(s[u] != s[v] for u, v in w)
    assert all(s[v] % 2 == TWIST_P[v] for v in range(12))
    assert (s[0], s[3]) == (2*t, 1)
    return w


def terminal_rows():
    for m, a, b, c, d in product((0, 1), repeat=5):
        u, v = m+a+b, m+c+d
        if u != v:
            yield (a, u), (b, u), (c, v), (d, v)


def block_table(r, X, Y):
    # The four contacts have prescribed parities. The two central vertices
    # have no parity restrictions. Block 0 is open, block 1 is closed.
    inner = BLOCK[1-r:]
    for bits in product((0, 1), repeat=len(inner) + 2*(1-r)):
        s = [0]*6
        if r == 0:
            s[0], s[3] = bits[-2:]
        for (x, y), z in zip(inner, bits):
            s[x] += z
            s[y] += z
        for i, (b, _) in zip((1, 2, 4, 5), X + Y):
            s[i] += b
        if any(s[x] == s[y] for x, y in inner):
            continue
        if any(s[i] == f or s[i] % 2 != TWIST_P[i]
               for i, (_, f) in zip((1, 2, 4, 5), X + Y)):
            continue
        yield (bits[-2], bits[-1], s[0], s[3]) if r == 0 else (True,)


def audit_twist():
    graph = twist(0)
    assert graph.keys() == twist(1).keys()
    opt = {0: 24, 1: 24}
    best = []
    for q in product((0, 1), repeat=15):
        q = (0,) + q
        cost = sum(q[u] == q[v] for u, v in graph)
        i = int(q[0] == q[3])
        opt[i] = min(opt[i], cost)
        if cost == 2:
            best.append(q)
    assert best == [TWIST_P] and opt[0] == 2 and opt[1] >= 3
    rows = set()
    for L, R in product(terminal_rows(), repeat=2):
        if any(block_table(1, R[1::2], L[1::2][::-1])):
            rows.update(block_table(0, R[::2], L[::2]))
    assert rows == {(0, 1, 0, 1), (0, 1, 0, 3),
                    (0, 1, 2, 3), (1, 0, 2, 1)}
    print("Twisted piece | opposite and equal port costs", opt[0], opt[1])
    print("Contact-preserving states (x bit, y bit, x sum, y sum)", sorted(rows))


def expand(m, p, w):
    # Replace each old 8-vertex cube by two 16-vertex open twisted pieces.
    # The three new joining edges have bits c, 1-c, c.
    starts = [16*m + 32*i for i in range(4*m)]
    assert len(p) == 144*m + 50
    removed = {u for a in starts for u in range(a+24, a+32)}
    idx = {}
    q = []
    for u, bit in enumerate(p):
        if u not in removed:
            idx[u] = len(q)
            q.append(bit)
    z = {(idx[a], idx[b]): c for (a, b), c in w.items() if a in idx and b in idx}
    for a in starts:
        c = w[a+1, a+24]
        assert c == w[a+8, a+25]
        rev = p[a+1]
        u, v = len(q), len(q)+16
        for s, t in ((u, 1-c), (v, c)):
            assert s == len(q)
            q.extend(r ^ rev for r in TWIST_P)
            for (i, j), bit in twist(t ^ rev).items():
                z[s+i, s+j] = bit ^ rev
        z[edge(idx[a+1], u+3)] = c
        z[edge(u, v+3)] = 1-c
        z[edge(v, idx[a+8])] = c
    return q, z


def inspect(m, p, w):
    n = len(p)
    assert n == 240*m + 50 and len(w)*2 == 3*n
    g = [set() for _ in p]
    s = [0]*n
    for (a, b), c in w.items():
        assert 0 <= a < b < n and c in (0, 1)
        g[a].add(b)
        g[b].add(a)
        s[a] += c
        s[b] += c
    old.verify_graph(g)
    assert all(s[a] != s[b] for a, b in w)
    M = [(a, b) for a, b in w if p[a] == p[b]]
    D = {v for e in M for v in e}
    assert len(M) == 34*m + 3 and len(D) == 2*len(M)
    assert all(len(row & D) <= 1 for row in g)
    H = set(range(n)) - D
    contacts = {v for v in H if g[v] & D}
    errors = {v for v in H if s[v] % 2 != p[v]}
    assert errors == {12*i+4 for i in range(m)} and errors <= contacts
    assert sum(s[i] % 2 != p[i] for i in D) == 13*m
    part = {}
    number = 0
    for v in sorted(H):
        if v in part:
            continue
        part[v] = number
        queue = [v]
        for x in queue:
            for y in g[x] & H:
                if y not in part:
                    part[y] = number
                    queue.append(y)
        number += 1
    assert len({part[v] for v in errors}) == m
    basis = {}
    for a, b in M:
        col = 0
        for x in (a, b):
            for y in g[x] & H:
                col ^= 1 << part[y]
        while col:
            k = col.bit_length()-1
            if k not in basis:
                basis[k] = col
                break
            col ^= basis[k]
    assert (number, len(basis)) == (22*m, 4*m)
    return n, len(M), number, len(basis), len(errors)


def sample(m, save=False):
    g, cuts = old.petersen()
    results = Counter()
    template = old.r32()
    for q in cuts:
        if not q[0]:
            continue
        p, w = expand(m, *old.build(m, g, q, template))
        if save and not results:
            target = Path(__file__).with_name('Twisted' + str(len(p)) + '.txt')
            data = '# sides ' + ''.join(map(str, p)) + '\n# u v bit\n'
            data += ''.join(f'{u} {v} {c}\n' for (u, v), c in sorted(w.items()))
            target.write_text(data, encoding="ascii")
        for flip in (0, 1):
            results[inspect(m, [v ^ flip for v in p], {e: c ^ flip for e, c in w.items()})] += 1
    assert len(results) == 1 and sum(results.values()) == 10
    print(m, *next(iter(results)), 10)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--m', type=int)
    ap.add_argument('--write', action='store_true')
    args = ap.parse_args()
    audit_twist()
    print("m order index components rank contact_errors oriented_cuts")
    for m in (1, 2, 3, 6, 16) if args.m is None else (args.m,):
        assert m > 0
        sample(m, args.write)
