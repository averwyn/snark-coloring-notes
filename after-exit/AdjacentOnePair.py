# SPDX-License-Identifier: MIT
"""Finite tests for AdjacentOnePair.md. Keep FiveContacts.py alongside."""
from itertools import product
from FiveContacts import S, WORDS, success

CONTACTS = "bcijkyz"
TABLE = [
    ("bc",  1, "Ai Aj Ak"),
    ("ci",  1, "Ab Aj Ak"),
    ("ck", -1, "Ab Ai Aj"),
    ("ik", -1, "Ab Ac Aj"),
    ("jk",  1, "Ab Ac Ai"),
    ("cy",  1, "Ab Az"),
    ("cy", -1, "Ab Az"),
    ("iy",  1, "Ab Ac Aj Ak"),
    ("ky",  1, "Ab Ac Az"),
    ("ky", -1, "Ab Ac Ai Aj"),
    ("jk", -1, "bc bi by bz ci cy cz iy iz yz"),
    ("ck",  1, "Ab Aj bi jy jz"),
]


def extra(b, c, i, j, k, y, z):
    return success(b, c, i, j, k, y, z) or (b == c and j != k and y != z)


def reservations():
    count = 0
    cases = set()
    for pair, rho, requests in TABLE:
        assert (pair, rho) not in cases
        cases.add((pair, rho))
        names = "A" + "".join(name for name in CONTACTS if name not in pair)
        predicate = success if "i" in pair else extra
        for a, d in requests.split():
            assert a != d and a in names and d in names
            for values in product(S, repeat=4):
                fixed = dict(zip((n for n in names if n not in (a, d)), values))
                legal = False
                for fixed[a], fixed[d] in product(S, repeat=2):
                    fixed[pair[0]] = fixed["A"]
                    fixed[pair[1]] = fixed["A"] * rho
                    legal |= predicate(*(fixed[n] for n in CONTACTS))
                assert legal, (pair, rho, a, d, values)
                count += 1
    assert not cases & {("bc", -1), ("ci", -1), ("ik", 1), ("iy", -1)}
    print("One pair, two reserved phases and four prescribed signs:", count)


def special_line():
    count = 0
    for b, y, z in product(S, repeat=3):
        assert any(success(b, -b, i, -b, -b, y, z) for i in S)
        count += 1
        if b in (y, z):
            for i in S:
                assert extra(b, b, i, -b, b, y, z)
                count += 1
    print("Three positions on the maximal subgraph:", count)


def path(a, t, d):
    for e, f in product(S, repeat=2):
        p, x, q = (*a, e), (e, t, f), (f, *d)
        if abs(sum(x)) != 1 or sum(p) != -sum(x) or sum(q) != -sum(x):
            continue
        if any(l[2] + m[0] >= 5 and m[2] + n[0] >= 5
               for l, m, n in product(WORDS[p], WORDS[x], WORDS[q])):
            return True
    return False


def off(U, t, b, c):
    for e in S:
        x, p = (U, t, e), (e, b, c)
        if abs(sum(x)) == 1 and sum(x) == -sum(p):
            if any(a[2] + d[0] >= 5 for a, d in product(WORDS[x], WORDS[p])):
                return True
    return False


def switch_checks():
    count = 0
    for i, j, k in product(S, repeat=3):
        assert any(path((P, t), i, (j, k)) for P, t in product(S, repeat=2))
        count += 1
    for U, b, c in product(S, repeat=3):
        t = -U*b*c
        assert off(U, t, b, c)
        assert off(U, b, b, -U)
        assert off(U, U, b, -b)
        assert path((-U, -U), -U, (-U, -U))
        assert path((-U, -U), U, (c, -c))
        assert success(b, b, b, c, -c, U, -U)
        count += 6
    print("Reversed branch and switches at i:", count)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("The checks require assertions.")
    reservations()
    special_line()
    switch_checks()
