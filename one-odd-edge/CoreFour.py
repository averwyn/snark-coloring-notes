"""Check the additional local paths of CoreFour.md by signed sums."""
from itertools import product

S = (-1, 1)


def feasible(contacts, edges=None):
    if edges is None:
        return any(feasible(contacts, spins)
                   for spins in product(S, repeat=len(contacts)-1))
    assert len(edges) == len(contacts)-1
    assert all(len(row) == 1 + (i in (0, len(edges))) for i, row in enumerate(contacts))
    sums = [sum(row) + sum(edges[max(0, i-1):i+1]) for i,row in enumerate(contacts)]
    return all(abs(x) == 1 for x in sums) and all(x != y for x,y in zip(sums,sums[1:]))


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for d, e, z in product(S, repeat=3):
        if d != e:
            assert feasible([(d, e), (-z,), (z, z)])
        else:
            assert feasible([(d, d), (-d,), (z, -z)])
    print("8 three-vertex completions passed.")
    for u, p, r in product(S, repeat=3):
        if p != r:
            g, v, edges = u, -u, (-u, u, -u)
        elif p == u:
            g, v, edges = -u, u, (u, -u, -u)
        else:
            g, v, edges = u, u, (-u, -u, u)
        assert feasible([(g,g), (v,), (u,), (p,r)], edges)
        assert feasible([(-v,-v), (v,), (u,-u)])
    print("8 paired four- and three-vertex completions passed.")
    for v in S:
        assert feasible([(v,v), (v,), (v,), (-v,), (v,v)], (-v,-v,v,-v))
        assert feasible([(v,v), (v,), (v,v)])
    print("2 paired five- and three-vertex completions passed.")
    for g, h, s in product(S, repeat=3):
        if g == h:
            assert feasible([(g, h), (-g,), (g,), (s, -s)], (-g, g, -g))
        else:
            assert feasible([(g, h), (s,), (-s,), (s, s)], (-s, s, -s))
    print("8 reverse four-vertex completions passed.")


if __name__ == "__main__":
    main()
