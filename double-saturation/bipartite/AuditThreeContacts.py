"""Check exact boundary duality for all small triple multisets.

A has n+1 variable vertices, B has n unordered triple vertices. Two
distinct triple vertices may have the same three neighbors. Repetitions
of a vertex among the three external slots are retained.
"""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product


def run(n, family=None):
    slots = range(n+1)
    triples = list(combinations(slots, 3))
    tested = forced = repeated = 0
    for edges in (combinations_with_replacement(triples, n) if family is None else family):
        deg = Counter(x for e in edges for x in e)
        if max(deg.values(), default=0) > 3:
            continue
        boundary = [u for u in slots for _ in range(3-deg[u])]
        assert len(boundary) == 3
        f = Counter()
        for a in product((0, 1), repeat=n+1):
            if all(a[i]+a[j]+a[k] in (1, 2) for i, j, k in edges):
                f[tuple(a[u] for u in boundary)] += 1
        g = Counter()
        checks = [tuple(i for i,e in enumerate(edges) if u in e)
                  + tuple(n+i for i,v in enumerate(boundary) if u == v)
                  for u in slots]
        for b in product((0, 1), repeat=n+3):
            if all(b[i]+b[j]+b[k] in (1, 2) for i, j, k in checks):
                g[b[n:]] += 1
        assert sum(g.values()) == 3*sum(f.values())
        for row in product((0, 1), repeat=3):
            assert 2*g[row]+2*f[row] == sum(f.values())
        tested += 1
        repeated += len(set(boundary)) < 3
        forced += bool(f) and any(all(a[i] != a[j] for a in f)
                                  for i,j in combinations(range(3),2))
    print(n, tested, repeated, forced)
    return forced


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    print('triples cases repeated-boundary forced-opposite')
    for n in range(6):
        run(n)
    fano = [(i, (i+1)%7, (i+3)%7) for i in range(7)]
    fano[0] = (7, 1, 3)
    print('Split Fano example')
    assert run(7, [fano]) == 1
