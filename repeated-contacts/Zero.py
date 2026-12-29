"""Finite local checks for Zero.md, using signs in {-1,1}. Python 3.10+."""
from itertools import product, combinations

S = (-1, 1)


def path(rows, edges=None):
    if edges is None:
        return any(path(rows, t) for t in product(S, repeat=len(rows)-1))
    assert len(rows) == len(edges)+1
    sums = [sum(z) + sum(edges[max(0,i-1):i+1]) for i,z in enumerate(rows)]
    assert all(len(z) == 1+(i in (0,len(edges))) for i,z in enumerate(rows))
    return all(abs(a) == 1 for a in sums) and all(a != b for a,b in zip(sums,sums[1:]))


def plus_count():
    # Parts numbered 0,1,2 for s1,s2,j, then one new part per unused F position.
    checks = failures = 0
    for h in range(4):
        for overlap in combinations(range(3), h):
            n = 7-h
            F = set(overlap) | set(range(3,n))
            W = (0,0,1,1,2,*F)
            rows = (F, {0,1}, {0,2})
            # Allocate the parts to at most two nonsingleton components.
            # All unallocated parts are singletons of difference one.
            for ks in ((),(2,),(3,),(2,2)):
                for labels in product(range(len(ks)+1), repeat=n):
                    if any(labels.count(i)<2 for i in range(1,len(ks)+1)):
                        continue
                    blocks = [{j for j,s in enumerate(labels) if s==i}
                              for i in range(1,len(ks)+1)]
                    blocks.extend({j} for j,s in enumerate(labels) if not s)
                    weights = list(ks)+[1]*labels.count(0)
                    if any(sum(a in C for a in W)>3*k for C,k in zip(blocks,weights)):
                        continue
                    checks += 1
                    num = 0
                    for coeff in product((0,1),repeat=3):
                        if all(sum(b*len(C&R) for b,R in zip(coeff,rows))%2==0
                               for C in blocks):
                            num += 1
                    if num > 2**sum(k-1 for k in ks):
                        failures += 1
                        assert (sum(weights)<=3 or
                                any(k==2 and {0,1,2}<=C for C,k in zip(blocks,weights)))
    print(checks, 'feasible support partitions tested.', failures, 'rank failures classified.')


def negative_paths():
    n = 0
    for t,R in product(S,repeat=2):
        assert path([(t,t),(R,),(t,),(-R,),(t,t)],(-t,-R,R,-t))
        assert path([(t,t),(R,-R)])
        n += 2
    for I,D in product(S,repeat=2):
        J=I
        Z = J if D==I else -J
        assert path([(D,D),(I,),(Z,J)])
        assert path([(D,-D),(-I,),(I,I)])
        n += 2
    for b,h in product(S,repeat=2):
        assert path([(b,b),(h,-h)]) and path([(b,-b),(-h,-h)])
        n += 2
    for D in S:
        assert path([(-D,-D),(D,),(1,-1)])
        assert path([(D,D),(D,),(D,D)])
        assert path([(D,D),(-D,D)])
        n += 3
        for P in S:
            assert path([(P,-D),(-D,),(P,P)])
            assert path([(P,P),(-1,1)])
            off = (-D,-D) if P==-D else (-D,D)
            assert path([(-D,-D),(P,),off])
            n += 3
    for I,P in product(S,repeat=2):
        assert path([(P,P),(I,),(I,),(-P,-P)],(-P,-I,P))
        n += 1
    for I in S:
        assert path([(I,I),(I,),(I,),(-I,),(I,I)],(-I,-I,I,-I))
        assert path([(I,I),(I,),(I,I)])
        n += 2
    print(n,'local signed paths passed.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    plus_count()
    negative_paths()
