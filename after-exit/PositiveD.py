# SPDX-License-Identifier: MIT
"""Local checks for PositiveD.md. Python 3.10+, standard library only."""
from itertools import product
from math import prod

S = (-1, 1)


def signs(n):
    return product(S, repeat=n)


def path(*lists):
    """Unmarked mixed path, with the off-lists in vertex order."""
    n = len(lists)
    assert 1 <= n <= 5
    for i, off in enumerate(lists):
        assert len(off) == 1 + (i == 0) + (i == n-1)
    for spins in signs(n - 1):
        sums = [sum(off) + (spins[i-1] if i else 0)
                + (spins[i] if i < n-1 else 0) for i, off in enumerate(lists)]
        if all(abs(d) == 1 for d in sums) and all(
                a == -b for a, b in zip(sums, sums[1:])):
            yield spins, sums


def works(*lists):
    return any(path(*lists))


def marked_edge():
    count = 0
    for a, b, c in signs(3):
        for tag in ('P', 'N'):
            assert any(
                1 + int((z == sums[-1]) == (tag == 'P')) <= 3
                for z in S for _, sums in path((a, b), (c, z)))
            count += 1
    return count


def heawood():
    """The point labels are 0 to 6, the lines 7 to 13."""
    flags = {((j+r) % 7, 7+j) for j in range(7) for r in (0, 1, 3)}
    assert len(flags) == 21
    # x -> 2x+1 permutes {0,1,3} cyclically and sends line j to 2j.
    images = set()
    for k in range(3):
        for shift in range(7):
            a = 2**k
            perm = {v: (a*v + a-1 + shift) % 7 for v in range(7)}
            perm.update({7+j: 7 + (a*j + shift) % 7 for j in range(7)})
            assert {(perm[i], perm[j]) for i,j in flags} == flags
            images.add((perm[0], perm[7]))
    assert images == flags
    for d in S:
        sat = {0:d, 7:d, 2:d, 4:-d, 5:-d, 6:-d}
        paths = [(8,1,12), (9,3,10), (11,), (13,)]
        edges = flags - {(0,7)}
        assert sorted(list(sat)+[v for p in paths for v in p]) == list(range(14))
        assert all(i not in sat or j not in sat for i,j in edges)
        assert {frozenset((i,j)) for i,j in edges if i not in sat and j not in sat} == {
            frozenset((i,j)) for p in paths for i,j in zip(p,p[1:])}
        for p in paths:
            lists = [tuple(sat[i+j-v] for i,j in sorted(edges)
                           if v in (i,j) and i+j-v in sat) for v in p]
            assert works(*lists)
            if len(p) == 3:
                assert sorted(lists[0]) == [-1,1] and lists[1:] == [(d,),(-d,-d)]
    return 2*len(images)


def lift():
    n = 0
    for d in S:
        for a,b in ((d,-d),(-d,d)):
            # The contact with the split pair has removed its input constraint.
            # Every permitted input to the two other contacts must be opposite.
            assert all(len({x,a,b}) == 2 for x in S)
            # Old split endpoint and new contact with constant pair.
            # Old constant endpoint and new contact with split pair.
            assert works((a,b),(d,d)) and works((-d,-d),(a,b))
            assert works((a,b),(d,),(-d,-d))
            n += 3
        # Equal inputs at two contacts force the remaining off-pair.
        assert [(a,b) for a,b in signs(2) if not works((d,a,b))] == [(d,d)]
        n += 1
    return n


def equation():
    n = 0
    for j,k,d1,d2,rho in signs(5):
        if j*k*d1*d2 == -rho:
            e = j
            d = rho*e*d1*d2
            assert abs(2*e+j+k+d) == 3
            assert works((e,j),(-d,),(e,k))
            assert works((e,e),(-d,),(j,k))
            n += 3
        if j == k:
            q = j*d1*d2
            assert abs(j+k+q*d1*d2) == 3
            n += 1
    return n


def parallel():
    n = 0
    for e,j,k,s in signs(4):
        t = -e*j*k
        assert works((t,e),(j,k))
        assert works((t,e),(s*j,s*k))      # q at V
        assert works((t,s*j),(e,s*k))      # q at M
        n += 3
    return n


def crossed_at_m():
    n = 0
    for f,s in signs(2):
        a,b,c,t = -f,s*f,-s*f,f
        assert works((a,b,c)) and works((c,a,t))
        assert (-f,f,-f) in {z for z,_ in path((b,c),(t,),(a,),(f,f))}
        n += 3
    for u,t in signs(2):
        assert works((u,-u,t))
        assert works((u,-u),(u,u))
        assert works((u,u),(-u,),(-u,u))
        n += 3
    for t,j,k in signs(3):
        u = -t
        p = u if j != k else -u
        assert works((p,u,t))
        assert works((u,u),(-1,1))
        assert works((p,u),(j,k))
        n += 3
    return n


def crossed_at_v():
    n = 0
    for a,e,s in signs(3):
        p,t = -s*e,s*a
        assert works((p,t),(e,a))
        for i in S:
            assert works((e,p),(i,s*i))
            n += 1
    for a in S:
        t = -a
        assert works((t,a,a)) and works((t,a),(a,a))
        n += 2
    # For opposite b,c, either off-product can occur at v.
    for b,x,y in signs(3):
        c = -b
        a = -x*y
        assert works((1,b,c)) and works((1,a),(x,y))
        assert b*a == -(c*a)
        n += 3
    # A reversal provides a nonempty relation on (ratio, off-product)
    # with both marginals surjective. Check that an arbitrary product can
    # be served on the variable-ratio side.
    full = list(signs(2))
    systems = [set(pair for pair, keep in zip(full, bits) if keep)
               for bits in product((0,1), repeat=4)]
    systems = [r for r in systems if all({v[i] for v in r} == set(S) for i in range(2))]
    for x,y in product(systems,repeat=2):
        for side in (0,1):
            a,b = (x,y) if side == 0 else (y,x)
            for p in S:
                assert any(r == 1 for r,q in a)
                assert any(q == p for r,q in b)
                n += 2
    return n


if __name__ == '__main__':
    total = 0
    for test in (marked_edge, heawood, lift, equation, parallel, crossed_at_m, crossed_at_v):
        count = test()
        print(test.__name__, count)
        total += count
    print('Total local cases and identities', total)
