# SPDX-License-Identifier: MIT
"""Check the 36-vertex cube expansion of K4 using only the standard library."""
from itertools import combinations, product

from pathlib import Path
import sys

if not __debug__:
    raise SystemExit("Run with assertions enabled.")

# Ports 0 and 1 have colors 1 and 0, respectively.
E = [(i, j) for i, j in combinations(range(8), 2)
     if (i ^ j).bit_count() == 1 and (i, j) != (0, 1)]
P = [1 - i.bit_count() % 2 for i in range(8)]


def cubes():
    rows = {}
    for word in product((0, 1), repeat=13):
        a, b = word[:2]
        sums = [a, b] + [0]*6
        for (u, v), t in zip(E, word[2:]):
            sums[u] += t
            sums[v] += t
        if all(sums[u] != sums[v] for u, v in E):
            diff = tuple(i for i in range(8) if sums[i] % 2 != P[i])
            rows[(a, b, sums[0], sums[1], diff)] = word
    return rows


def labels():
    rows = []
    for m, a, b, c, d in product((0, 1), repeat=5):
        s, t = m + a + b, m + c + d
        if s != t:
            rows.append((m, ((a, s), (b, s), (c, t), (d, t))))
    assert len(rows) == 20
    return rows


def solve(table, allow):
    count = 0
    optimum = 37
    example = None
    for (m, rows), (n, cols) in product(labels(), repeat=2):
        bits = {(0, 1): m, (2, 3): n}
        bad = []
        for i, j in product((0, 1), repeat=2):
            k = 4 + 8*(2*i+j)
            a, s = rows[2*i+j]
            b, t = cols[2*j+i]
            candidates = [(len(err), err, w) for (c, d, x, y, err), w in table.items()
                          if a == c and b == d and s != x and t != y and allow(err)]
            if not candidates:
                break
            _, err, word = min(candidates)
            bad.extend(k+z for z in err)
            bits[i, k] = a
            bits[2+j, k+1] = b
            for (r, z), h in zip(E, word[2:]):
                bits[k+r, k+z] = h
        else:
            count += 1
            if len(bad) < optimum:
                example = (bits, bad)
                optimum = len(bad)
    return count, example


def check(bits, bad):
    p = [0, 0, 1, 1] + 4*P
    adj = [set() for _ in p]
    s = [0]*36
    for (v, w), z in bits.items():
        assert 0 <= v < w < 36 and z in (0, 1)
        s[v] += z
        s[w] += z
        adj[v].add(w)
        adj[w].add(v)
    assert len(bits) == 54 and all(len(d) == 3 for d in adj)
    assert all(s[v] != s[w] for v, w in bits)
    assert all(not adj[v] & adj[w] for v, w in bits)
    assert {(v, w) for v, w in bits if p[v] == p[w]} == {(0, 1), (2, 3)}
    assert all(len(row & set(range(4))) <= 1 for row in adj)
    assert bad == [i for i in range(4, 36) if s[i] % 2 != p[i]]
    for u, v in bits:
        seen = {u}
        q = [u]
        for x in q:
            for y in adj[x] - seen:
                if (x, y) != (u, v):
                    seen.add(y)
                    q.append(y)
        assert len(seen) == 36
    return p


if __name__ == "__main__":
    table = cubes()
    states = {k for k in table if all(x < 2 for x in k[4])}
    assert states == {(0, 0, 1, 0, ()), (0, 0, 1, 2, ()),
                      (1, 1, 1, 2, ()), (1, 1, 3, 2, ()),
                      (0, 1, 0, 2, (0,)), (0, 1, 1, 3, (1,))}
    print("All internal noncontact parities fixed", sorted(states))
    n, w = solve(table, lambda err: all(i < 2 for i in err))
    assert (n, w) == (0, None)
    print("Root patterns extendible with noncontact parities fixed", n)
    n, (bits, bad) = solve(table, lambda err: all(i >= 2 for i in err))
    p = check(bits, bad)
    assert n == 20 and bad == [26]
    print("Root patterns extendible with contact parities fixed", n)
    print("Only noncontact errors", bad)
    print("Witness", ''.join(str(bits[e]) for e in sorted(bits)))
    if "--write" in sys.argv:
        data = "# sides " + ''.join(map(str, p)) + "\n# u v bit\n"
        data += ''.join(f"{a} {b} {bits[a,b]}\n" for a, b in sorted(bits))
        Path(__file__).with_name("Cube36.txt").write_text(data, encoding="ascii")

