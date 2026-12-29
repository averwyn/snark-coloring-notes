# SPDX-License-Identifier: MIT
"""Finite sign, mark, and path checks in RepeatedW.md, with no external dependencies."""
from itertools import product
from math import prod
S = (-1, 1)
CAP = tuple(t for t in product(range(5), repeat=3) if sum(t)==4 and min(t)==0)


def spin_lists(n):
    return product(S, repeat=n)


def fits(rows, edges=None, tag=None):
    n=len(rows)
    assert 2<=n<=5 and all(len(r)==1+(i in (0,n-1)) for i,r in enumerate(rows))
    if edges is None:
        return any(fits(rows,e,tag) for e in spin_lists(n-1))
    assert len(edges)==n-1
    sums=[sum(r)+sum(edges[max(i-1,0):i+1]) for i,r in enumerate(rows)]
    if any(abs(s)!=1 for s in sums) or any(i==j for i,j in zip(sums,sums[1:])):
        return False
    # Allocate capacities on path edges with a possible final mark.
    end=0 if tag is None else 1 + ((rows[-1][-1]==sums[-1])==(tag=="P"))
    right={5}
    for i in range(n):
        right={b for a,b,m in CAP if a+max(right)>=5 and (i<n-1 or m>=end)}
        if not right:return False
    return True


def check():
    count=0
    for w in spin_lists(4):
        for d in S:
            assert fits((w[:2],(-d,),w[2:]))==(abs(sum(w)+d)==3)
            count+=1
    for v,m,n in spin_lists(3):
        d=v*m*n
        assert fits(((v,-d),(m,n)))
        count+=1
    print("Initial five positions and companion edge:",count)
    count=0
    for j,k,t in spin_lists(3):
        assert fits(((t,-t*j*k),(j,k)))
        if j==-k:
            assert fits(((t,t),(j,),(t,),(k,),(t,t)),(-t,-j,j,-t))
        elif j==t:
            assert fits(((-t,-t),(t,),(t,),(t,),(-t,-t)),(t,-t,-t,t))
        else:
            assert fits(((1,j),(t,),(-1,k)))
        count+=2
    for pair in spin_lists(2):
        for x in S:
            for tag in ("P","N"):
                z=-prod(pair)*x
                assert fits((pair,(x,z)),tag=tag)
                count+=1
    print("Negative-pair reversals and marked edges:",count)
    count=0
    for a,e in spin_lists(2):
        b,c,t=((-a,-a,a) if a==e else (a,-a,-a))
        assert fits(((b,c),(t,),(a,),(e,e)))
        assert b!=c or (b!=a and b!=t)
        assert fits(((c,b),(t,),(a,),(e,e)))
        count+=2
    print("Four-vertex path and nonconstant incoming triples:",count)
    count=0
    for f,g,t in spin_lists(3):
        if f==g==t:m=n=t
        elif f==g:m,n=t,-t
        else:m=n=-t
        assert fits(((f,g),(t,),(m,n)))
        if f==g==t:m=v=t
        elif f==g:m,v=t,-t
        else:m,v=-t,t
        assert fits(((f,g),(m,),(v,t)))
        count+=2
    print("Direct contact at the defect:",count)
    count=0
    for u in S:
        assert fits(((u,-u),(u,u)))
        assert fits(((-u,-u),(-u,),(-u,-u)))
        for a in S:
            v=u
            assert fits(((-v,a),(a,v)))
            assert fits(((v,-a),(a,v)))
            assert fits(((v,v),(v,),(v,v)))
            count+=3
        count+=2
    print("Alternatives with two exterior edges:",count)
    count=0
    for c,e,f in spin_lists(3):
        if e==f:
            a,b,t=-c,-e,e
        else:
            a,b,t=c,c,-c
        assert fits(((b,c),(t,),(a,),(e,f)))
        count+=1
    print("Parallel branches and a prescribed spin at c:",count)

if __name__=="__main__":
    if not __debug__:raise RuntimeError("Assertions are required")
    check()
