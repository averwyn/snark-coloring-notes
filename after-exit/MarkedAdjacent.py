# SPDX-License-Identifier: MIT
"""Exact local calculations for MarkedAdjacent.md, Python 3.10+."""
from functools import lru_cache
from itertools import product
from math import prod

S = (-1, 1)
MARKS = ("P", "N")


def signs(n):
    return product(S, repeat=n)


def charge(mark, spin, majority):
    if mark is None:
        return 0
    return 1 + int((mark == "P") == (spin == majority))


def relations():
    """Each incidence has a spin, its common sum and a capacity."""
    words = []
    for triple in signs(3):
        total = sum(triple)
        for caps in product(range(5), repeat=3):
            if abs(total) == 3:
                if any(caps):
                    continue
            elif min(caps) != 0 or sum(caps) != 4:
                continue
            words.append(tuple(zip(triple, (total,)*3, caps)))
    assert len(words) == len(set(words)) == 74
    return tuple(words)


W = relations()


@lru_cache(maxsize=None)
def rows(off, first, last, tag):
    """Input order: incoming edge if any, outgoing edge if any, then off-list."""
    count = 2 - int(first) - int(last)
    assert count + len(off) == 3
    assert tag is None or ((first or last) and tag in MARKS)
    for_set = set()
    for w in W:
        if abs(w[0][1]) != 1 or tuple(s for s, _, _ in w[count:]) != off:
            continue
        if w[-1][-1] < charge(tag, off[-1], w[0][1]):
            continue
        incoming = None if first else w[0]
        outgoing = None if last else w[int(not first)]
        for_set.add((incoming, outgoing))
    return frozenset(for_set)


def edge(a, b):
    return a[0] == b[0] and a[1] != b[1] and a[2] + b[2] >= 5


@lru_cache(maxsize=None)
def path(*off, left=None, right=None):
    n = len(off)
    assert 2 <= n <= 5
    prev = {None}
    for i, z in enumerate(off):
        first, last = (i == 0), (i == n-1)
        tag = left if first else (right if last else None)
        possible = rows(z, first, last, tag)
        prev = {outgoing for incoming, outgoing in possible
                if first or any(edge(w, incoming) for w in prev)}
        if not prev:
            return False
    return bool(prev)


def basics():
    count = 0
    for a, b, c, d in signs(4):
        assert path((a,b),(c,d)) == (a*b*c*d == -1)
        for mark in MARKS:
            assert any(path((a,b),(c,t),right=mark) for t in S)
        for tag, mark in product(MARKS,repeat=2):
            assert any(path((a,t),(c,u),left=tag,right=mark)
                       for t,u in signs(2)) == (a != c or tag != "P" or mark != "P")
        count += 7
    for a,b,c,d,t in signs(5):
        works = (a == b == c == d == t or (a+b+c+d == -2*t))
        for tag in (None, *MARKS):
            assert path((a,b),(t,),(c,d),left=tag) == works
            assert any(path((a,j),(t,),(c,k),left=tag) for j,k in signs(2))
            assert any(path((j,k),(t,),(c,d),right=tag) for j,k in signs(2))
            assert any(path((j,k),(t,),(c,d),left=tag) for j,k in signs(2))
            count += 4
    print("Local edge and path rule checks", count)


def initial():
    n = 0
    for a,b,c,d in signs(4):
        if a*b*c*d < 0 or a == b == c == d:
            assert any(path((a,b),(t,),(c,d)) for t in S)
            n += 1
    for i,j,k,v,m,r in signs(6):
        t = -v*m*r
        assert path((t,v),(m,r))
        n += 1
        for tag in MARKS:
            if i*j*k*v*m*r < 0:
                major = 1 if i+j+k > 0 else -1
                assert path((i,major),(t,),(j,k),left=tag)
                n += 1
            if i == j == k:
                assert any(path((i,x),(t,),(j,k),left=tag) for x in S)
                n += 1
        if i == -j and i*j*k*v*m*r > 0:
            assert t == k
            for z in S:
                assert path((t,z),(-z,k))
                n += 1
    for s,x,y in signs(3):
        assert any(path((k,l),(x,y)) and not (s == k == l)
                   for k,l in signs(2))
        assert any(path((s,k),(-s,-s)) for k in S)
        n += 2
    for tag in MARKS:
        assert path((1,1),(1,-1))
        assert path((1,1),(1,-1),right=tag)
        for p,q in signs(2):
            assert any(path((p,r),(q,-p),left=tag) for r in S)
            n += 1
        n += 2
    for a in S:
        assert path((a,a),(-a,),(a,),(a,-a))
        assert sum([a,a,-a]) == a
        n += 2
    print("Initial assignments and five-cycle checks", n)

def through_marks():
    n = 0
    for v,z in signs(2):
        assert path((v,v),(-v,),(-v,v))
        assert path((z,-z),(-v,),(v,v))
        n += 2
    for t,g in signs(2):
        for mark in MARKS:
            assert all(any(path((a,t),(g,s),right=mark) for s in S) for a in S)
            n += 1
        for mark,tag in product(MARKS,repeat=2):
            assert any(path((j,u),(g,w),left=mark,right=tag)
                       for j,u,w in signs(3))
            n += 1
        assert any(path((j,k),(t,),(g,g)) for j,k in signs(2))
        n += 1
    for m,v,r,z in signs(4):
        if m*v*r*z == 1:
            t = -r if v == m else v
            assert path((t,v),(m,),(t,),(r,z))
            n += 1
    for m,v,r in signs(3):
        if m == v:
            z,t,l = r,-r,-r
        elif r == m:
            z,t,l = r,-v,v
        else:
            z,t,l = -r,v,v
        assert path((t,v),(m,),(l,),(r,z),right="N")
        n += 1
        if m == r == -v:
            assert path((v,v),(m,),(v,),(r,v),right="P")
            n += 1
    print("Marked path and four-vertex checks", n)


def forced():
    n = 0
    for m in S:
        assert path((-m,-m),(-m,),(-m,-m))
        n += 1
        for z in S:
            assert path((-m,-m),(m,),(z,-z))
            assert any(path((-m,-m),(s,z)) for s in S)
            n += 2
            for tag in MARKS:
                assert path((-m,-m),(m,),(z,-z),right=tag)
                assert any(path((-m,-m),(z,u),right=tag) for u in S)
                n += 2
    for v,k in signs(2):
        assert path((v,v),(-v,),(-k,k))
        n += 1
    print("Changes at a forced spin", n)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    print("Ordered words", len(W))
    basics()
    initial()
    through_marks()
    forced()
