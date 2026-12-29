"""Finite boundary checks in Shared.md, Reverse.md and Parallel.md."""
from itertools import product,combinations
from math import prod
from OneEdge import path
S=(-1,1)
def fits(*seq,mark=None):
    return path(tuple(tuple(int(i==1) for i in z) for z in seq),
                (mark,)+(None,)*(len(seq)-1))
def split():
    # C contains Y. For constant F/W ratio on D a second choice on C is
    # produced by the two-root flip and at least one Y spin remains fixed.
    count=0
    for delta,s,j,w in product(S,S,[0,1],S):
        for y in (s,-s):
            def good(F,Y):
                for z,t in product(S,repeat=2):
                    m=-F*delta
                    if fits((s,s),(t,),(z,z*m)) and Y!=(t,t):return True
                return False
            Y=(w,y)[::1 if j else -1]
            Yp=(w,-y)[::1 if j else -1]
            assert good(-delta,Y) or good(delta,Yp)
            count+=1
    cases=[]
    for c in product([0,1],repeat=3):
        for m in range(1,11):
            outside=tuple(v*m for v in c)
            if sum(outside)>=4 and all(v<=u for v,u in zip(outside,(4,4,2))):
                cases.append(outside)
    assert set(cases)=={(4,0,0),(0,4,0),(2,0,2),(0,2,2),(2,2,2),
                        (2,2,0),(3,3,0),(4,4,0)}
    print(count,"two-root tests. Eight possible outside multiplicity vectors.")
def four():
    blocked=0
    for ratios,j in product(product(S,repeat=3),range(3)):
        E=prod(ratios)
        def arms(sig):
            pair=[x*y for x,y in zip(ratios,sig)]
            return (pair.pop(j),),tuple(pair)
        fail=[]
        for r in range(3):
            sig=[1 if v==r else -1 for v in range(3)]
            a,b,c=sig
            assert fits((1,1),(a,),(1,),(b,c),mark="N")
            for tag in None,"P","N":
                assert fits((E,E),*arms(sig),mark=tag)==(arms(sig)[1]!=(-E,-E))
            if not fits((E,E),*arms(sig)):fail.append(r)
        assert len(fail)<=1
        for i in fail:
            blocked+=1
            assert any(s[i]!=t and fits((1,-1),(s[0],),(t,),s[1:]) and
                       fits((1,1),*arms(s))
                       for s,t in product(product(S,repeat=3),S))
    assert blocked==18
    print("24 ordered ratio and position tests. All 18 supplementary reversals passed.")
def simultaneous():
    tested=0
    for a,b,U,g,h in product(S,repeat=5):
        feasible=[]
        for c in S:
            d=-a*b*c
            if g*c==h*d==U:continue
            t=-sum((a,b,c,d))//2
            assert fits((a,b),(t,),(c,d))
            assert (a,b,c,d).count(t)==1
            feasible.append(c)
        assert feasible
        for c in S:
            d=a*b*c
            t=-U*a*b
            assert fits((U,t),(c,d))
        for tag in 'PN':
            assert any(fits((U,m),(a,b),mark=tag)for m in S)
        tested+=1
    print(tested,"simultaneous-switch sign patterns passed.")
def parallel():
    count=0
    for a,b,c in product(S,repeat=3):
        p,t,u=(c,-a,-a) if a==b else (-c,-c,-c)
        assert fits((a,b),(u,),(c,),(p,t))
        V,s,t=a,b,c
        E,p=(-V,-t) if s==-V else (-t,t)
        assert fits((E,E),(V,),(s,),(p,t))
        assert fits((1,-1),(V,),(s,s))==(V==-s)
        assert fits((V,V),(-V,),(1,-1))
        assert fits((s,-s),(V,),(V,V)) is False
        assert fits((1,-1),(V,V))
        assert fits((s,s),(V,),(a,-a))==(s==-V)
        count+=7
    for d,l,v in product(S,repeat=3):
        u=v if d!=l else -v
        assert fits((u,v),(-d,-l))
        if d!=l or v==d:assert len({d,l,u})>1
        for a in S:
            assert fits((v,a),(l,d))==(v*a*l*d==-1)
        count+=3
    print(count,"parallel-path checks passed, including the last four-vertex rule.")

if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    split()
    four()
    simultaneous()
    parallel()
