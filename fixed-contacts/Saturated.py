"""Exhaustive Boolean tables and small incidence checks for Saturated.md.
Use the standard library, with OneEdge.py available on the search path.
"""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product
from OneEdge import BITS, nae, path, words

def verify():
    assert sum(len(words(x)) for x in product(BITS,repeat=3))==74
    for a,b,c,d,e in product(BITS,repeat=5):
        A=(a,b)
        B=(c,d)
        if a!=b:
            if c!=d or e!=c:
                assert nae((e,*A)) and nae((e,*B))
            else:
                assert e==c and path((A,(1-e,),B),(None,)*3)
                assert nae((*A,e)) and nae((e,1-e,1-e)) and nae((1-e,*B))
        if a+b==c+d:
            if a!=b or a==e:
                assert nae((1-e,*A)) and nae((1-e,*B))
            else:
                assert e!=a and path((A,(a,),B),(None,)*3)
                assert nae((*A,1-a)) and nae((1-a,a,1-a)) and nae((1-a,*B))
        if a==c==e and b!=d:
            assert nae((1-e,*A)) and nae((1-e,*B))
        if a^b^c^d:
            assert path((A,B),(None,None))
        if a==b and (c!=d or c==a):
            v=a^c^d
            assert path((A,(v,),B),(None,)*3)
            assert path((B,(v,),A),(None,)*3)
    for v,g in product(BITS,repeat=2):
        assert nae((v,1-v,g))
    print("All 74-word checks passed for the switch, the two local")
    print("equality constructions, and both ways to join the pieces.")

def test_piece(rows,n):
    deg=Counter(i for row in rows for i in row)
    if any(deg[i] not in (1,2,3) for i in range(n)):
        return 0
    seen={0}
    for _ in range(n):
        for row in rows:
            if seen.intersection(row):
                seen.update(row)
    if len(seen)!=n:
        return 0
    boundary=[i for i in range(n) for _ in range(3-deg[i])]
    assert len(boundary)==3
    ordinary=[X for X in product(BITS,repeat=n)
              if all(nae(tuple(X[i] for i in row)) for row in rows)]
    assert ordinary
    if len(set(boundary))<3:
        # The repeated case is delegated to the analytic Wire theorem.
        return 0
    count=0
    for d,e in product(boundary,repeat=2):
        if d==e:
            continue
        for target in BITS:
            if any((X[d]^X[e])==target for X in ordinary):
                count+=1
                continue
            for X in ordinary:
                off=[tuple(X[i] for i in row if i!=d) for row in rows if d in row]
                assert len(off)==2
                if path((off[0],(1-X[e],),off[1]),(None,)*3):
                    count+=1
                    break
            else:
                raise AssertionError((rows,d,e,target))
    return count

def small():
    for n in range(3,7):
        count=0
        for rows in combinations_with_replacement(combinations(range(n),3),n-1):
            count+=test_piece(rows,n)
        print(f"{n} variables, {count} ordered choices of distinct contacts and sign")
    fano=tuple((i,(i+1)%7,(i+3)%7) for i in range(1,7))
    assert test_piece(fano,7)==12
    print("Heawood closure with one row deleted, 12 choices passed.")
    print("Small incidence checks allow only ordinary assignments or one direct switch.")
    print("The Wire theorem and general structural reductions are analytic inputs.")

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions")
    verify()
    small()
