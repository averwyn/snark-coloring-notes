"""Standalone exact local checks for Adjacent.md. Standard library only."""
from functools import lru_cache
from itertools import product

BITS=(0,1)
TAGS=(None,'P','N')
CAPS=tuple(c for c in product(range(5),repeat=3) if sum(c)==4 and min(c)==0)

def nae(bits):
    return sum(bits) in (1,2)

@lru_cache(None)
def path(contacts,tags):
    """Check mixed degree sums, mark capacities, and every internal edge.

    Slots at each vertex are ordered by predecessor, successor and contacts,
    omitting missing neighbors. A mark, when present, is the last contact.
    """
    n=len(contacts)
    assert n==len(tags)
    for labels in product(BITS,repeat=n-1):
        triples=tuple(labels[max(0,i-1):i+1]+contacts[i] for i in range(n))
        assert all(len(row)==3 for row in triples)
        sums=tuple(map(sum,triples))
        if not all(map(nae,triples)) or any(a==b for a,b in zip(sums,sums[1:])):
            continue
        reachable={5}
        for i,(row,tag) in enumerate(zip(triples,tags)):
            cost=0
            if tag:
                majority=row.count(row[-1])==2
                cost=2 if (tag=='P')==majority else 1
            reachable={c[int(i>0)] if i<n-1 else 0 for c in CAPS
                       if c[-1]>=cost and any(k+c[0]>=5 for k in reachable)}
            if not reachable:
                break
        if reachable:
            return True
    return False

def marked_j():
    total=blocked=0
    for M,V in product(TAGS,repeat=2):
        for ell,t in product(BITS,repeat=2):
            for m,v in product(product(BITS,repeat=2-int(bool(M))),
                               product(BITS,repeat=2-int(bool(V)))):
                total+=1
                def possible():
                    for a,b in product(BITS,repeat=2):
                        for ms,vs in product(BITS,repeat=2):
                            mm=m+(ms,) if M else m
                            vv=v+(vs,) if V else v
                            # Saturated p,u with bits a,b.
                            if (nae((a,b,t))
                                and any(path(((a,i),(ell,j)),('P','P'))
                                        for i,j in product(BITS,repeat=2))
                                and path(((a,b),mm),(None,M))
                                and path(((b,)+vv,),(V,))):
                                return True
                            # Saturated a,c with bits a,b.
                            if (path(((a,b),(t,),(a,),vv),(None,None,None,V))
                                and path(((a,)+mm,),(M,))
                                and any(path(((b,ell,j),),('P',)) for j in BITS)):
                                return True
                            # Saturated c,u with bits a,b.
                            if (path(((b,t),(a,),(b,),mm),(None,None,None,M))
                                and path(((b,)+vv,),(V,))
                                and any(path(((a,ell,j),),('P',)) for j in BITS)):
                                return True
                    return False
                obstruction=(M is None and V is None and m==(1-ell,1-ell) and v==(ell,ell))
                assert possible()!=obstruction, (M,V,ell,t,m,v)
                blocked+=int(obstruction)
    print("Marked c,j: inputs",total,"blocked by (B)",blocked)

def shared():
    for v,m,j,k in product(BITS,repeat=4):
        if v^m^j^k:continue
        t=1-j if v==m else v
        assert path(((t,v),(m,),(t,),(j,k)),(None,)*4)
    for a in BITS:
        for c in BITS:
            assert path(((a,c),(c,),(a,),(1-a,1-a)),(None,)*4)
        assert path(((a,a),(1-a,),(a,),(0,1)),(None,)*4)
        for tag in 'PN':
            assert path(((a,1-a),(1-a,),(a,a)),(tag,None,None))
            for L in BITS:
                p=1-a if a==L else a
                free=p if a==L else L
                assert path(((a,p),(L,),(p,free)),(None,None,tag))
    print("Shared-neighbor four-path and switch checks passed.")

def marked_p():
    for t,v in product(BITS,repeat=2):
        for tag in ('P','N'):
            assert path(((v,v),(t,),(v,t)),(None,None,tag))
    for u,v,t in product(BITS,repeat=3):
        for tag in TAGS:
            pair=(t,t) if u==v==t else (0,1) if u==v else (1-t,1-t)
            assert path((pair,(t,),(u,v)),(None,None,tag))
            assert path(((t,t),(u,),(t,u)),(None,None,tag))
    print("Marked p and crossing-path checks passed.")

def list_check():
    for i,j,k,l,d in product(BITS,repeat=5):
        good=sum(t^d for t in (i,j,k,l)) in (1,4)
        assert path(((i,j),(1-d,),(k,l)),(None,)*3)==good
    for a,b,c,d in product(BITS,repeat=4):
        if a^b^c^d!=1:continue
        i=int(a+b+c>=2)
        assert sum(t^d for t in (a,b,c,i)) in (1,4)
    print("Five-position rule and reservation fallback passed.")

if __name__=='__main__':
    if not __debug__:raise RuntimeError("Enable assertions")
    assert 2+6*len(CAPS)==74
    print("Word count:",2+6*len(CAPS))
    marked_p()
    marked_j()
    shared()
    list_check()
