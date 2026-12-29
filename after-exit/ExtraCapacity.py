# SPDX-License-Identifier: MIT
"""Check local capacity claims by enumerating complete spin/capacity words.

No third-party packages are needed. Run with Python 3.10 or later.
The incidence-rank and global extension arguments are not tested by this file.
"""
from functools import lru_cache
from itertools import product
from math import prod

S = (-1, 1)
def signs(n):
    return product(S, repeat=n)


WORDS = {}
for row in signs(3):
    if abs(sum(row)) == 3:
        WORDS[row] = ((0, 0, 0),)
    else:
        WORDS[row] = tuple(c for c in product(range(5), repeat=3)
                           if min(c) == 0 and sum(c) == 4)
assert sum(map(len, WORDS.values())) == 74


def usable(row, tag=None, lower=0):
    """The final coordinate of row is the distinguished position."""
    sig = sum(row)
    for c in WORDS[row]:
        if c[-1] < lower:
            continue
        if tag in ("P", "N"):
            cost = 1 + int((row[-1] == sig) == (tag == "P"))
            if c[-1] < cost:
                continue
        elif tag and ((sig == row[-1]) != (tag == "majority")):
            continue
        yield c


@lru_cache(maxsize=None)
def pair(a, b, tags=(None, None), demand=0, edge=None):
    """Require two mixed vertices, with optional lower bound at a[-1]."""
    for e in S if edge is None else (edge,):
        left, right = (e,) + a, (e,) + b
        if abs(sum(left)) != 1 or sum(right) != -sum(left):
            continue
        for c, d in product(usable(left, tags[0], demand), usable(right, tags[1])):
            if c[0] + d[0] >= 5:
                return True
    return False


@lru_cache(maxsize=None)
def branch(w, t, tag=None):
    """Mixed p,x,q with t the exposed spin at x and an optional mark at p."""
    for e, f in signs(2):
        p, x, q = (e,) + w[:2], (e, f, t), (f,) + w[2:]
        if abs(sum(x)) != 1 or sum(p) != sum(q) or sum(p) != -sum(x):
            continue
        for a, b, c in product(usable(p, tag), WORDS[x], WORDS[q]):
            if a[0] + b[0] >= 5 and b[1] + c[0] >= 5:
                return True
    return False


def mixed(*row):
    return abs(sum(row)) == 1


def local():
    count = 0
    for x, y in signs(2):
        tag = "minority" if x == y else "majority"
        assert any(mixed(x, y, f) and any(usable((x, y, f), tag, 4)) for f in S)
        for u, v in product("PN", repeat=2):
            ok = any(pair((x, i), (y, j), (u, v)) for i, j in signs(2))
            assert ok == (x != y or (u, v) != ("P", "P"))
            count += 1
        # Exceptional singleton and square, one actual mark at the singleton.
        for u in "PN":
            assert pair((x, x), (y, -y), (u, None))
            count += 1
    for x, a, b in signs(3):
        for tag in "PN":
            assert any(pair((a, i), (b, x), (tag, None)) for i in S)
            count += 1
        if mixed(a, b, -x):
            f = -x if a == b else x
            assert pair((x, f), (a, b), ("majority", None), 3, -x)
            count += 1
        if a == b == -x:
            assert pair((x, -x), (a, b), ("minority", None), 3, x)
            count += 1
    for w in signs(4):
        assert pair(w[:2], w[2:]) == (prod(w) == -1)
        count += 1
        for t in S:
            for tag in (None, "P", "N"):
                assert branch(w, t, tag) == (sum(w) in (4*t, -2*t))
                count += 1
    print("Full words, charge tests, and terminal capacities:", count)


def common(w, y):
    return any(branch(w, t) and mixed(*y, t) for t in S)


def third(w, y):
    if y[0] != y[1]:
        return False
    x = -y[0]
    return mixed(x, *w[:2]) and mixed(x, *w[2:]) and pair(
        (x, -x), y, ("minority", None), 3, x)


def regions():
    count = 0
    for b, c, e, f, rho in signs(5):
        y = (e, f)
        ok = False
        for d in S:
            w = (b, d, c, rho*d)
            ok |= common(w, y) or third(w, y)
        if not ok:
            assert rho == -1 and b*c*e*f == 1
            assert b != c or e == f == -b
        count += 1
    for x, d in signs(2):
        assert mixed(x, -x, d) and mixed(x, -x, -d)
        count += 1
    print("Two boundary contacts and the two switched branches:", count)


def shared():
    count = 0
    for a, b, e, f, c in signs(5):
        for d, h, i in signs(3):
            delta = d*h*i
            s = delta*b
            w = (a, s, c, -c)
            y = (e, f)
            defect = (b, d*s, h*c, -i*c)
            assert pair(defect[:2], defect[2:])
            if not (common(w, y) or third(w, y)):
                assert a*b*e*f == delta
                assert a*b != delta or e == f == -a
            assert common((a,)*4, y) or third((a,)*4, y)
            count += 1
    print("Three and four common parts:", count)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O. The checks use assertions.")
    local()
    regions()
    shared()
