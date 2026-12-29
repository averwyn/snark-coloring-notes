# SPDX-License-Identifier: MIT
"""Local checks of PositiveBC.md using the 74-word rule from ExtraCapacity.py."""
from ExtraCapacity import S, signs, branch, pair, mixed, usable

TAGS = (None, "P", "N")


def isolated_mark(a, b, mark):
    return any(mixed(a, b, t) and any(usable((a, b, t), mark)) for t in S)


def three(aa, bb, middle, mark_a=None, mark_b=None):
    assert mark_a is None or mark_b is None
    if mark_b is not None:
        aa, bb, mark_a = bb, aa, mark_b
    return branch(aa + bb, middle, mark_a)


def opposite_terminals(s):
    x = -s
    return pair((x, -x), (s, s), ("minority", None), demand=3, edge=x)


def both_saturated(y):
    assert mixed(y, y, -y)
    return any(usable((y, y, -y), "minority", 4))


def ordinary(b, c, i, s):
    return mixed(-s, b, c) and pair((-s, i), (b, c)) and opposite_terminals(s)


def switched(b, c, u, s):
    assert c == -u
    t = -u*b*c
    return mixed(b, c, u) and pair((u, t), (b, c)) and mixed(s, s, t)


def forward():
    count = 0
    for b, c, i, s in signs(4):
        assert ordinary(b, c, i, s) == (i*b*c == s and s in (b, c))
        count += 1
    for b, i, s in signs(3):
        if b == -s and i == s:
            assert ordinary(b, -b, -i, s)
        else:
            assert ordinary(b, s*b*i, i, s)
        count += 1
    for s in S:
        # Two blockers. A marked contact is possible in Q2.
        for tag in TAGS:
            assert three((-s, -s), (-s, -s), -s, mark_b=tag)
            assert switched(-s, s, -s, s)
            count += 1
            # A split second pair can be in either order, with either mark.
            for q in S:
                assert three((-s, -s), (q, -q), s, mark_b=tag)
                assert switched(-s, -s, s, s)
                count += 1
        for tag in ("P", "N"):
            assert any(pair((-s, -s), (s, a), (None, tag)) for a in S)
            assert switched(-s, -s, s, s)
            count += 1
        # Physical coincidence i=Y1 with m,i,y path and t=S.
        assert three((s, s), (s, s), s) and pair((s, s), (s, -s))
        assert mixed(s, -s, s)
        count += 1
    print("Forward and exceptional switches:", count)


def opposite():
    count = 0
    for d, e, i, j, y in signs(5):
        if d*e*i*j != -1:
            continue
        for md in TAGS:
            for me in TAGS:
                if md and me:
                    continue
                for mi in TAGS:
                    # Inputs carrying marks are always in the last coordinate.
                    if d != e or d == y:
                        v = -y if d != e else y
                        assert three((v, d), (v, e), y, md, me)
                        assert pair((y, v), (i, j), (None, mi))
                        assert both_saturated(y)
                    else:
                        assert d == e == -y and i != j
                        assert three((d, d), (d, e), d, md, me)
                        assert mixed(d, i, j) and any(usable((d, i, j), mi))
                        assert opposite_terminals(-y)
                    count += 1
    for y, i, d in signs(3):
        # Parallel negative: isolated u. Parallel positive uses the
        # opposite-terminal branch already checked above.
        assert mixed(y, -y, i)
        assert three((-y, d), (-y, -d), y)
        assert both_saturated(y)
        count += 1
    for a, b, c in signs(3):
        for tag in TAGS:
            assert pair((a, b), (c, -a*b*c), (None, tag))
            count += 1
    print("Opposite orientation, parallel edges and terminal choices:", count)


def crossed():
    count = 0
    for h1, h2, s in signs(3):
        if h1 == h2 == -s:
            b, c, i = s, s, s
        elif h1 == s:
            b, c, i = -s, s, -s
        else:
            b, c, i = s, -s, -s
        assert mixed(b, i, h1) and mixed(c, i, h2)
        assert ordinary(b, c, i, s)
        count += 1
    for a, b in signs(2):
        for mark in ("P", "N"):
            assert isolated_mark(a, b, mark)
            count += 1
    print("Crossed triples and marked reversals:", count)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O. The checks use assertions.")
    forward()
    opposite()
    crossed()
