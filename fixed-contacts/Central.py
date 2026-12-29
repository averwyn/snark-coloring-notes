"""Local checks for Central.md and BothNear.md, using all possible capacities."""
from itertools import product
from Layouts import fits, S
from math import prod

def four(L,G,Z,m=None):
    return any(fits(L,(t,),(G,),Z,marks=(m,None,None,None)) for t in S)

def unused(L,R,Z):
    return any(four(L,G,Z) and R!=(G,G) for G in S)

def verify():
    cnt=0
    for C,D in product(S,repeat=2):
        assert fits((C,-C),(C,),(-C,),(C,C))
        assert fits((D,-D),(-D,),(D,D))
        assert fits((C,C),(D,),(C,),(-D,),(C,C))
        assert fits((D,D),(-D,),(-D,D))
        assert fits((D,-D),(D,),(-D,-D))
        assert fits((D,D),(D,),(D,D))
        assert fits((D,-D),(D,D))
        cnt+=7
    print(cnt,"regional and last-attachment identities")
    n=0
    for p,v,d,e in product(S,repeat=4):
        if p*v*d*e==1:
            for m in (None,"P","N"):
                t=d if d==e else -v
                assert fits((p,t),(v,),(d,e),marks=(None,None,m))
                n+=1
    print(n,"distinct endpoint checks, including marks")
    n=0
    for t in product(S,repeat=5):
        L,G,Z=t[:2],t[2],t[3:]
        expected=(L==(G,G) and Z!=(G,G) or prod(L)<0 and Z==(-G,-G)
                  or L==(-G,-G) and Z==(G,G))
        assert four(L,G,Z)==expected
        n+=1
    print(n,"four-vertex table entries")
    n=0
    for w in product(S,repeat=6):
        L,R,Z=w[:2],w[2:4],w[4:]
        if (prod(L)!=prod(R) or abs(sum(L)-sum(R))==4 or
                prod(L)==prod(R)==-1 and prod(Z)==1):
            assert unused(L,R,Z) or unused(R,L,Z)
            n+=1
    print(n,"choices of the unused branch")
    n=0
    for i,D,E in product(S,repeat=3):
        Z=(D,E)
        G,mark=(i,i) if D!=E else (-i,-D)
        assert four((i,mark),G,Z,"N")
        assert four((-D,D),-D,(D,D),"P")
        assert fits((i,-i),(-D,),(D,D))
        assert fits((-D,-D),(-D,),(-D,-D),marks=(None,None,"P"))
        for m in ("P","N"):
            assert fits((-1,1),(1,1),marks=("P",m))
        n+=6
    print(n,"marked path checks")
if __name__=="__main__":
    verify()
